#!/usr/bin/env python3
#===============================================================================
#                              PixelToMotion
#===============================================================================
# Author      : PixelToMotion
# Website     : https://www.pixeltomotion.com
# WeChat      : PixelToMotion
# File        : compare_netlists.py
# Date        : 2026-12-15
# Description : Compare KiCad XML physical connectivity. Stdlib only; never edits inputs
#===============================================================================

"""Compare KiCad XML physical connectivity. Stdlib only; never edits inputs."""

import argparse
import csv
import hashlib
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

HIERARCHY = {'Sheetname', 'Sheetfile'}
FLAGS = {'dnp', 'exclude_from_bom', 'exclude_from_board', 'exclude_from_sim'}


def virtual(ref):
    return ref.startswith('#')


def pin_id(key):
    return f'{key[0]}.{key[1]}'


def load(path):
    raw = Path(path).read_bytes()
    root = ET.fromstring(raw)
    if (
        root.tag != 'export'
        or root.find('components') is None
        or root.find('nets') is None
    ):
        raise ValueError(f'{path}: expected a complete KiCad XML export')

    comps, declared, declared_coverage = {}, set(), []

    for item in root.findall('components/comp'):
        ref = item.get('ref', '')
        if not ref:
            raise ValueError(f'{path}: component without reference')
        if virtual(ref):
            continue
        if ref in comps:
            raise ValueError(f'{path}: duplicate physical component {ref}')
        fields = {f.get('name'): f.text or '' for f in item.findall('fields/field')}
        properties = {
            p.get('name'): p.get('value', '') for p in item.findall('property')
        }
        comps[ref] = {
            'value': item.findtext('value', ''),
            'footprint': item.findtext('footprint', ''),
            'datasheet': item.findtext('datasheet', ''),
            'fields': {k: v for k, v in fields.items() if k not in HIERARCHY},
            'properties': {k: v for k, v in properties.items() if k not in HIERARCHY},
            'flags': sorted(FLAGS.intersection(properties)),
        }
        units = item.find('units')
        if units is not None:
            declared_coverage.append(ref)
            for pin in units.findall('unit/pins/pin'):
                number = pin.get('num', '')
                if not number:
                    raise ValueError(f'{path}: empty declared pin in {ref}')
                declared.add((ref, number))

    if not comps:
        raise ValueError(
            f'{path}: no physical components; cannot validate an empty export'
        )

    groups, pin_groups, types = {}, {}, {}

    for index, net in enumerate(root.findall('nets/net')):
        nodes = set()
        for node in net.findall('node'):
            ref, number = node.get('ref', ''), node.get('pin', '')
            if virtual(ref):
                continue
            if not ref or not number or ref not in comps:
                raise ValueError(f'{path}: invalid net node {ref}.{number}')
            key = (ref, number)
            if key in pin_groups and pin_groups[key] != index:
                raise ValueError(
                    f'{path}: pin {pin_id(key)} appears in multiple networks'
                )
            pin_groups[key] = index
            nodes.add(key)
            types.setdefault(key, set()).add(node.get('pintype', ''))
        if nodes:
            key = frozenset(nodes)
            if key in groups:
                raise ValueError(f'{path}: repeated network node set')
            groups[key] = net.get('name', '')

    if not groups:
        raise ValueError(f'{path}: no physical net nodes; comparison would be vacuous')

    pin_partition = {p: group for group in groups for p in group}
    if declared_coverage:
        undeclared = {p for p in pin_partition if p[0] in declared_coverage} - declared
        if undeclared:
            raise ValueError(
                f'{path}: net nodes absent from declared units: {sorted(undeclared)}'
            )

    return dict(
        comps=comps,
        declared=declared,
        declared_coverage=set(declared_coverage),
        groups=groups,
        pins=pin_partition,
        types=types,
        sha256=hashlib.sha256(raw).hexdigest(),
    )


def nc_mark(types):
    return any('no_connect' in t.lower().replace('-', '_') for t in types)


