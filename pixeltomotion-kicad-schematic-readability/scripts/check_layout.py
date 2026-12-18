#!/usr/bin/env python3
#===============================================================================
#                              PixelToMotion
#===============================================================================
# Author      : PixelToMotion
# Website     : https://www.pixeltomotion.com
# WeChat      : PixelToMotion
# File        : check_layout.py
# Date        : 2026-12-15
# Description : Check final-file-derived global bounding boxes; not a KiCad parser/render proof
#===============================================================================

"""Check final-file-derived global bounding boxes; not a KiCad parser/render proof."""

import argparse
import itertools
import json
import math
from pathlib import Path
import re
import sys


def numbers(value, length):
    if not isinstance(value, list) or len(value) != length:
        raise ValueError(f'expected {length} coordinates')

    if any(
        isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x)
        for x in value
    ):
        raise ValueError('coordinates must be finite numbers')

    return value


def overlap(a, b, eps):
    return (
        min(a[2], b[2]) - max(a[0], b[0]) > eps
        and min(a[3], b[3]) - max(a[1], b[1]) > eps
    )


def segment_inside(a, b, box, eps):
    """Slab clipping against an inset rectangle; boundary touches are excluded."""
    lo, hi = 0.0, 1.0

    for axis in [0, 1]:
        lower, upper = box[axis] + eps, box[axis + 2] - eps
        if lower >= upper:
            return False
        direction = b[axis] - a[axis]
        if abs(direction) < 1e-12:
            if not lower < a[axis] < upper:
                return False
        else:
            t0, t1 = (lower - a[axis]) / direction, (upper - a[axis]) / direction
            lo, hi = max(lo, min(t0, t1)), min(hi, max(t0, t1))
            if hi <= lo:
                return False

    return hi > lo


def check(data, eps):
    if not isinstance(data, dict) or not re.fullmatch(
        r'[0-9a-fA-F]{64}', data.get('source_sha256', '')
    ):
        raise ValueError('source_sha256 must be an actual final-source SHA-256')

    if not data.get('pages') or not isinstance(data['pages'], list):
        raise ValueError('nonempty pages list required')

    issues, count = [], dict(pages=0, bodies=0, texts=0, wires=0)
    page_names = set()

    for page in data['pages']:
        name = page.get('name')
        if not isinstance(name, str) or not name or name in page_names:
            raise ValueError('each page needs a unique nonempty name')
        page_names.add(name)
        expected = page.get('expected_owners')
        if not isinstance(expected, list) or any(
            not isinstance(x, str) or not x for x in expected
        ):
            raise ValueError(
                f'{name}: expected_owners must list all symbol units independently'
            )
        if len(set(expected)) != len(expected):
            raise ValueError(f'{name}: repeated expected owner')
        objects, wires = page.get('objects'), page.get('wires')
        if not isinstance(objects, list) or not isinstance(wires, list):
            raise ValueError(f'{name}: objects and wires lists required')
        ids, owners = set(), set()
        for item in objects:
            kind = item.get('kind')
            if kind not in ['body', 'text', 'keepout']:
                raise ValueError(f'{name}: unsupported object kind {kind}')
            ident = item.get('id')
            if not isinstance(ident, str) or not ident or ident in ids:
                raise ValueError(f'{name}: duplicate/empty object id')
            ids.add(ident)
            box = numbers(item.get('bbox'), 4)
            if box[0] >= box[2] or box[1] >= box[3]:
                raise ValueError(
                    f'{name}/{ident}: bounding box must have positive area'
                )
            if kind == 'body':
                if not isinstance(item.get('owner'), str) or not item['owner']:
                    raise ValueError(f'{name}/{ident}: body requires symbol owner')
                owners.add(item['owner'])
                count['bodies'] += 1
            elif kind == 'text':
                count['texts'] += 1
        if set(expected) != owners:
            raise ValueError(
                f'{name}: incomplete body coverage: missing={sorted(set(expected)-owners)}, extra={sorted(owners-set(expected))}'
            )
        for a, b in itertools.combinations(objects, 2):
            own = bool(a.get('owner')) and a.get('owner') == b.get('owner')
            if own and a['kind'] == b['kind'] == 'body':
                continue  # Sub-shapes of one symbol may intentionally intersect.
            if (
                own
                and any(
                    t['kind'] == 'text' and t.get('internal') is True for t in [a, b]
                )
                and any(t['kind'] == 'body' for t in [a, b])
            ):
                continue
            if overlap(a['bbox'], b['bbox'], eps):
                issues.append(
                    dict(page=name, kind='object_overlap', a=a['id'], b=b['id'])
                )
        for wire in wires:
            ident = wire.get('id')
            if not isinstance(ident, str) or not ident or ident in ids:
                raise ValueError(f'{name}: duplicate/empty wire id')
            ids.add(ident)
            a, b = numbers(wire.get('a'), 2), numbers(wire.get('b'), 2)
            if a == b:
                raise ValueError(f'{name}/{ident}: zero-length wire')
            for item in objects:
                if segment_inside(a, b, item['bbox'], eps):
                    issues.append(
                        dict(
                            page=name,
                            kind='wire_through_' + item['kind'],
                            wire=ident,
                            object=item['id'],
                        )
                    )
            count['wires'] += 1
        count['pages'] += 1

    return dict(
        passed=not issues,
        counts=count,
        issues=issues,
        source_sha256=data['source_sha256'],
        limits=[
            'Caller must derive complete geometry from the final files.',
            'Bounding boxes are conservative; inspect reported intersections.',
            'No connectivity, font-rendering, extraction-completeness or hash-authenticity proof.',
        ],
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('geometry', type=Path)
    p.add_argument('--report', type=Path, required=True)
    p.add_argument('--tolerance', type=float, default=0.01, help='mm; default 0.01')
    args = p.parse_args()
    if args.geometry.resolve() == args.report.resolve():
        p.error('report must not overwrite geometry input')

    if not math.isfinite(args.tolerance) or not 0 <= args.tolerance <= 0.05:
        p.error('tolerance must be between 0 and 0.05 mm; do not hide overlaps')

    try:
        result = check(
            json.loads(args.geometry.read_text(encoding='utf-8')), args.tolerance
        )
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(
            json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8'
        )
        print(
            json.dumps(
                dict(
                    passed=result['passed'],
                    counts=result['counts'],
                    issue_count=len(result['issues']),
                )
            )
        )
        return 0 if result['passed'] else 1
    except (ValueError, OSError, TypeError, KeyError) as exc:
        print(f'Layout check failed to run: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
