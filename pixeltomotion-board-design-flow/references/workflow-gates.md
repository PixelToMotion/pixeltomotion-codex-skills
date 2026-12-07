# Workflow And Gates

## Contents

1. Phase model
2. Phase 0 - requirements
3. Phase 1 - architecture
4. Phase 2 - evidence and reuse
5. Phase 3 - parts and interfaces
6. Phase 4 - electrical construction package
7. Phase 5 - schematic release
8. Phase 6 - PCB prelayout and routing
9. Phase 7 - fabrication release
10. Phase 8 - bring-up and validation
11. Change control and handoff

## Phase model

Track each board separately. A multi-board project may have the core at schematic drawing, carrier at architecture, and a daughtercard at requirements. Do not collapse these into one project-wide word such as "done."

| Phase | Minimum output | Exit evidence |
|---|---|---|
| 0 Requirements | Requirement/compliance matrix | User-approved acceptance boundaries |
| 1 Architecture | Board partition, bandwidth, power/clock/reset ownership | Feasibility review |
| 2 Evidence/reuse | Reference index and reuse matrix | Source conflicts resolved or held open |
| 3 Parts/interfaces | BOM candidates, pin resources, connector contracts, mechanics | Complete order codes and checked maps |
| 4 Construction package | Sheet manifest, pin tables, power calculations, checklists | `FROZEN_FOR_DRAWING` evidence |
| 5 Schematic release | PDFs, netlists, BOM, ERC, pin/footprint audit | All sheet Gates closed |
| 6 PCB | Stackup, constraints, placement, routes, PI/thermal/mechanical review | DRC/DFM and interface reports |
| 7 Fabrication | Gerber/ODB++, drill, IPC/netlist, assembly, BOM, CPL | Signed fabrication Gate |
| 8 Bring-up | Test plan, measurements, issues, acceptance results | Requirement-by-requirement validation |

## Phase 0 - requirements

Capture:

- use cases and simultaneous operating modes;
- interfaces, rates, resolution, latency, noise, accuracy, and safety;
- power input range, environment, cooling, and duty cycle;
- size, mounting, connector access, cable/optical envelope, layers, and board-fabricator limits;
- cost, sourcing, lifecycle, industrial/commercial grades, substitutions, and assembly capability;
- software/boot/update/recovery behavior;
- explicit exclusions and prototype-versus-product acceptance limits.

Turn adjectives into tests. "High speed" requires a rate and error criterion. "16-bit accurate" requires load, settling window, temperature, bandwidth, and error band.

Exit only when unresolved requirements are tagged with impact and an owner.

## Phase 1 - architecture

Produce:

- board/function partition and interface diagram;
- raw and sustained bandwidth calculations;
- FPGA/SoC bank, transceiver, clock, memory, and DMA feasibility;
- power-tree ownership and worst-case source allocation;
- reset, boot, update, recovery, and controlled shutdown ownership;
- safety architecture independent of software where required;
- initial board dimensions and connector zones.

Reject architectures that only "fit pins" but cannot meet bandwidth, power, return-path, timing, thermal, or mechanical constraints.

## Phase 2 - evidence and reuse

Index every source with filename, revision/date, scope, and authority. For each reference block record:

| Module | Decision | Project implementation | Difference/rationale | Release evidence |
|---|---|---|---|---|
| Example PHY | ADAPT | Different temperature suffix | Same electrical family, project requires industrial grade | Datasheet, strap table, SI test |

Reference-board operation is useful evidence, but never closes project-specific load, abnormal-power, SI/PI, thermal, or mechanical Gates.

## Phase 3 - parts and interfaces

Freeze complete orderable suffixes and capture:

- symbol pin number/name and package ball/pad;
- package dimensions, pitch, Pin 1, exposed pad, NC/DNU/reserved behavior;
- voltage/absolute limits, temperature, lifecycle, stocking, alternatives;
- mating part, board side, top/bottom view, contact numbering, stack height, current, insertion limits;
- board outline, holes, keepouts, coordinate system, tolerance chain, and 1:1/3D validation plan.

Create deterministic checks for contact count, duplicate pins, missing P/N members, voltage-domain conflicts, mandatory grounds/power, and cross-board one-to-one mappings.

## Phase 4 - electrical construction package

For each board create:

- sheet manifest;
- controlled BOM;
- device-ball and connector-contact construction tables;
- rail budget, regulator calculation, sequence and fault truth tables;
- clock/reset/default-state tables;
- decoupling and termination strategy;
- schematic checklist and explicit `HOLD-*` items;
- PCB prelayout baseline.

`FROZEN_FOR_DRAWING` requires enough information to draw without inventing an electrical decision. It may retain clearly marked fabrication holds such as final stackup, XPE, exact footprint binding, or prototype performance.

