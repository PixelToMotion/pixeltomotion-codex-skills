# PCB layout and routing convergence

Apply the [five mandatory steps](../SKILL.md#硬件研发顺序与-pcb-授权) before any implementation, including repair, continuation, scripted trials or copies. Confirm the user's complete PCB inputs and explicit layout permission for this board. Stop at placement until layout review passes. Only then may routing, copper fills and manufacturing verification begin. While blocked, preserve existing drafts and limit PCB activity to read-only inspection.

Read with [ai-complex-board-playbook.md](ai-complex-board-playbook.md). This reference covers native KiCad and optional Freerouting. It replaces project-specific machine paths and destructive whole-board rerouting recipes. The installed API/CLI and approved project rules govern actual commands.

## Establish a reproducible environment

Record KiCad CLI/native Python, file-format and router/Java versions and executable locations from the current environment. Use project-configured absolute paths when required; do not assume another user's Windows installation. Check local `--help`/API signatures before execution. The bundled skill has no EDA binary or routing daemon and no hidden project helper dependency.

Before the first load/save of a new copy, place approved `.kicad_pro` and `.kicad_dru` beside the PCB with the matching basename; include required libraries and project settings. Otherwise saving/refilling can silently apply defaults. Immediately before a batch DRC, compare these two small files byte-for-byte with the approved baseline, or record the authorized rules delta. Do not fix a rule mismatch by weakening the baseline.

## Preflight actual geometry

- Respect locked components, modules, outline, permitted movement and the recorded scope of the layout review.
- Find real copper pad overhang, cross-footprint collisions, drill/annulus problems and unreachable escapes. Pad bounding boxes are candidate filters; rotation and nonrectangular shapes need actual native geometry. Intentional edge-launch pads/overhang must match the exact vendor construction and factory process, not be presumed wrong or to require edge plating.
- Same-net multiple zones may be intentional. Review net/layer, priority, boundaries, keepouts, thermal settings and actual filled polygons before modifying any zone. Never enforce “one zone per net/layer” by deleting extras.
- Check refilled copper for same-net microgaps, slivers and narrow necks, and reserve complete screw/washer/standoff envelopes around mounting holes before routing. Drill-only clearance and a hole-only footprint are insufficient; use [copper-dfm-and-mounting-keepouts.md](copper-dfm-and-mounting-keepouts.md) for classification, keepout construction and project-specific examples.
- Ground/power unconnected groups are real electrical work. Refill may reveal islands or displaced Pad connections; neither plane net names nor a large polygon prove closure.
- Enumerate protected high-speed nets from controlled interface endpoints and actual Pad maps, then assert coverage for every interface. A name-prefix regex alone can silently omit a differently named Ethernet, camera or SD group. When matching is frozen, verify exact track/arc/via and endpoint geometry before accepting low-speed ECOs.
- A low-speed trace can pass DRC while cutting the reference plane of an unchanged matched signal. Compare old/new actual refilled ground under both the protected centerline and finite-width copper, and review nearby return vias. Fix the interfering low-speed route; do not alter frozen matching to make room. A 3W proximity screen is not a substitute for actual reference copper or SI qualification.
- Plan dense-BGA fanout, memory, differential/clock routes, power/return topology and via access before general routing. Move only authorized objects; do not use force-directed placement over a preserved reference module.

## Select a routing strategy

Prefer constrained native edits and functional batches on an existing dense board. Define endpoints, permitted layers/widths/vias, keepouts, timing and reference needs before routing. Preserve proven copper outside the batch. Blind/buried/filled/capped via availability comes from the actual fabrication order, never from layer count alone.

For parallel branches, freeze the source and its exact ADD/RET/MOD manifest together before declaring a patch ready. Check that every manifest UUID exists in the sealed source, publish the manifest atomically, and validate the combined board. A previously generated manifest can become stale after a final endpoint repair even if the source was subsequently frozen.

Use an external autorouter only where it can preserve the required material and constraints. Start with a bounded pilot on a disposable copy and explicit stop conditions (no useful progress, repeated failure or resource ceiling). Inspect resulting geometry and connectivity rather than spending more passes indefinitely. Route with the authorized method when the remaining problem is geometric; do not ask the user to choose every implementation detail.

## Optional KiCad DSN/SES pilot

These are API shapes used in some KiCad builds; confirm availability/signatures locally:

```python
import pcbnew
board = pcbnew.LoadBoard(str(input_pcb))
pcbnew.ExportSpecctraDSN(board, str(dsn_path))
# Run the installed external router with explicit absolute input/output paths.
# Inspect logs and a nonempty, parseable SES; exit code alone is insufficient.
result = pcbnew.ImportSpecctraSES(board, str(ses_path))
if not result:
    raise RuntimeError("SES import failed")
board.BuildConnectivity()
# Refill using the installed native API or CLI, then save to a new candidate.
pcbnew.SaveBoard(str(candidate_pcb), board)
```

The example is not a ready-to-run global script: paths, approved rules, model state and current APIs must be supplied. Keep the original, export/import mapping and exact deltas. An import can duplicate, retire or move copper; inspect all three, plus pads, footprints, zones and rules.

Historical pilots with KiCad 10 / Freerouting 2.2.4 / Java 25 observed parser trouble with multi-pad identifiers containing `@`, incremental-wire import exceptions, and API object lifetime problems after deleting tracks. These are version/input-specific diagnostics, not proof that all incremental routing or automatic vias are impossible. If encountered:

1. Preserve failing inputs and exact logs; reproduce on a minimal disposable case.
2. Confirm current API/format support and latest relevant tool documentation.
3. If remapping identifiers, ensure a reversible one-to-one mapping across every reference and audit import back to physical pads; do not apply a global regex blindly.
4. Reload in a fresh process if native binding objects become invalid.
5. Never strip all tracks from the active board as a workaround. A whole-reroute pilot is permitted only on a separate unprotected region/copy within scope, with preserved modules restored and audited.

A limited pass count is not a guarantee of SES creation. Set resource/time limits from observed runtime and available memory; avoid parallel router processes when they compete for resources. Missing/empty outputs or successful import with no useful delta are failed pilots.

## Batch verification and interpretation

At interface completion/merge, under verified project rules:

1. Refill zones, rebuild connectivity, save and native-read back the candidate.
2. Run native DRC with complete intended rules; classify by actual object IDs, pads/nets/layers and rule, comparing to the baseline.
3. Check old and new pad-component groups, widths over the real path, protected material and power islands. Count raw unconnected findings and independent remaining joins separately.
4. Trace endpoint paths for timing/return/impedance review. Whole-net inventory length is not endpoint length or skew.
5. Compare schematic-to-PCB physical identity, accepted changes, DNP and required exports.
6. Check exported copper microgaps/neck dispositions and all mounting hardware keepouts against actual geometry; confirm copper retreat has not split a PDN or reference plane. Keep these separate from zero unconnected and ordinary copper clearance.

A suspicious zone-origin coordinate or adjacent dense pads is a diagnostic clue, not a false-positive verdict. Refill and reproduce natively with the correct rules; compare vendor geometry and factory capability. Do not exempt or lower clearance to hide an unexplained result. Genuine inherited findings need disposition even when the candidate introduces none.

Report signal, power/ground and other remaining pad groups with exact endpoints, owning batch and next repair. `0 unconnected` establishes neither `0 DRC` nor valid timing/performance. An autorouted candidate has the same evidence obligations as a manually routed candidate; neither method automatically earns or permanently forbids a release.
