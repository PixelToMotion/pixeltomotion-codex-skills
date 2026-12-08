# Copper DFM and mounting keepouts

Use during PCB preflight, batch convergence, fabrication release and review of factory CAM edits. Two separate checks are required: **manufacturable copper geometry** and **clearance for the complete fastening hardware**. Zero unconnected, ordinary copper DRC, or a 3D view without the fasteners closes neither check.

## Copper microgaps, slivers and narrow necks

Inspect actual refilled copper polygons on every copper layer and the exported Gerbers. Include track/pad/via joins, zone boundaries, narrow copper necks, tiny clear slots, thermal spokes, isolated islands and CAM-added copper. Object centerlines and zone outlines alone miss these features.

Classify each candidate by actual net identity and intended topology before editing:

| Candidate | Required decision |
|---|---|
| Same-net copper intended to connect directly | Make a definite overlap/connection with adequate copper width. Do not leave point contact or rely on the factory bridging a microscopic gap. |
| Different nets or intentional isolation | Preserve isolation; widen the gap by permitted local routing/retreat. Never fill merely because the shapes look similar or nominally share a voltage. |
| Unneeded island, sharp sliver or dangling fragment | Remove only after proving it is not a functional connection, return path, shielding or current path. |
| Thermal, Kelvin/star connection, net tie, isolation slot or impedance/reference keepout | Preserve the intended function; review that specific topology before filling or deleting anything. |

Derive minimum gap, neck and connection widths from the approved project rules, actual fabricator process, current capacity and signal requirements. A broad `clearance` rule may ignore same-net gaps; `connection_width` and zone minimum-width checks also do not prove every polygon or exported feature is manufacturable. Confirm the installed KiCad version's actual coverage and selection scope.

Do not apply unconditional physical-clearance rules across legitimate overlapping same-net joins, globally expand every zone, merge all ground names, or delete all small ground islands. These shortcuts can break connectivity, thermal assembly behavior, intentional ground separation or high-speed references. Dense preserved modules may require documented local exceptions rather than an unauthorized rule or footprint change.

Check every newly added via against the actual SMD copper, drill and paste shapes on both faces, including same-net ground pads and large capacitor pads. A fixed offset from a pad center does not establish that the hole is outside the pad; native same-net DRC may remain clean. If the selected process does not support the resulting via-in-pad construction, move the board-level via and its branch outside the pad, then recheck connectivity and clearance. Keeping a source footprint unchanged does not validate vias added beside it.

Record each candidate's layer, coordinates, nets, measured gap/neck, intended function and disposition. Use a meaningful batch to refill and run native checks, compare original pad groups and PDN continuity, and inspect the resulting Gerbers. If high-speed geometry/reference material changed, recheck the affected real endpoint paths, barrel transitions and timing/impedance budget.

## Mounting holes: drill envelope and hardware envelope

Establish these independently before routing near a mounting location:

1. **Drilling/cutting:** finished hole, production tool/compensation, slot/counterbore/countersink and positional tolerance. Check every copper layer against the required clearance from the **hole edge**.
2. **Contact/loading:** screw head, washer, nut, standoff/shoulder, tolerance and assembly offset on each possible contact face. Check copper, pad/via outer edges and component bodies against this larger footprint.
3. **Access/height:** insertion, driver/socket access, protruding thread, underside components and final standoff height. Missing hardware dimensions remain an explicit mechanical gap.

An NPTH used for a screw is not necessarily a threaded hole. A trace can satisfy drill clearance while still passing under a washer. Solder mask is not a qualified wear-resistant insulating spacer, and choosing nylon hardware does not remove mechanical pressure or service/replacement risk.

For a circular contact envelope use `R_keepout >= D_max_contact/2 + justified_margin`, subject to any larger approved project minimum. For a hexagonal or asymmetric part, use its actual maximum envelope, not only the across-flats diameter. Cover every side where hardware can contact the board; do not assume the screw head is always on F.Cu.

Use board-level rule areas/keepouts or appropriately scoped custom rules within the project's authorization. Include tracks, full via rings, pads and outer-layer pours; check component-body intrusion separately. If approximating a circular exclusion with a polygon, circumscribe the circle rather than inscribing it. Do not redraw the mounting-hole footprint, relocate frozen holes or change the outline to make a violation disappear.

Inner copper outside the drill/cutting clearance can remain beneath a screw-head projection when the mechanical construction permits it. Do not blindly punch the whole fastener-head diameter through every reference plane. Counterbores, entering shoulders or other cutting/penetration require the appropriate enlarged all-layer envelope. Intentional grounded metal mounting rings require their own approved contact design, not a blanket exception.

## Project-specific numeric example — not universal defaults

The OptiDAQ-RT project approved these values after a factory microgap EQ and an M2 mounting conflict:

- General **nonfunctional** microgap/sliver cleanup target: 0.15mm; copper connection floor: 0.13mm; power paths may need more. Do not silently replace the approved 0.099mm dense-routing clearance or thermal/impedance structures with 0.15mm everywhere.
- Existing 2.2mm NPTH/M2: hole-edge copper clearance on all layers at least `max(0.30mm, stricter existing/process requirement)`; outer contact keepout `R=max(3.0mm, maximum hardware contact OD/2+0.5mm)`, enlarged for actual hardware.
- A native 2.2mm hole had an outer trace 0.322mm from its wall, yet only 1.422mm from the center. The hole-only check passed while a larger screw head/washer could still press on the trace. Treat these as two separate criteria.

Apply another project's approved rules or derive its actual dimensions instead of importing these numbers. In the source project, `hardware/rules/PCB_DFM_MECHANICAL_RULES.md` owns the detailed numeric policy; the skill remains usable without that repository.

## Factory CAM verification

Keep both sent originals and received production files. Align units, layer ordering, coordinate offset, rotation/mirror, step-repeat/panel placement and finished-board boundaries before comparing. Classify added tooling rails/holes separately from changes inside the finished board.

- Compare **pad connection partitions**, not just total net count. No original net may split, and distinct nets or independent unassigned pads must not merge. Include plated barrel connections, no-net/NC copper and functional plane necks; use the original independent IPC/netlist or native pad identities to assign nets.
- A step named `NET` is not evidence that ODB++ contains a CAD netlist or feature-to-net associations. Check actual contents. Factory screenshots establish location and intent, not whole-board electrical equivalence.
- Distinguish phototool etch compensation, unused inner via-pad removal, copper cleanup and actual signal rerouting. Compare final hole sizes with documented drill-tool compensation; do not confuse an increased tool diameter with a changed finished hole.
- Handle Gerber dark/clear polarity, aperture macros, arcs and drill/barrel geometry correctly. Validate a custom geometry conversion against the original and inspect suspicious differences. Arc-cap/tessellation or fixed-field netname parsing artifacts must not become fabricated open/short claims. Quantify numerical error and demonstrate stability well below the minimum relevant feature; never grow copper enough to conceal a real manufacturing gap.
- Electrical equivalence does not establish full-channel impedance/timing, actual fill/cap construction, assembly placement or measured hardware function. Preserve the design baseline and archive verified production changes separately; do not label unchanged CAD as back-annotated or as-built.

## Exit evidence

Record: copper candidate dispositions and affected areas; hole/hardware dimensions, faces and margins; actual native DRC plus all-pad/PDN comparisons; final Gerber inspection; and any factory-change equivalence result. Keep unknown hardware envelopes or unresolved functional geometry explicit. These checks do not authorize a PCB ECO, order, external message or publication outside the user's existing scope.