## Phase 5 - schematic release

Release per sheet. Require:

- PDF and revision;
- BOM and netlist/EDIF preserving reference designators and net names;
- ERC report with rationale for retained warnings;
- symbol-to-footprint pin audit;
- source document/revision/pages;
- unresolved provisional values and reviewer/date.

Review balls/pads, domains, P/N, directions, default states, cross-page spelling, NC/DNU, exposed pads, no-backpower, test points, and source-to-load series placement.

Release the affected interface into dependent routing when its electrical identity and required sheets pass; independent reviewed regions can proceed. An existing authorized PCB task need not repeat completed schematic Gates without a concrete conflict.

## Phase 6 - PCB prelayout and routing

Progress in this order:

1. Lock board outline, connector/hole coordinates, mating views, and keepouts. Reserve complete fastener contact/access envelopes separately from drill clearance before nearby routing; dimensions and margins must be explicit.
2. Obtain exact order stackup, copper, dielectric, Dk/Df, impedance structures, minimum features, via options, surface finish, and assembly limits.
3. Place critical topology: memory, clocks, references, switch-mode loops, analog front ends, high-speed connectors, and protection.
4. Establish timing/length constraints from budgets, not aesthetic equality.
5. Route return paths and reference transitions with signals.
6. Review PDN, current density, copper neck-downs, thermal paths, crosstalk, ESD discharge paths, and test access.
7. Run DRC, DFM, 3D/envelope, and exported-netlist comparison. Inspect actual filled copper and exported Gerbers for microgaps/slivers/necks; use [copper-dfm-and-mounting-keepouts.md](copper-dfm-and-mounting-keepouts.md) rather than treating zero unconnected or hole-only clearance as sufficient.

Placeholder widths are allowed for space planning only. Recalculate after any stackup change. Preserve applicable mature reference modules instead of rebuilding them to an obsolete project baseline. Use the actual project rules and native pad groups; see the complex-board playbook for protected material and merge checks.

## Phase 7 - fabrication release

Separate manufacturing-data readiness, factory preflight, authorized engineering-sample risk acceptance, order placement, and formal production release. No first-board measurements is expected before a prototype order; it is not a reason to prohibit all prototypes or to claim their performance in advance. Apply the project’s defined release authority and risk-proportionate evidence rather than requiring every possible analysis.

For a requested review, use [kicad-happy-system-review.md](kicad-happy-system-review.md): validate automated candidates, review paired core/carrier paths and power/boot modes, and state an explicit prototype recommendation. Close repaired blockers against the actual final revision; do not carry stale issues forward or infer hardware success from nominal matching/zero DRC.

Archive:

- selected order stack and impedance calculator output;
- schematic/PCB revisions and clean or dispositioned ERC/DRC;
- generated netlist/interface-check results;
- Gerber/ODB++, drills, fabrication/assembly drawings, stack notes, impedance table, coupon request;
- BOM with approved substitutes, lifecycle and availability;
- centroid/CPL and polarity/Pin 1 assembly review;
- 1:1 connector overlay, 3D envelope, mating-sample plan;
- all-layer filled-copper microgap/neck dispositions and mounting fastener envelope evidence;
- when factory CAM changes are received, sent-versus-production alignment and independent original-netlist pad/barrel connectivity comparison, with compensation distinguished from circuit changes;
- SI/PI/thermal analyses required by project risk;
- signed release checklist.

## Phase 8 - bring-up and validation

Start with current-limited input and no optional cards. Validate in stages:

1. Shorts and resistance-to-ground baseline.
2. Individual rails, ripple, startup, shutdown, abrupt unplug, PG/reset/clock and reference-settling measurements. Implement any required DDR-reference wait before DDR initialization/training in every boot/debug path, not in application main.
3. Boot/recovery and storage.
4. Memory training/stress and thermal soak.
5. Low-speed interfaces.
6. High-speed links with error counters, eye/TDR where required, voltage and temperature corners.
7. Analog noise, linearity, settling, bandwidth, clock jitter, and calibrated accuracy.
8. Fault injection, overcurrent, card short, no-backpower, watchdog, emergency/safe state.
9. Simultaneous-use modes and end-to-end bandwidth.

Log instrument, probe, setup, firmware/bitstream, ambient, limits, raw result, and pass/fail.

## Change control and handoff

For every frozen change:

1. Record reason and affected requirements.
2. Update authoritative machine-readable source first.
3. Regenerate derived tables/documents.
4. Rerun relevant checks.
5. Assess already-drawn schematic/PCB and compatibility impact.
6. Update high-level handoff and release status.

Never use a narrative-only edit to conceal an unchanged source artifact.
