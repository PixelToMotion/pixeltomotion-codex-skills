#!/usr/bin/env python3
#===============================================================================
#                              PixelToMotion
#===============================================================================
# Author      : PixelToMotion
# Website     : https://www.pixeltomotion.com
# WeChat      : PixelToMotion
# File        : validate_board_package.py
# Date        : 2026-12-15
# Description : Validate structural invariants of a controlled board-project package
#===============================================================================

"""Validate structural invariants of a controlled board-project package."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

REQUIRED_ROOT = {
    "AGENTS.md",
    "README.md",
    "PROJECT_HANDOFF.md",
    "DESIGN_REQUIREMENTS_AND_COMPLIANCE.md",
}
VALID_STATUSES = {
    "VALIDATED",
    "FROZEN",
    "LOCKED",
    "FROZEN_FOR_DRAWING",
    "FROZEN_FOR_PRELAYOUT",
    "PROVISIONAL",
    "PENDING",
    "OPEN",
    "RISK",
    "REQUIREMENTS_OPEN",
}


def read_csv(path: Path, errors: list[str]) -> list[dict[str, str]]:
    try:
        with path.open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            if not reader.fieldnames:
                errors.append(f"{path}: missing header")
                return []
            return list(reader)
    except Exception as exc:  # noqa: BLE001
        errors.append(f"{path}: CSV error: {exc}")
        return []


def duplicates(values: list[str]) -> set[str]:
    seen: set[str] = set()

    return {value for value in values if value and (value in seen or seen.add(value))}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("project", type=Path)
    args = parser.parse_args()
    root = args.project.resolve()
    errors: list[str] = []

    if not root.is_dir():
        print(f"BOARD_PACKAGE_CHECK FAIL\nERROR: not a directory: {root}")
        return 2

    for name in sorted(REQUIRED_ROOT):
        if not (root / name).is_file():
            errors.append(f"missing root file {name}")

    csv_files = sorted(root.rglob("*.csv"))
    if not csv_files:
        errors.append("no controlled CSV files")

    parsed = {path: read_csv(path, errors) for path in csv_files}

    pin_path = root / "03_pinmap" / "device_pin_map.csv"
    if pin_path in parsed:
        rows = parsed[pin_path]
        dup = duplicates(
            [f"{row.get('Device', '')}:{row.get('Package_Ball', '')}" for row in rows]
        )
        if dup:
            errors.append(f"device_pin_map.csv duplicate device balls: {sorted(dup)}")

    connector_path = root / "05_interface_freeze" / "connector_contract.csv"
    if connector_path in parsed:
        rows = parsed[connector_path]
        dup = duplicates(
            [f"{row.get('Connector', '')}:{row.get('Contact', '')}" for row in rows]
        )
        if dup:
            errors.append(f"connector_contract.csv duplicate contacts: {sorted(dup)}")

    for path, rows in parsed.items():
        if not rows:
            continue
        if "Status" in rows[0]:
            for index, row in enumerate(rows, start=2):
                status = row.get("Status", "").strip()
                if status and status not in VALID_STATUSES:
                    errors.append(f"{path}:{index}: unknown Status {status!r}")

    for path in root.rglob("*.md"):
        if path.stat().st_size == 0:
            errors.append(f"empty Markdown file: {path}")

    if errors:
        print("BOARD_PACKAGE_CHECK FAIL")
        for error in errors:
            print(f"ERROR: {error}")
        return 2

    print("BOARD_PACKAGE_CHECK PASS")
    print(f"Project: {root}")
    print(f"Controlled CSV files: {len(csv_files)}")
    print(
        "Structural validation only; electrical and fabrication Gates remain project-specific."
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