def compare(before, after, strict_names=False, strict_types=False):
    failures, type_changes, renames = [], [], []
    a, b = before, after

    for direction, refs in [
        ('removed', a['comps'].keys() - b['comps'].keys()),
        ('added', b['comps'].keys() - a['comps'].keys()),
    ]:
        for ref in sorted(refs):
            failures.append(dict(kind='component_' + direction, reference=ref))

    for ref in sorted(a['comps'].keys() & b['comps'].keys()):
        old, new = a['comps'][ref], b['comps'][ref]
        for field in ['value', 'footprint', 'datasheet', 'flags']:
            if old[field] != new[field]:
                failures.append(
                    dict(
                        kind='component_metadata',
                        reference=ref,
                        field=field,
                        before=old[field],
                        after=new[field],
                    )
                )
        # Extra display fields are allowed; original fields and properties must survive.
        for category in ['fields', 'properties']:
            for field, value in old[category].items():
                if new[category].get(field) != value:
                    failures.append(
                        dict(
                            kind='component_metadata',
                            reference=ref,
                            field=category + '.' + str(field),
                            before=value,
                            after=new[category].get(field),
                        )
                    )

    for direction, keys in [
        ('removed', a['pins'].keys() - b['pins'].keys()),
        ('added', b['pins'].keys() - a['pins'].keys()),
    ]:
        if keys:
            failures.append(
                dict(
                    kind='net_pin_' + direction, pins=[pin_id(p) for p in sorted(keys)]
                )
            )

    for ref in sorted(a['declared_coverage'] & b['declared_coverage']):
        old = {p for p in a['declared'] if p[0] == ref}
        new = {p for p in b['declared'] if p[0] == ref}
        if old != new:
            failures.append(
                dict(
                    kind='declared_pin_inventory',
                    reference=ref,
                    removed=[pin_id(p) for p in sorted(old - new)],
                    added=[pin_id(p) for p in sorted(new - old)],
                )
            )
    # A new group touching several old groups is a short; an old group touching
    # several new groups is an open. Missing and extra nodes are checked above.

    for source, target, kind in [(b, a, 'short'), (a, b, 'open')]:
        for group, name in source['groups'].items():
            others = {target['pins'][p] for p in group if p in target['pins']}
            if len(others) > 1:
                failures.append(
                    dict(
                        kind=kind,
                        net=name,
                        related_nets=sorted(target['groups'][g] for g in others),
                        pins=[pin_id(p) for p in sorted(group)],
                    )
                )

    for group in sorted(
        a['groups'].keys() & b['groups'].keys(), key=lambda g: sorted(g)
    ):
        if a['groups'][group] != b['groups'][group]:
            renames.append(
                dict(
                    before=a['groups'][group],
                    after=b['groups'][group],
                    pins=[pin_id(p) for p in sorted(group)],
                )
            )

    for pin in sorted(a['pins'].keys() & b['pins'].keys()):
        old, new = a['types'][pin], b['types'][pin]
        if nc_mark(old) != nc_mark(new):
            failures.append(
                dict(
                    kind='no_connect_marker',
                    pin=pin_id(pin),
                    before=sorted(old),
                    after=sorted(new),
                )
            )
        if old != new:
            type_changes.append(
                dict(pin=pin_id(pin), before=sorted(old), after=sorted(new))
            )

    if strict_names and renames:
        failures.append(dict(kind='net_names_changed', count=len(renames)))

    if strict_types and type_changes:
        failures.append(dict(kind='pin_types_changed', count=len(type_changes)))

    coverage = dict(
        before=sorted(a['declared_coverage']),
        after=sorted(b['declared_coverage']),
        not_checked=sorted(
            (set(a['comps']) | set(b['comps']))
            - (a['declared_coverage'] & b['declared_coverage'])
        ),
    )

    return dict(
        passed=not failures,
        failures=failures,
        pin_type_changes=type_changes,
        renamed_nets=renames,
        declared_pin_coverage=coverage,
        before_sha256=a['sha256'],
        after_sha256=b['sha256'],
        counts={
            label: dict(
                components=len(x['comps']),
                net_pins=len(x['pins']),
                nets_including_nc=len(x['groups']),
                declared_pins=len(x['declared']),
            )
            for label, x in [('before', a), ('after', b)]
        },
        limits=[
            'Requires genuine complete KiCad exports.',
            'Does not check schematic UUIDs, PCB links, variants or graphical NC placement.',
            'Missing declaration coverage requires a separate schematic pin inventory.',
        ],
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('before', type=Path)
    parser.add_argument('after', type=Path)
    parser.add_argument('--report', type=Path, required=True)
    parser.add_argument('--mapping', type=Path)
    parser.add_argument('--strict-net-names', action='store_true')
    parser.add_argument('--strict-pin-types', action='store_true')
    args = parser.parse_args()
    inputs = {args.before.resolve(), args.after.resolve()}
    if args.report.resolve() in inputs or (
        args.mapping and args.mapping.resolve() in inputs
    ):
        parser.error('output must not overwrite an input')

    if args.mapping and args.mapping.resolve() == args.report.resolve():
        parser.error('report and mapping must have different paths')

    try:
        a, b = load(args.before), load(args.after)
        result = compare(a, b, args.strict_net_names, args.strict_pin_types)
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(
            json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8'
        )
        if args.mapping:
            args.mapping.parent.mkdir(parents=True, exist_ok=True)
            with args.mapping.open('w', encoding='utf-8-sig', newline='') as handle:
                writer = csv.writer(handle)
                writer.writerow(['before_net', 'after_net', 'pins'])
                for group in sorted(
                    a['groups'].keys() & b['groups'].keys(), key=lambda g: sorted(g)
                ):
                    writer.writerow(
                        [
                            a['groups'][group],
                            b['groups'][group],
                            ' '.join(pin_id(p) for p in sorted(group)),
                        ]
                    )
        print(
            json.dumps(
                dict(
                    passed=result['passed'],
                    counts=result['counts'],
                    failure_count=len(result['failures']),
                    renamed_net_count=len(result['renamed_nets']),
                    pin_type_change_count=len(result['pin_type_changes']),
                ),
                ensure_ascii=False,
            )
        )
        return 0 if result['passed'] else 1
    except (ValueError, ET.ParseError, OSError) as exc:
        print(f'Validation failed to run: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
