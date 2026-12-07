---
name: pixeltomotion-board-design-flow
description: Develop, continue, or audit complex FPGA, SoC, mixed-signal, carrier, and daughtercard boards with AI-assisted EDA or manual collaboration, from requirements and reference reuse through PCB convergence, manufacturing preparation, and first-board bring-up. Use for whole-board engineering and KiCad layout/routing; use the companion pixeltomotion-kicad-schematic-readability skill for presentation-only cleanup of existing schematics.
---

# PixelToMotion 复杂电路板 AI 开发流程

Deliver the next usable engineering artifact and its evidence, within the user's requested scope. This skill supports AI implementation as well as human drawing; a plan, construction table, or clean parser result alone is not a completed PCB task.

## Establish scope and current truth

1. Read project instructions, the current-state/risk/next-action sections of the handoff, and any active-design pointer such as `CURRENT_DESIGN.json`. Then open the board and controlled sources needed for this task. Do not mechanically load the entire project history.
2. Identify the active revision, source schematic/PCB, project rules, libraries, current interface maps, latest native checkpoint, and which outputs are stale. Resolve conflicting pointers before editing affected objects. Read-only archaeology may explain an old decision; it does not make an archived board current.
3. Count **required functions**, **physical bindings**, **connected spare/reserved resources**, and **unconnected pad groups** separately. Recompute from current rows rather than copying a historical headline. Count a powered bank and its downstream loads together.
4. Record the current authorization envelope: fixed core geometry/modules, movable parts, permitted routing/footprint changes, frozen electrical interfaces, process limits, and intended prototype or production acceptance. Reuse existing authorization. A request to implement or converge a board authorizes ordinary necessary EDA work within that envelope; do not demand new permission for every CLI invocation or routine placement choice.
5. Preserve working originals and make reviewable copies/diffs. Ask only for missing decisions that materially affect the design or a controlled change outside authorization. Unknown pin identity, unsafe voltage, ambiguous mating, or conflicting ratings stop that affected decision; continue independent work.

`FROZEN` means approved revision input, not electrically proven. `VALIDATED` must name scope and method: source check, native EDA, calculation, simulation, or measurement. Keep `OPEN/PROVISIONAL`, accepted prototype risks, and production release separate. No built board means no measured hardware claims.

## Choose the working mode

- **New design or phase change:** read [workflow-gates.md](references/workflow-gates.md). Partition only the boards the product needs. Optional starter and structural validator are bundled; resolve `scripts/` relative to this skill, not the user's repository:

  ```text
  python <skill-directory>/scripts/init_board_project.py <output-directory> --boards core,carrier
  python <skill-directory>/scripts/validate_board_package.py <project-directory>
  ```

  These create/check tables; they do not synthesize circuits, run ERC/DRC, or certify hardware. Follow an existing project's schema rather than imposing the starter layout. Read [artifact-schemas.md](references/artifact-schemas.md) when creating controlled tables.
- **Complex-board implementation, dense BGA, reference transplant, or branch merge:** read [ai-complex-board-playbook.md](references/ai-complex-board-playbook.md). It contains the operational invariants learned during SoC core/carrier convergence.
- **PCB layout/routing or DSN/SES/Freerouting:** also read [pcb-layout-routing-convergence.md](references/pcb-layout-routing-convergence.md). Tool/version-specific observations are diagnostic leads, not universal restrictions.
- **Copper-fill DFM, mounting-hole clearance, fabrication release or factory CAM changes:** read [copper-dfm-and-mounting-keepouts.md](references/copper-dfm-and-mounting-keepouts.md). Apply its filled-copper and fastener-envelope checks during PCB work, not only after a factory reports a problem.
- **User draws in EDA:** read [manual-eda-collaboration.md](references/manual-eda-collaboration.md). Give a drawable unit with exact pins, values, sources and required return evidence.
- **Existing schematic needs visual cleanup:** use the independent `pixeltomotion-kicad-schematic-readability` companion as described below. Do not restart an already readable schematic just because an old snapshot was poor.
- **Focused electrical/system review:** read the applicable sections of [engineering-review-checklists.md](references/engineering-review-checklists.md). Do not expand a routing request into a new component-selection or simulation project without a concrete dependency.

## Develop the board

