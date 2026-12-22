# AI complex-board engineering playbook

Reusable lessons from dense SoC core-board and carrier convergence. These are workflow invariants, not a transferable board design, verified product or mandatory stackup. Apply the target project's actual authorization, device data, tool versions and manufacturing process. The learning case reached native physical connectivity and manufacturing-data preparation; it had no fabricated or powered first board. Do not market these lessons as measured hardware performance or a priority/“first” claim.

## Contents

1. Current truth and project boundaries
2. Reuse whole engineering modules
3. Build and inspect physical connectivity
4. Work in functional batches and merge deltas
5. Interpret checks and path evidence
6. Impedance, timing and actual manufacturing
7. Mating, side transforms and assembly
8. Procurement and component identity
9. First-board software and measurement prerequisites
10. Portable delivery and task scenarios

## 1. Current truth and project boundaries

Find the active-design pointer, recent handoff, board source and native checkpoint before selecting files. Archive, readable source, electrical snapshot, trial route and current manufacturing package may all coexist. Names such as “final”, a high version number or a recently generated PNG are not authority. Record source revision and evidence coverage with each result.

Separate counts that answer different questions. Required functions, connected spare routes and physical I/O bindings are different quantities; a scope reduction can change their totals independently. Count NC/reserved contacts, physical bindings, required functions and currently connected groups directly from current controlled rows and native sources rather than inheriting another project's pin budget.

Explicitly identify approved geometry, footprint policy, fixed modules, permitted peripheral movement and user-chosen prototype risks. A generic skill must not export one project's six/eight-layer decision, board size, footprint-generation ban, Windows path, model choice or account budget as a rule for everyone. Do not restart selection, schematic review or simulation when the authorized task is PCB construction and no dependency requires it.

## 2. Reuse whole engineering modules

Reference quality includes provenance, exact source format/revision and applicable conditions. A PDF image may explain topology but cannot establish original via barrels, pad geometry or fill settings. Obtain the native reference where layout reuse matters; preserve the original read-only.

For a suitable DDR/eMMC module, audit and preserve as a unit:

- exact processor/memory/storage package and physical pad numbering/geometry;
- relative positions, orientations, escapes, tracks/arcs, via types/drills/layer spans;
- rail sources, decoupling, VREF, termination, ZQ, pull/default networks;
- plane assignments, copper/keepout boundaries, thermal/solid settings and real filled reference material;
- byte-lane/ball/net mapping, voltage, controller/boot configuration and fabrication assumptions.

A package change is a complete ball/bank/rail/connector remap, not a model-name edit. Match every power, ground, reference, special, NC/DNU and peripheral ball, not only user I/O. Trace shorts/disconnections to differences from original objects before “fixing” the mature block. Reference operation does not verify a new stackup, process, assembly or speed.

Keep a protected-object inventory and, where needed, protected material/region comparison. Exact object counts alone do not establish preservation: the same zone can have a changed polygon or a new cutout; unchanged signal copper can lose its return plane. Treat module resistors, capacitors and reference planes as protected when the project specifies them.

## 3. Build and inspect physical connectivity

Use actual `(reference, pad number, object UUID, net, layer, geometry)` identities. Net names, expected coordinates, display labels or a router graph node cannot substitute for native pad contact. Verify symbol pin → package ball → footprint pad → board net → local connector → mating contact → remote endpoint.

Represent each net as native connected components containing real pads. For `k` required disconnected components, `k−1` is a minimum number of joins, not necessarily the number of ratsnest/report rows or a routability proof. Record both raw native unconnected items and deduplicated remaining pad-group joins with the algorithm stated. Include old groups and single-pad islands where electrically relevant; do not manufacture a lower count by deleting a group or declaring a required pad NC.

Check real physical copper width/contact. A centerline touching a pad at zero width, the wrong layer, a stale fill or a minuscule fragment can fool a custom graph. Confirm with native geometry and connectivity after refill. For critical routes, use clearance-aware copper envelopes and an independent native check; state whether the tested width is a construction minimum or a signed impedance geometry.

