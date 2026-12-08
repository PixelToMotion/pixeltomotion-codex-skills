# Engineering Review Checklists

For kicad-happy-assisted audits, core/carrier joint review, or fabrication/first-board decisions, also read [kicad-happy-system-review.md](kicad-happy-system-review.md). It defines analyzer validation, cross-board timing/power/mode checks and a concrete prototype decision; these lists alone are not a report or a release verdict.

## Contents

1. Universal
2. FPGA/SoC
3. Memory and storage
4. Power/reset/clock
5. High-speed digital
6. ADC and clocks
7. DAC and safety
8. Camera/sensor
9. Connectors/mechanics
10. Fabrication and bring-up

## Universal

- Complete orderable part, temperature grade, lifecycle, stock, alternates, package and Pin 1.
- Absolute/recommended limits, power domains, startup/shutdown, NC/DNU/reserved/exposed pad.
- Test points, calibration, recovery, fault isolation, no-backpower, ESD/EMC path.
- Requirements linked to measurable acceptance criteria.

## FPGA/SoC

- Package database and implementation DRC control balls, banks, P/N, clock capability, configuration, JTAG and special pins.
- Bank VCCO and IOSTANDARD agree for every mode.
- Boot straps account for shared functional pins and sampling time.
- All power, ground, analog, PLL, battery, reference, calibration and reserved balls are audited.
- Resource, clock, memory bandwidth, toggle and thermal estimates reflect representative designs.

## Memory and storage

- Byte lanes, DQS/DM, address/command topology, reference/termination, reset and ZQ are device-specific.
- Memory pin swaps are explicit and fed back into controller configuration.
- PCB delay/timing, not physical length alone, controls matching.
- Storage suffix, capacity, protocol, voltage and BGA geometry are independently verified.
- Boot, recovery, update, partition, endurance and unsafe hot-switch behavior have tests.

## Power/reset/clock

- For development/debug carriers, check [operability](debug-carrier-operability.md): user-approved source and total budget, accessible power switch/reset, power-state interlocks, visible status and rail/GND probing. Distinguish supply recommendations and device ratings from measured consumption.
- Typical/max rail budget includes simultaneous modes, startup, peripherals and margins justified by requirements.
- Regulator VIN/VOUT/current/thermal/loop/inductor/MLCC effective capacitance/transient/ripple are checked.
- Sequence covers valid startup, brownout, controlled shutdown and abrupt input loss.
- PG threshold/timing and reset ownership are explicit; open-drain pull domains are safe.
- Clocks meet amplitude, common-mode, jitter/phase-noise, startup and loading limits.
- PDN, current density, connector drop, plane neck-down and thermal test are planned.

## High-speed digital

- Exact fabricator stackup controls impedance geometry.
- Timing budget includes silicon/package/PCB/connectors/cables/setup/hold/jitter.
- Continuous reference and return vias accompany layer/reference changes.
- P/N and source-synchronous groups remain intact; termination exists exactly once.
- ESD, common-mode chokes, connectors, vias and stubs are included in SI risk.
- Unpowered receivers and external pull-ups cannot back-power a rail.

## ADC and clocks

- Full-scale, common-mode, source impedance, anti-alias filter, driver stability, overload/recovery and protection are calculated.
- Aperture plus source/distribution jitter budget is tied to input frequency and SNR target.
- Analog/digital supplies, references, exposed-pad thermal path and continuous ground strategy are justified.
- LVDS/serial data uses actual worst-case data timing, returned clocks and training/error tests.

## DAC and safety

- Digital update rate is not confused with analog settling accuracy.
- Settling target defines load, cable, step, error band, temperature and observation window.
- Reference, output amplifier, compensation, bipolar rails, protection, calibration and thermal are calculated.
- Hardware safe state, force-zero, enable, watchdog, interlock and emergency behavior do not depend only on software.
- Fault injection includes stuck clock/data, software hang, power sequencing and cable/load extremes.

## Camera/sensor

- Exact module/FFC or bare-sensor pinout, contact side, lane polarity, rails, clocks and controls are audited.
- D-PHY/other PHY implementation is supported by the exact FPGA/device topology and I/O settings.
- Lane rate derives from exact mode/timing/register configuration.
- Exposure synchronization claims require a documented sensor mechanism and measured evidence.
- Bare die requires procurement, die attach, bond, optics, cleanliness, alignment and reliability process evidence.

## Connectors/mechanics

- Exact local/mating order codes, board side, DP/DS/header/socket type, contact numbering and stack height.
- Official land pattern/STEP, Pin 1, top/bottom view and 1:1 physical overlap.
- Multiple-connector alignment, coplanarity, board warp, insertion force, stiffeners and standoffs.
- Current per contact is derated and verified by voltage-drop/temperature tests.
- Card, heatsink, optics, cables, enclosures and service access pass simultaneous 3D envelope review.
- Drill/cutting clearance on every copper layer and the larger screw/head/washer/nut/standoff envelope on each contact face are checked separately against copper and component edges. Do not count solder mask or a hole-only footprint as a fastener keepout; see [copper-dfm-and-mounting-keepouts.md](copper-dfm-and-mounting-keepouts.md).

## Fabrication and bring-up

- Stackup, impedance coupon, copper/finish, via/plug/fill, fine-pitch assembly and DFM are order-specific.
- ERC/DRC warnings are dispositioned; exported netlists match controlled cross-board contracts.
- BOM/CPL/polarity/assembly drawings and test fixtures are ready.
- Factory-soldered THT parts have procurement and insertion-position/side/orientation records; do not drop them as manual assembly when the user ordered complete assembly. Bare-board and assembled quantities are explicit.
- Refilled copper and final Gerbers have explicit microgap/sliver/neck dispositions: same-net intended joins merged, distinct nets and functional slots/thermals preserved, PDN/reference connectivity retained. Native zero unconnected alone does not close this check.
- Received CAM changes are aligned and checked against original pad/barrel network partitions and drill/outline identities; factory etch/tool compensation is separated from circuit edits. Follow the [copper DFM and CAM reference](copper-dfm-and-mounting-keepouts.md), including numeric/parser false-positive checks.
- Bring-up uses current limit, staged population/cards, safe probes and known-good recovery paths.
- Every prototype result records setup and maps back to a requirement; passing smoke test is not product validation.

## Construction-specific evidence

Read [ai-complex-board-playbook.md](ai-complex-board-playbook.md) for operational detail when implementing or auditing a complex board.

- Exact parent plus approved PRO/DRU copied before board load; small-file comparison before batch native DRC.
- Preserved DDR/storage module geometry, supply/reference material, original pad groups and authorized object deltas; functional-group/merge verification, not per-segment full checks.
- Whole-net copper inventory versus real endpoint paths, via barrels and multi-board/package timing clearly separated.
- Native zero unconnected versus DRC dispositions, nominal cross-sections versus complete channel sign-off, and model results versus measurements reported separately.
- Pin 1/mating-side/Flip transforms checked against every physical contact; missing 3D models and multiple rigid-mating tolerances remain explicit limits.
- BOM/CPL/native reference, face, rotation, population and paste parity; imperial/metric package ambiguity, position-specific dielectric and exact programmed MPN resolved.
- Factory process/order and actual allocated material distinguished from generated files and observed stock; first-board pre-DDR reference/clock/reset conditions included in software and measurement plans.
