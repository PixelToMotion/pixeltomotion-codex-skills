#!/usr/bin/env python3
#===============================================================================
#                              PixelToMotion
#===============================================================================
# Author      : PixelToMotion
# Website     : https://www.pixeltomotion.com
# WeChat      : PixelToMotion
# File        : init_board_project.py
# Date        : 2026-12-15
# Description : Create a controlled development-board project skeleton
#===============================================================================

"""Create a controlled development-board project skeleton."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text(text, encoding="utf-8")


def write_csv(path: Path, header: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        with path.open("w", encoding="utf-8", newline="") as handle:
            csv.writer(handle).writerow(header)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("--boards", default="core,carrier")
    args = parser.parse_args()
    root = args.output.resolve()
    boards = [item.strip() for item in args.boards.split(",") if item.strip()]
    root.mkdir(parents=True, exist_ok=True)

    for name in [
        "01_references",
        "02_architecture",
        "03_pinmap",
        "04_validation",
        "05_interface_freeze",
        "integration_validation",
        "tools",
    ]:
        (root / name).mkdir(exist_ok=True)

    for board in boards:
        (root / "boards" / board / "review_input").mkdir(parents=True, exist_ok=True)

    write_text(
        root / "README.md",
        "# Development Board Project\n\nStatus: `REQUIREMENTS_OPEN`\n\nSee `PROJECT_HANDOFF.md` for current state.\n",
    )
    write_text(
        root / "PROJECT_HANDOFF.md",
        "# Project Handoff\n\nRevision: `Rev.A`\n\nStatus: `REQUIREMENTS_OPEN`\n\n## Frozen decisions\n\n## Validation evidence\n\n## Open risks\n\n## Next actions\n",
    )
    write_text(
        root / "AGENTS.md",
        """# Agent Instructions

Read `PROJECT_HANDOFF.md` and apply `pixeltomotion-board-design-flow` per board.
Preserve existing work in both automated and manual EDA workflows.
Stop affected decisions on unknown pins, unsafe voltages, ambiguous mating
or conflicting limits. Continue independent work within the approved phase.
Keep sources current and distinguish table checks, native EDA and measurements.
Controlled changes outside the approved scope require user authorization.

## 硬件研发顺序与 PCB 授权

1. 确认系统架构与接口。
2. 完成器件选型、原理图设计与评审。
3. 由用户本人逐板确认以下全部 PCB 设计输入。
   - 板卡尺寸、外形、安装孔和机械限制。
   - 层数、叠层、板材、板厚及铜厚。
   - 板厂及加工工艺、最小线宽线距、孔径。
   - 阻抗要求、布局约束及成本目标。
4. 获得用户明确许可后才可开始或恢复 PCB 布局。确认参数不等于许可布局。
5. 布局评审通过后才可布线和制造验证，包括试布、铺铜与制板文件生成。

记录适用版本、用户确认、许可及评审结论的依据。不得用默认值、已有草案或笼统授权跳过步骤。
缺少确认或许可时保留草案，不改板、不从原理图同步到 PCB，继续原理图与系统接口工作。
""",
    )
    write_text(
        root / "DESIGN_REQUIREMENTS_AND_COMPLIANCE.md",
        "# Design Requirements And Compliance\n\nStatus: `OPEN`\n\nUse the requirement matrix under `02_architecture/`.\n",
    )

    write_csv(
        root / "02_architecture" / "requirements.csv",
        [
            "Requirement_ID",
            "Category",
            "Requirement",
            "Priority",
            "Acceptance_Method",
            "Status",
            "Evidence",
            "Owner",
            "Notes",
        ],
    )
    write_csv(
        root / "01_references" / "reference_index.csv",
        ["Path", "Document", "Revision", "Scope", "Authority", "Status", "Notes"],
    )
    write_csv(
        root / "02_architecture" / "reference_reuse_matrix.csv",
        [
            "Module",
            "Decision",
            "Reference_Implementation",
            "Project_Implementation",
            "Differences",
            "Rationale",
            "Release_Evidence",
            "Status",
        ],
    )
    write_csv(
        root / "03_pinmap" / "device_pin_map.csv",
        [
            "Device",
            "Device_Pin",
            "Package_Ball",
            "Net",
            "Direction",
            "Voltage_Domain",
            "Group",
            "Termination",
            "Population",
            "Status",
            "Source",
            "Notes",
        ],
    )
    write_csv(
        root / "05_interface_freeze" / "connector_contract.csv",
        [
            "Connector",
            "Contact",
            "Local_Part",
            "Mating_Part",
            "Net",
            "Direction",
            "Category",
            "Voltage",
            "Local_Device_Ball",
            "Pair_Role",
            "Status",
            "Notes",
        ],
    )
    write_csv(
        root / "05_interface_freeze" / "mechanical_baseline.csv",
        [
            "Feature",
            "Board",
            "X_mm",
            "Y_mm",
            "Side",
            "Rotation_or_Axis",
            "Part",
            "Contact1_Rule",
            "Status",
            "Notes",
        ],
    )

    for board in boards:
        base = root / "boards" / board
        write_csv(
            base / "schematic_sheet_manifest.csv",
            [
                "Page",
                "Sheet_Name",
                "Major_Components",
                "Authoritative_Input",
                "Cross_Page_Inputs",
                "Cross_Page_Outputs",
                "Status",
                "Release_Gate",
            ],
        )
        write_csv(
            base / "schematic_checklist.csv",
            ["Page", "Block", "Check_ID", "Requirement", "Status", "Evidence_or_Notes"],
        )
        write_csv(
            base / "power_rails.csv",
            [
                "Rail",
                "Source",
                "Voltage_Min",
                "Voltage_Nom",
                "Voltage_Max",
                "Typical_Current",
                "Max_Current",
                "Enable_Source",
                "PG_Destination",
                "Sequence_Order",
                "Status",
                "Evidence",
                "Notes",
            ],
        )
        write_csv(
            base / "sheet_release_record.csv",
            [
                "Board",
                "Sheet",
                "Revision",
                "PDF",
                "Netlist",
                "BOM",
                "ERC",
                "Symbol_Footprint_Audit",
                "Reviewer",
                "Date",
                "Status",
                "Open_Items",
            ],
        )

    print(f"BOARD_PROJECT_INIT PASS: {root}")
    print(f"Boards: {', '.join(boards)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