Power/ground must reach every required old and new pad, with usable width/current return. One large zone or a new via is not proof. A high-priority zone, keepout or new route may cut an existing plane into islands. Track plane material loss, thermal spoke adequacy, reference continuity and source-to-load paths alongside signal closure.

## 4. Work in functional batches and merge deltas

Before loading a PCB copy, copy approved project/rule files under the matching basename. Do not let the EDA application create default rules first. Before batch native DRC compare only those small configuration files to a named approved parent (or review their authorized diff). A test run under drifted defaults is invalid evidence; keep its diagnostic record without calling the board faulty under approved rules.

Define each batch by owned nets/regions/endpoints, permitted movable parts, protected objects, output location and checkpoint. Use local checks during construction and full native checks at completed functional groups, stage exits and merges. Do not refill and run whole-board DRC for each segment or micro-edit.

For a branch or agent, when delegation is authorized:

1. Start from one exact shared parent and isolate working copies; no shared mutable PCB.
2. Record **added**, **retired**, **modified** copper UUIDs and original/new geometry, net and layers; record changed poses, pads, zones, fields and rules separately.
3. Declare overlap/borrowed resources explicitly. Temporarily removed obstructing nets are debt with exact pads/objects and an owner. Restore them in the same combined batch before promoting the checkpoint.
4. Rebase stale work to the current shared parent before further routing. Apply deltas by identity, checking source objects still match; never overwrite the main board with a private complete file.
5. Detect added/added collisions, retired/modified conflicts, stale references, fill/plane splitting and conflicting peripheral moves. Separate branches reaching endpoints does not prove simultaneous feasibility.
6. Native-refill and validate the **combined** board, including old pad groups/protected material and cross-board interfaces. Private “whole net” evidence stays private until this succeeds.

Keep a concise ledger such as:

```text
parent revision | batch/owner | net and exact endpoints | add/retire/modify IDs
pose/pad/rule deltas | borrowed-net debt and repayment | protected material result
native checkpoint and rules source | remaining groups | evidence scope
```

Prefer useful checkpoints and Git diffs to per-turn archive/hash proliferation. Failed candidates can remain isolated and clearly rejected for diagnosis; never accidentally choose one as the next parent.

## 5. Interpret checks and path evidence

Maintain distinct claims:

| Evidence | Establishes | Does not establish |
|---|---|---|
| Controlled tables/schema | Parsed rows and implemented checked invariants | Correct exported circuit or hardware |
| Native ERC | Rules exercised with present pin types/exclusions | Correct power/output semantics when all pins are bidirectional |
| Native zero unconnected | Native pad connectivity under present fills | DRC zero, adequate width/current or timing |
| Native manufacturing DRC | Configured geometry/rule checks | Missing rule coverage, real stackup or functional performance |
| Native netlist parity | Compared physical identities/net groups | SI/PI, mating direction or power-on behavior |
| Calculation/simulation | Stated model and assumptions | Real instrument measurement |
| Gerber/BOM/CPL/archive audit | Export consistency and reviewed file contents | Factory process acceptance, locked stock or successful first board |

For auxiliary analyzers, retain raw results, finding ID, exact objects, severity, confidence and source. Classify confirmed, false positive, inherited, out-of-scope or unresolved with evidence. Example rebuttals include native physical groups, correctly transformed coordinates, actual rule settings and official device data. A tool warning is not automatically a defect; native DRC is not automatically proof of everything. Do not “fix” a false positive by altering correct hardware, nor waive a real native finding solely because a heuristic disagrees.