1. **Requirements and architecture.** Separate hard limits, targets, exclusions and simultaneous-use modes. Establish bandwidth, power, thermal, pin/bank and software/boot feasibility, board partition and acceptance tests. Distinguish first-board functional goals from full-rate or production claims.
2. **Reference reuse.** Prefer relevant official evaluation boards, checklists and device guides; respect user-selected qualified references. Audit proven third-party modules where useful. Classify each block `REUSE/REUSE_WITH_AUDIT/ADAPT/REDESIGN/DELETE`, with source revision, differences and rationale. Preserve mature working topology and layout when conditions match. For memory/storage, reuse includes geometry, vias, power, decoupling and reference planes, not only schematic nets.
3. **Parts and exact geometry.** Follow the project's permitted footprint sources and modification policy. Prefer audited existing exact objects over recreating them. Do not impose another project's footprint policy, EDA brand, layer count or machine paths. If creation/conversion is permitted, treat it as separate package engineering with vendor land-pattern, pad numbering, EP, Pin 1, mask/paste, mechanical and assembly review. A name or suffix match is insufficient.
4. **Pins and interfaces.** Build physical ball/pad/contact rows covering signal, power, ground, reference, strap, NC/DNU and spare resources. Check exact device/package databases, P/N, clock capability, banks, voltage, direction, power-off state and cross-board mating. Resource feasibility or generated XDC is not a vendor implementation pass. Do not repurpose an unused-looking pin without checking its ownership and attached load.
5. **Power, clocks and reset.** Close worst-case load and startup budgets, sequence/fault truth tables, straps, PG/EN/reset ownership, clock accuracy/jitter and no-backpower paths. Exact programmed oscillators require the complete order code/configuration. Ordinary R/C/L can remain controlled by value/rating/tolerance/package where project policy allows; do not overselect brands, but preserve required dielectric and effective capacitance.
6. **Schematic implementation.** Implement with the authorized native tools or controlled generation path. Provide editable sources, native PDF, BOM, netlist, ERC and source/revision record. Compare actual exported physical pins, values, footprints and population to controlled tables. Check electrical-type coverage; all-bidirectional symbols can hide driver conflicts behind ERC zero. Release only reviewed interfaces into dependent routing.
7. **PCB construction.** Copy approved project/rule files before loading a new PCB copy. Respect fixed modules and approved geometry while moving permitted peripherals and routing functional batches. Track exact added/retired copper, poses and pad changes. Preserve old pad connectivity and protected material; a new signal route that splits an old plane has not improved the board. Plan high-speed escapes/return paths before general routing. Before routing near mounting holes, reserve the actual screw/washer/standoff contact envelope separately from drill clearance; solder mask and a hole-only footprint are insufficient mechanical protection.
8. **Review and converge.** At meaningful interface/block/merge checkpoints, refill and run native checks under verified rules, compare schematic/PCB physical identity, classify findings and remaining pad groups, and resolve batch regressions. Zero unconnected, zero copper DRC, all DRC dispositions, timing, impedance and hardware function are different claims.
9. **Manufacturing and procurement.** Produce revision-matched Gerber/ODB++ as supported, drills, job/IPC/netlist, stack/process notes, BOM/CPL, assembly/Pin 1/DNP drawings, and audit the actual archive contents. Inspect refilled copper and exported Gerbers for microgaps, slivers and narrow necks; distinguish intended same-net connections from required isolation before filling or removing copper. Review factory order stackup, substitutions, package units, supply and orientation. When factory CAM changes arrive, compare them to the sent originals and original netlist rather than accepting screenshots as electrical equivalence. Prepare reviewable files before any required final approval; sending orders/messages/payment needs its own authorization.
10. **First board.** Use a staged current-limited bring-up plan tied to requirements: resistance, rails/ramp/reference/reset, boot/recovery, memory/storage, interfaces, analog and simultaneous operation. Implement prerequisites at the point they are needed: a DDR reference wait must happen before DDR initialization/training, including JTAG paths. Record instruments, firmware, conditions and raw data; calculations or replay never become measurements.

## Companion schematic-readability skill

Keep two shareable packages: this main workflow and `pixeltomotion-kicad-schematic-readability`. The main workflow works without the companion for architecture, electrical implementation and PCB convergence. For actual cleanup, locate the installed companion by its catalog entry or a supplied package path, read its **exact `SKILL.md`**, and follow its own scripts/references. If missing, identify the missing package and request installation or delivery when cleanup is necessary; do not claim it was invoked or fabricate a substitute validation result.

Pass the companion: current root schematic/project and libraries, approved electrical baseline and native exports, desired cleanup scope, PCB/constraint dependencies, identity/net-name restrictions, output directory and export tool version. It returns editable drawings, native PDF/ERC/XML, physical-pin/metadata comparison, net/hierarchy mapping, visual review and unresolved limits. Keep PCB, electrical ECOs and footprint geometry outside presentation-only work. The main workflow reviews that evidence and resumes at the prior Gate; cleanup alone does not release the PCB. A standalone cleanup request can invoke the companion directly.

## Validate at the right cadence

- During related edits, use only necessary local geometry/pin/domain/topology checks. Do not run full native DRC after each segment, via or component. Immediately check high-risk identity/voltage/safety changes before dependent work.
- At a completed interface, functional group, rebase/merge, stage exit or output request: verify rule files against the approved baseline, refill, run affected native and source checks, then the appropriate board/system regression. Fix the batch and repeat the failed coverage; do not repeat unrelated full-project checks without a reason.
- Mark derived outputs stale when their source changes. Refresh at the checkpoint; do not promote against old exports. Documentation-only changes need no EDA rebuild.
- Use normal version-control diffs for routine work. Hash or read back selected inputs for a critical baseline, formal delivery/archive integrity, or suspected drift; avoid full-tree hash ceremonies on every turn.

## Handoff and release

Report current source/revision, actual artifact links, exact change boundary, native check scope/results, inherited versus new findings, remaining endpoints/risks, next action and its owner. When parallel work is authorized and available, use independent copies from one parent with explicit ownership; merge object deltas and validate the combined board. Independent routes that each work in private do not prove they coexist.

Do not require every possible analysis for every project. Apply the Gates and acceptance evidence justified by the user's product and risk. An explicitly accepted engineering prototype may proceed with documented risks within authorization; it remains distinct from performance validation or production release. End with a concrete editable result or a precise affected hold, while continuing work that does not depend on that hold.
