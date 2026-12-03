# Controlled Artifact Schemas

## Contents

1. Recommended project layout
2. Status vocabulary
3. Requirement matrix
4. Reference index and reuse matrix
5. Device pin table
6. Connector contract
7. Sheet manifest
8. Power rail and sequence tables
9. Review evidence
10. Validation rules

## Recommended project layout

```text
project/
  AGENTS.md
  README.md
  PROJECT_HANDOFF.md
  DESIGN_REQUIREMENTS_AND_COMPLIANCE.md
  01_references/
  02_architecture/
  03_pinmap/
  04_validation/
  05_interface_freeze/
  boards/<board-name>/
    review_input/
  integration_validation/
  tools/
```

Use numbered folders only when they help the team navigate. The truth hierarchy matters more than numbering.

## Status vocabulary

Use a `Status` column on controlled rows:

- `LOCKED` or `FROZEN`: approved Rev input.
- `FROZEN_FOR_DRAWING`: drawable but not production-released.
- `VALIDATED`: evidence exists; add evidence field.
- `PROVISIONAL`: selected direction, incomplete proof.
- `OPEN` or `PENDING`: unresolved.
- `RISK`: known concern requiring closure or explicit acceptance.
- `DNP`/`NOT_CONNECTED`: population/connectivity, not maturity status.

## Requirement matrix

```csv
Requirement_ID,Category,Requirement,Priority,Acceptance_Method,Status,Evidence,Owner,Notes
SYS-001,Interface,Example requirement,MUST,Measured test,OPEN,,USER,
```

Separate requirement from implementation. Do not mark a requirement validated because an implementation was merely selected.

## Reference index and reuse matrix

Reference index:

```csv
Path,Document,Revision,Scope,Authority,Status,Notes
```

Reuse matrix:

```csv
Module,Decision,Reference_Implementation,Project_Implementation,Differences,Rationale,Release_Evidence,Status
```

Allowed decisions: `REUSE`, `REUSE_WITH_AUDIT`, `ADAPT`, `REDESIGN`, `DELETE`.

## Device pin table

```csv
Device,Device_Pin,Package_Ball,Net,Direction,Voltage_Domain,Group,Termination,Population,Status,Source,Notes
```

Rules:

- one physical ball/pad per row;
- include power, ground, NC, DNU, exposed pad, reserved, references, calibration, straps, and test-only pins;
- distinguish symbol pin name from package ball;
- use explicit groups for byte lanes, differential pairs, clock groups, and banks;
- record exact datasheet revision/page/table.

## Connector contract

```csv
Connector,Contact,Local_Part,Mating_Part,Net,Direction,Category,Voltage,Local_Device_Ball,Pair_Role,Status,Notes
```

Add a mechanical table:

```csv
Feature,Board,X_mm,Y_mm,Side,Rotation_or_Axis,Part,Contact1_Rule,Status,Notes
```

Never infer mating Contact 1 from an EDA rotation alone. Record view, board side, and physical overlay evidence.

## Sheet manifest

```csv
Page,Sheet_Name,Major_Components,Authoritative_Input,Cross_Page_Inputs,Cross_Page_Outputs,Status,Release_Gate
```

The manifest groups work. It never overrides pin tables. Use exact net names in construction tables; group aliases in the manifest must be clearly recognizable as aliases.

## Power rail and sequence tables

Rail table:

```csv
Rail,Source,Voltage_Min,Voltage_Nom,Voltage_Max,Typical_Current,Max_Current,Enable_Source,PG_Destination,Sequence_Order,Status,Evidence,Notes
```

Regulator construction table:

```csv
Block,Pin_or_Function,Connect_To,Value_or_Part,Status,Source,Notes
```

Sequence/fault truth table:

```csv
State,Input_Condition,Rail_Enables,Reset_State,Interface_State,Safe_Action,Status,Notes
```

Include controlled shutdown and abrupt loss. Open-drain nets must identify pull-up domain and tolerance.

## Review evidence

Per-sheet record:

```csv
Board,Sheet,Revision,PDF,Netlist,BOM,ERC,Symbol_Footprint_Audit,Reviewer,Date,Status,Open_Items
```

Fabrication record:

```csv
Board,Revision,Stackup,Impedance_Report,ERC,DRC,DFM,Netlist_Check,3D_Check,BOM_Check,Gerber_or_ODB,Reviewer,Date,Status
```

Prototype result:

```csv
Test_ID,Requirement_ID,Board,Setup,Firmware,Environment,Limit,Result,Pass_Fail,Evidence_File,Date,Notes
```

## Validation rules

At minimum check:

- required files and parseable CSV/JSON;
- unique device balls and connector contacts;
- expected contact/pin counts;
- exact P/N pair membership and domain equality;
- mandatory ground/power counts;
- no duplicate allocation of scarce FPGA resources;
- cross-board net/direction/voltage agreement;
- rail enable sequence and reset ownership;
- complete orderable part numbers and non-placeholder footprints;
- stale superseded part names or decisions;
- manifests reference existing authoritative inputs.

Project-specific scripts must encode the actual package and interface invariants. A generic validator cannot prove electrical correctness.

## Optional construction and delivery records

Use when the workflow needs them; adapt to existing project schemas. These additional records are not electrically validated by the generic package validator.

```csv
Parent_Revision,Batch,Owner,Object_UUID,Action,Object_Type,Net,Before,After,Reason,Evidence
```

`Action` distinguishes added, retired and modified copper; keep placement, pad, zone and rule changes identifiable. Add exact borrowed-net debt and repayment records for joint routing. A baseline name without source identity is insufficient for a merge.

```csv
Net,Source_Ref,Source_Pad,Destination_Ref,Destination_Pad,Path_ID,Board_Revision,Layer_Lengths_mm,Via_Barrels_mm,Nominal_PCB_ps,Package_ps,Other_Board_ps,Assumptions,Status,Evidence
```

Whole-net copper inventory is a separate metric. Do not populate endpoint delay fields from inventory length or omit unexplored branch/loop ambiguity.

```csv
Reference,Population,Assembly_Type,Value,Package_System,Package_Dimensions,MPN,Supplier_Code,Side,X_mm,Y_mm,Rotation,Source_Revision,Status,Evidence
```

Separate factory/mall stock observations, assembly-warehouse availability and reserved quantity in sourcing records, with timestamp/region and MOQ/lead time. This table is a cross-check aid, not a universal factory upload format. Compare every FIT reference to CPL and native positions, and account explicitly for DNP/THT/copper-only positions.