An optional toolchain used in the learning case was [kicad-happy](https://github.com/aklofas/kicad-happy). If installed and appropriate, locate and read its actual `kicad`/related skill instructions; run applicable schematic, full-PCB, cross-analysis, EMC and manufacturing analyzers with the required inputs. Account for skipped thermal, simulation or lifecycle coverage instead of treating absent findings as pass. Its scripts and dependencies are a separate installation, not bundled by this workflow. Triage results against native files, current rules and official part data; a score alone is not release evidence.

Compare inherited findings by rule and affected objects, not only totals. `19 errors before, 19 after` can hide repaired and newly introduced errors. Report accepted known courtyard conflicts, dangling objects and real copper failures separately; do not relabel inherited errors as DRC zero or add blanket exclusions.

For length/delay, distinguish:

- **copper inventory:** sum of all segments/vias on a net, including branches, stubs and detached objects;
- **endpoint path:** actual contiguous physical route between named pads, including series elements, layer transitions and via barrel contribution;
- **timing budget:** source/receiver/package/connector/card/cable/PCB propagation plus setup/hold/jitter and tolerances.

Trace physical paths, document branch/loop selection and separate detached inventory. Never use whole-net inventory as DDR length/skew, or a connector-only branch as the full CPU path. Multi-board compensation must combine the exact core and carrier revisions, package delay and attached card path; core geometric equality alone is not a system timing sign-off.

## 6. Impedance, timing and actual manufacturing

Record actual order stackup/material, copper thickness, dielectric thickness, Dk/Df assumptions/frequency, trace cross-section, soldermask and process tolerances. Distinguish historical native metadata, currently selected order settings and factory-approved build. A fabricator order change requires reviewing geometry/timing consequences even if PCB copper is unchanged.

A nominal two-dimensional continuous-reference calculation is one ideal cross-section. It does not include launch, neck-down, vias, plane splits, coupling variation, tolerance or full channel. Alternative nominal models are not process min/max bounds. Do not label a nominal 50/100-ohm target as all-path signed impedance, or invent a success probability from it.

Check every relevant segment's layer/reference, nearby plane edges/holes/voids, transitions, return vias and power splits. Use suitable SI/PI tools where required and available; when out of scope, document the unverified risk rather than presenting a skipped analysis as pass. A user may accept risk for an engineering sample; that changes the release boundary, not the electrical result.

Manufacturing instructions must state via type/layer span, drill/annulus, via-in-pad resin fill/copper cap, copper/finish and stencil requirements when applicable. A routine multilayer order does not implicitly include HDI or POFV. Confirm capability/order acceptance before asserting process closure.

## 7. Mating, side transforms and assembly

Record the exact local/mating MPN, contact numbering, view direction, board face, Pin 1 and native coordinate convention. Derive a transform from physical mating views and verify **every** contact against original module data. Rotation, native Flip and mirroring have different handedness; a plausible screenshot can reverse row ordering. Prefer native instance operations over manually editing footprint geometry. A project-approved footprint modification remains a specific approved exception with evidence.

Do not generalize a particular connector's odd/even swap to other connectors. A module-side Pin 1 arrow may need to indicate a different native PCB pad after the verified mating transform. Trace camera/other module pins through local and core connectors and preserve the controlled mapping.

Inspect insertion depth, lens/cable/plug access, exposed board face, standoffs, multiple rigid-connector alignment, tolerance/coplanarity and board warp. Connector-center coincidence does not prove a manufacturer permits several connectors to mate simultaneously. Use dimensioned overlays and physical samples when models are incomplete.

A 3D rendering with missing connectors/modules is an incomplete assembly view, not collision-free evidence. List missing models and unknown extents. Silkscreen must be readable from the actual side and outside core/module projections where requested; measure real strokes versus mask and keepout, not only text anchor points.

## 8. Procurement and component identity

Use a BOM/sourcing skill when available and required by the host environment. Preserve schematic/PCB metadata ownership and record any assembly-only approved ECO. Do not silently substitute during export or factory matching.

- Confirm complete IC/oscillator/storage order codes, package, temperature and programmed configuration. A generic oscillator family or frequency does not establish the exact suffix, output type, voltage, enable function or factory programming.
- Write package systems explicitly: **imperial 0402 = metric 1005 (about 1.0 × 0.5 mm)**; **metric 0402 = imperial 01005 (about 0.4 × 0.2 mm)**. Supplier labels can mix them. Verify dimensions, rating and land-pattern compatibility, not label text alone.
- Preserve original X7R/X5R requirements by position. Do not upgrade/downgrade all capacitors blindly; a memory reference may legitimately specify X5R while another group requires X7R. Also verify voltage, DC bias/effective capacitance, tolerance, ESR/ESL/current and temperature where relevant.
- Ordinary R/C/L need appropriate ratings/package and controlled values; avoid needless exact-brand freezes. Precision relaxation or a changed divider value still needs electrical justification and authorization where controlled.
- Separate observed marketplace stock, assembly warehouse stock, factory purchasing availability, MOQ/lead time and **reserved/locked material**. Timestamp and region matter. A quoted stock count is not allocated inventory, and a parts candidate is not a placed order.

Cross-check BOM versus CPL versus native positions **by reference**: FIT/DNP, THT versus SMT, face, X/Y, rotation, origin and Pin 1/polarity. A matching row count can conceal missing/duplicate references. Factory rotation conventions differ; inspect their preview rather than adding a generic B-side angle correction. Check paste/drills and mark DNP apertures for the stencil workflow; native paste on a DNP pad may still need CAM masking.

Deliver factory-process notes with the actual uploaded Gerber archive; do not leave critical instructions only in an outer ZIP or chat. Inspect final archive membership/CRC/readback and native source identity at this formal checkpoint. Record whether files were merely prepared, submitted for review, quoted, ordered, paid or assembled; these are different states.

## 9. First-board software and measurement prerequisites

Board bring-up begins before firmware reaches application `main`. Review FSBL/boot ROM/JTAG scripts, DDR setup, power/reference ramps, clock lock and strap-sampling timing for the actual silicon/package/memory revision. Do not copy an old memory vendor or different package initialization template without adaptation and validation.

For a divider-driven VREF, use Thevenin resistance and effective capacitance for a first estimate:

```text
Rth = Rtop || Rbottom
τ = Rth × Ceff
t(target fraction f) = −τ × ln(1 − f)
```

Example only: 10 kΩ / 10 kΩ and 42.5 µF give τ = 0.2125 s and about 0.979 s to 99% under an ideal step and unloaded linear model. Actual source ramp, load, tolerance, leakage and MLCC bias alter this. A PG monitoring a different reference or a nominal reset timer does not prove DDR VREF is ready.

Measure VREF and rails on the first board. If a wait is part of the mitigation, implement and audit it **before any DDR initialization/training/access**, including JTAG/debug and fallback paths; a delay in `main` is too late. Keep proposed delay, implemented code, instrument evidence and validated memory speed as separate states.

Define performance numerically: percent of signaling data rate, theoretical bandwidth and measured application throughput are different metrics. “80% of maximum” needs an explicit denominator and test. No first board means no measured throughput, full-speed interface guarantee or claimed production yield.

## 10. Portable delivery and task scenarios

Share this skill directory with its scripts/references/agents metadata and the independent readability package when needed. Do not bundle private project raw files, machine-specific paths, credentials, cached interpreter files or an installed vendor tool. Preserve existing notices; do not grant new licenses to third-party content without permission. Companion invocation and inputs/outputs are specified in [the main skill](../SKILL.md).

Use these scenarios to check behavior when adapting the workflow:

- “Continue routing the active core” requires the [five mandatory steps](../SKILL.md#硬件研发顺序与-pcb-授权). Check user-confirmed inputs, explicit layout permission and a passing layout review for the current board. If missing or revoked, preserve the draft and report the hold. Otherwise honor permitted movement, route a functional batch, retain old pad groups and return a native-reviewed editable checkpoint.
- “Import this proven DDR module”: compare native package/rail/geometry/reference/process, protect the whole module and verify transplanted pads; a net-name or photo match is insufficient.
- “Three branches each connected their nets”: require common-parent deltas, debt repayment and combined native checks; do not merge whole private boards.
- “DRC zero, can I order?”: inspect actual rules, physical parity, mechanics, manufacturing/order/BOM and accepted sample risks; prepare concrete outputs, then honor the project's release/order authority.
- “Only beautify the schematic”: route to the separate companion, preserve connectivity/metadata/PCB identity and return its evidence; no electrical ECO hidden in cleanup.
