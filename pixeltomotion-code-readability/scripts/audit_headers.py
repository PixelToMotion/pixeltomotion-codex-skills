#===============================================================================
#                              PixelToMotion
#===============================================================================
# Author      : PixelToMotion
# Website     : https://www.pixeltomotion.com
# WeChat      : PixelToMotion
# File        : audit_headers.py
# Date        : 2026-12-15
# Description : Audit branded code headers across the actual PixelToMotion Git repositories
#===============================================================================

"""Audit branded code headers across the actual PixelToMotion Git repositories."""

import argparse
import collections
import json
from pathlib import Path
import re
import subprocess

SOURCE_EXTENSIONS = {
    '.py',
    '.pyi',
    '.c',
    '.h',
    '.cc',
    '.cpp',
    '.cxx',
    '.hpp',
    '.hh',
    '.v',
    '.sv',
    '.vh',
    '.svh',
    '.vt',
    '.sh',
    '.bash',
    '.zsh',
    '.tcl',
    '.xdc',
    '.js',
    '.mjs',
    '.ts',
    '.tsx',
    '.jsx',
    '.css',
    '.html',
    '.htm',
    '.cmake',
    '.mk',
    '.ps1',
    '.pl',
    '.rb',
    '.s',
    '.ld',
}
SOURCE_NAMES = {
    'Makefile',
    'makefile',
    'GNUmakefile',
    'CMakeLists.txt',
    'Dockerfile',
    'Kconfig',
    'Kbuild',
}
EXCLUDED = {
    'local',
    'references',
    'reference',
    'vendor',
    'third_party',
    'third-party',
    'external',
    'deps',
    'node_modules',
    '__pycache__',
    '.venv',
    'venv',
    'artifacts',
    'hardware',
    'dist',
    'dist-production',
    'outputs',
    'reports',
    '.git',
    'site-packages',
    'cache',
    '.cache',
    'generated',
    'native',
    'final',
}


def excluded_reason(relative):
    for part in relative.parts[:-1]:
        name = part.lower()
        if name in EXCLUDED or any(
            word in name for word in ('snapshot', 'immutable', 'archive')
        ):
            return part
        if name.startswith('build') or name.endswith(
            ('.srcs', '.gen', '.cache', '.runs', '.sim')
        ):
            return part
    return None


def code_file(path):
    name = path.name.removesuffix('.in')
    return Path(name).suffix.lower() in SOURCE_EXTENSIONS or name in SOURCE_NAMES


def repositories(workspace):
    parent = workspace.parent
    candidates = list(parent.iterdir())
    hardware = parent / 'pixeltomotion_hardware'
    if hardware.is_dir() and not hardware.is_symlink():
        candidates.extend(hardware.iterdir())

    for path in sorted(candidates):
        if path.is_symlink() or not (path / '.git').exists():
            continue
        result = subprocess.run(
            ['git', '-C', str(path), 'remote', 'get-url', 'origin'],
            capture_output=True,
            text=True,
        )
        if 'PixelToMotion/' in result.stdout:
            yield path


def audit(repository):
    raw = subprocess.check_output(
        [
            'git',
            '-C',
            str(repository),
            'ls-files',
            '--cached',
            '--others',
            '--exclude-standard',
            '-z',
        ]
    )
    checked = 0
    missing = []
    duplicate = []
    excluded = []
    for name in sorted(set(raw.decode().split('\0')) - {''}):
        relative = Path(name)
        path = repository / relative
        if path.is_symlink() or not path.is_file() or not code_file(path):
            continue
        reason = excluded_reason(relative)
        if reason:
            excluded.append({'path': name, 'reason': reason})
            continue
        checked += 1
        text = path.read_text(encoding='utf-8')[:3000]
        fields = [
            re.findall(r'(?m)^(?:#|//| \*|) ?' + field + r'\s+: (.+)$', text)
            for field in ('Author', 'Website', 'WeChat', 'File', 'Date', 'Description')
        ]
        if not all(fields) or not all(
            value in text[:1500]
            for value in ('PixelToMotion', 'https://www.pixeltomotion.com')
        ):
            missing.append(name)
        if len(fields[3]) > 1:
            duplicate.append(name)
    return {
        'repository': repository.name,
        'checked': checked,
        'missing': missing,
        'duplicate': duplicate,
        'excluded': excluded,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workspace', type=Path, default=Path.cwd())
    parser.add_argument(
        '--repo',
        action='append',
        type=Path,
        help='audit explicit canonical repository instead of discovering siblings',
    )
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    roots = args.repo or list(repositories(args.workspace.resolve()))
    results = [audit(root.resolve()) for root in roots]
    report = {
        'repositories': results,
        'checked': sum(row['checked'] for row in results),
        'missing': sum(len(row['missing']) for row in results),
        'duplicate': sum(len(row['duplicate']) for row in results),
    }
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({key: report[key] for key in ('checked', 'missing', 'duplicate')}))
    for row in results:
        if row['missing'] or row['duplicate']:
            print(
                row['repository'],
                'missing',
                row['missing'],
                'duplicate',
                row['duplicate'],
            )
    raise SystemExit(bool(report['missing'] or report['duplicate']))


if __name__ == '__main__':
    main()
