# Manual EDA Collaboration

## Contents

1. Division of responsibility
2. Drawing-package readiness
3. How to instruct the user
4. Row-to-wire translation
5. Per-sheet review
6. PCB collaboration
7. EDA automation authorization

## Division of responsibility

Use this mode when the user chooses to draw. Agree who owns each sheet/region and the EDA files; the user may own manual drawing while Codex supplies controlled inputs, calculations, audits and exported-evidence comparisons. This is an optional collaboration mode, not a restriction on authorized AI implementation.

Do not rebuild an exact footprint the user can obtain from the selected vendor/library unless evidence shows it is wrong. Verify symbol-to-ball-to-pad binding and mechanical identity instead.

## Drawing-package readiness

Mark a page `FROZEN_FOR_DRAWING` only when the user can draw it without inventing:

- complete orderable part and package;
- device pin/ball to exact net;
- direction and voltage domain;
- local R/C/L values and population status;
- default pull, enable, reset, power-off behavior;
- NC/DNU/reserved/exposed-pad handling;
- cross-page ports and test points;
- authoritative document/revision/pages;
- explicit items deferred to PCB or prototype.

If an exact EDA footprint remains user-owned, freeze the electrical ball map and mark only the binding review open.

## How to instruct the user

Give instructions in this order:

1. Exact sheet name and objective.
2. Exact parts to place.
3. Authoritative construction table and explanatory spec.
4. How to interpret each column.
5. One representative row-to-wire example.
6. Power/domain/default-state notes.
7. Prohibited substitutions or assumptions.
8. Required exports and destination.

Start with one sheet or interface. Review it before scaling the same library and naming approach across the project.

## Row-to-wire translation

Device table example:

```csv
Device,Device_Pin,Package_Ball,Net
U_MEM,DQ0,E3,MEM_DQ6
```

Translate to:

```text
U_MEM symbol pin DQ0 / package ball E3 -> net label MEM_DQ6
```

Do not rename the net to `DQ0` or connect it to the processor's numeric DQ0 merely because names look similar.

Connector example:

```csv
Connector,Contact,Net
J1,1,LINK0_P
```

Translate to `J1 pin 1 -> LINK0_P`. Contact number is not an EDA pad sequence to reverse based on visual orientation.

Regulator example:

```csv
Block,Pin_or_Function,Connect_To,Value_or_Part
U_BUCK,FB_TOP,VOUT,100k_1pct
```

Translate to a 100k 1% upper feedback resistor connected from VOUT to FB, after verifying the table/spec defines the other end.

## Per-sheet review

Require:

- single-sheet PDF;
- BOM with exact MPN and DNP state;
- netlist/EDIF preserving nets and reference designators;
- ERC report;
- symbol and footprint pin preview for BGA, fine-pitch, connectors, and multi-unit symbols.

Review:

1. Every controlled row appears exactly once where expected.
2. Symbol pin and package ball agree with vendor data.
3. Exact net spelling and cross-page ports agree.
4. P/N, byte-lane, clock, and direction groups remain intact.
5. Domain, absolute limits, pulls, defaults, and power-off behavior agree.
6. NC/DNU/reserved/exposed-pad treatment is explicit.
7. Series elements are on the correct source/load side.
8. Test points do not create prohibited high-speed stubs.
9. ERC warnings have written rationale rather than hidden suppression.

Save evidence in a controlled `review_input/` directory and update the page release record.

## PCB collaboration

Allow early PCB work in layers:

- `FROZEN_FOR_PRELAYOUT`: board outline, holes, exact connector coordinates, component zones, provisional stack placeholders.
- placement release: reviewed schematic interfaces and exact footprints.
- routing release: exact fabricator stack/impedance, constraints, escape and return strategy, power-current sign-off.
- fabrication release: DRC/DFM/netlist/mechanical/BOM/manufacturing evidence closed.

Tell the user exactly which regions may proceed and which must remain as occupancy placeholders.

## EDA automation authorization

Respect the current project authorization, including earlier approvals that remain applicable. A request to implement or converge a board permits necessary ordinary EDA operations within that scope; do not ask for every tool or edit. Preserve user-owned files and active manual work. Confirm only an unapproved controlled/destructive change or missing consequential decision; continue independent work while that decision is open.
