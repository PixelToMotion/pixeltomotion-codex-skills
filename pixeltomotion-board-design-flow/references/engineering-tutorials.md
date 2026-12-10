# Engineering explanations tied to real projects

Use when the user asks to learn the configuration, constraints or implementation, or requests documentation for test projects. Write the tutorial in the user's language and into the repository's established documentation structure. Explain the actual final project; do not paste a generic lesson that contradicts its pins, operating mode or current check results.

## Give each project a usable explanation

Scale detail to the project. Cover purpose and dependencies, exact target/source revision, source and output paths, build command, activation/tool versions, wiring/polarity/voltage, initialization and run order, expected output, error localization, destructive ranges and acceptance conditions. Link shared setup rather than duplicating it in every README. An index should make all requested projects and their build/implementation/board-validation state easy to find.

Keep planned, implemented, simulated, native-built, timing-closed and physically-tested states separate. Explain known criticals and warnings, provisional timing/capacitance/propagation assumptions, and source-versus-output freshness. A polished tutorial must not upgrade an unfinished prototype to a validated design.

Teach from one concrete signal or byte lane through its entire chain: source data → equation → unit conversion → configured property → generated initialization or RTL → check → board experiment. Include actual readback values and editable calculation tables when available. Round presentation sensibly and preserve useful precision for recomputation without implying measurement accuracy.

## DDR configuration lesson

First identify PS hard DDR versus PL memory-controller IP. Separate three sources of parameters:

1. Actual devices/connections: type/voltage, device width and density, total width/capacity, ranks and address geometry.
2. Device operations: CL/CWL, tRCD/tRP/tRAS/tRC/tFAW and refresh/temperature behavior from the exact datasheet/speed bin.
3. Board and package timing: path-to-endpoint arrival times and per-byte training inputs.

Show capacity and clock/MT/s/UI calculations, ns-versus-cycle fields and minimum-time ceiling rules. Verify generated register encodings/units where claims depend on them. A faster rated DRAM does not imply every lower-frequency CL combination is valid.

Explain how actual connected paths include the selected trace/arc segments, traversed via barrels and documented pad/overlap links. A branched CK net has a different path to each DRAM; whole-net copper length is not that path. Distinguish P/N and per-DQ extremes from averages used for a training seed. A uniform dielectric model is an approximation; actual stackup/layer/via propagation and manufacturing corners may remain open.

Where applicable to the verified controller worksheet, illustrate the relationship:

`DQS-to-clock = T_CK - T_DQS`

`equivalent board delay = (T_CK + T_DQ) / 2`

Confirm the target tool's definitions, representative DQ/DQS selection and package treatment first. If adding native package contributions to PCB-only values, count them once. Explain signed skew and distinguish it from a negative absolute flight time. Do not generalize one tool's seeds, a reference board's values or one board's Dk to every project.

Provide a complete worked lane, all current lane results and property/readback links. If an external worksheet directly fills final ns fields while the GUI's helper length fields remain zero, explain that method and how not to overwrite/double-count it. Trace changes through export, platform update, initialization, FSBL/BOOT image and tests; changing the GUI while reusing an old FSBL changes nothing on the target.

Describe what write leveling, read gate and read-eye training adjust and what they cannot prove. Settling prerequisites belong before initialization in each startup path; real cold-start/memory/performance evidence remains distinct from nominal calculations.

## ADC/serial receiver lesson

Use [fpga-test-projects.md](fpga-test-projects.md) as the implementation companion, then explain:

- Exact wire transaction formation, latch edge, reset and complete initialization words; format and test-pattern switching; whether there is actual register readback.
- Physical lane-to-device-bit order, P/N, bank domain and termination; resolution versus serialization factor, SDR/DDR rate and number/order of restored samples.
- Buffer, delay, serializer, clock and CDC/reset blocks with real primitive ports and supported modes. Show how variable input delay affects sampling phase while BITSLIP affects grouping.
- Training state transitions, known patterns, settle/check intervals, full-window bitmap, center selection, failure/loss-of-lock/overflow handling and output-valid gating. Explain periodic-pattern ambiguities and inter-channel sample alignment.
- Clock/input-delay equations for both DDR edges, guarantee-versus-typical limits, included/excluded external/package delays, clock uncertainty assumptions and the relationship between STA and runtime calibration.
- Debug probes and the actual meaning of counters. An ILA trace, stable frame or digital custom pattern is not calibrated analog performance or an ADC-to-DMA test.

Preserve contradictions in source documents and explain the evidence used to choose or defer an affected setting. If no static legal tap closes setup/hold, document that outcome and needed timing/clock-architecture investigation; do not teach a false-path shortcut as a solution.

## Validate the teaching artifact

Check links, command names/arguments against the actual scripts, units, register bit/word calculations and diagrams against the implementation. Use native reports/ELF/image inspection and meaningful functional tests for the relevant assertions; documentation-only edits need no full FPGA/EDA rebuild. Source vendor facts from current official documentation or supplied authoritative files, and label derived calculations and design assumptions.

Publish or upload only when within the user's requested sharing scope. Keep private project paths/data and actual board failures in the project handoff; the shared skill retains the reusable method, not a purported working board preset.
