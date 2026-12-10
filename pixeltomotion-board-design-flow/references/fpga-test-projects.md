# FPGA/SoC test projects and first-board software

Use when asked to create/continue actual firmware test projects. Deliver sources, constraints, native project/build outputs when tools are available, executable applications and explanations. Do not replace implementation with a test plan, or call a bitstream a working receiver when timing remains open. Preserve the user's requested stage; an LED or memory test does not authorize adding a complete acquisition/product stack.

## Start from a minimal hardware-bound baseline

Identify the current exact part/package, clocks, DDR, bank voltages, interface maps and population. Trace an external signal through silicon ball → core contact → real mating contact → carrier pad → load/module. Check spare-pin ownership, P/N and clock capability, termination, active polarity and default/power-off state. Never guess a retired pin from a legacy template.

Separate shared board parameters from test logic and record their sources and provisional assumptions. Reproducible Tcl/configuration should read back required properties, validate the block design and check final values after propagation. Export the actual hardware handoff used by the software platform. Update an existing Vitis platform's hardware rather than silently reusing a stale XSA.

## Implement the requested dependency stages

These are useful branches, not a requirement to build every project on every board:

| Stage | Useful engineering result and acceptance boundary |
|---|---|
| No-DDR minimum | PS clock/reset plus PL constant/blink/PWM and/or OCM UART; explain when FCLK and post-configuration are needed |
| PS/DDR baseline | Device-specific geometry/timing, actual trace-derived inputs, initialization prerequisites, XSA and FSBL/debug init |
| Memory correctness | Official basic tests where suitable, complementary full-range/multi-pattern tests, errors/first-failure output and safe program/test separation |
| Memory performance/stress | Known ranges, cache/flush/invalidate semantics, timebase and test duration; distinguish CPU throughput, DMA throughput and theoretical bandwidth |
| Storage | Begin with requested read-only probe; later filesystem/boot tests or bounded temporary-file tests, without gratuitous erase/write commands |
| Internal PL DMA | Known-pattern MM2S→stream/FIFO→S2MM loopback, address map, cache maintenance, bounded timeout/error/reset and compare before attaching a live source |
| External source such as ADC | Real register configuration, legal native receiver primitives, frame/bit alignment, phase training, constraints, captured known patterns and failure/overflow behavior |

Destructive memory tests run before an OS and unrelated DMA, with other CPUs controlled. Verify actual ELF LOAD sections, data, heap and every stack against the tested ranges; an OCM linker script filename alone is insufficient. An official memory template may test the other OCM region as well as DDR. A “full DDR” test that excludes a low reserved region must name that exclusion.

Count compared words/bits, mismatches and first address/expected/actual when useful. Data-bit differences are not automatically physical-link BER. A one-hour executable that merely compiled has not run one hour. A polling loop needs bounded completion/error handling and a verified timebase. After a failed incremental build, do not mistake an old ELF for a new success; inspect native status semantics and fresh artifacts rather than treating every API return as a Boolean.

For noncoherent DMA, isolate aligned buffers, clean transmit/dirty receive cache as appropriate, arm receive before transmit, invalidate completed receive data and compare it. Report packet sizes/counts, payload-versus-bus traffic and timing boundaries. Keep original vendor IP collision/advisory findings visible and assessed; do not edit mature FIFO semantics just to reduce counts.

## ADC/LVDS work needs its own protocol proof

Read the exact ADC datasheet and actual card schematic, including register framing/address width, latch edge, reset ownership, output format, bit order, serialization factor and mode-dependent clock ratios. Resolve conflicting detail tables against independent primary evidence and preserve remaining uncertainty. Typical setup/hold values are not guaranteed minima. A completed write-only SPI sequence is not register readback.

Derive lane rate, bit clock, frame/parallel rate and samples per parallel word from the chosen mode. Select a supported ISERDES width and legal master/slave or other architecture; ADC resolution does not imply an identical supported primitive width. Verify primitive parameters, ports, DDLY/D selection, clock resources and bit chronology with the installed vendor library. Old primitive stubs and a symmetrical test word can hide wiring/order errors.

Distinguish:

- **Phase training:** calibrate input delay against a known pattern, record pass/fail per tap, select a justified contiguous-window center and retain edge/clipping/narrow-window failures.
- **BITSLIP/frame training:** establish parallel word boundaries using a mode-correct frame pattern. Follow the primitive's pulse spacing and latency; DDR slip behavior need not be a simple one-bit rotation.
- **Channel/sample alignment:** reconstruct actual physical lane order and consecutive samples without silently swapping high/low bits or losing half the data. Independent fixed patterns can conceal inter-lane sample offsets.

Use a known source, appropriate settle counts and combined final verification. Gate valid output on real readiness/alignment and latch/record loss of lock. Do not automatically recover into a claimed valid state without the needed verification. A source-domain registered status plus synchronization may avoid moving a multi-bit mode bus; sample data needs an appropriate FIFO/handshake, not bitwise two-flop synchronization.

## Constraints and native checks

Bind controlled pins and voltage/termination, define actual primary/generated clocks, then model both edges' data input min/max using exact datasheet guarantees and external path differences. Separate ADC card, connectors, carrier, core and FPGA package contributions; avoid double counting package flight delays already modeled by the FPGA tool. Explain missing path/corner information as provisional, not measured accuracy.

Keep coherent derived clocks related. Use asynchronous clock groups only for genuinely independent domains with implemented CDC; do not false-path receiver data or insert unjustified multicycles to get green reports. Delay parameters in a static timing model and runtime-trained taps are distinct. Sweep or investigate legal settings when useful, but no passing setting is a real unresolved result; training simulation does not erase a hold violation.

Read implementation timing, DRC, clock interaction, CDC and relevant bus-skew reports. Criticals internal to vendor debug IP, reset/handshake structures and user logic require separate dispositions; an aggregate zero/positive setup slack does not settle hold or CDC. Regional clock buffers may not reach a deep ILA's distributed RAMBs; choose a legal clock/resource arrangement and recheck actual relationships rather than overriding placement rules.

Use functional simulation for protocol/state/error behavior and native vendor simulation for real primitive legality/order. Label behavioral eye models, OOC synthesis, routed timing, JTAG runs and real capture separately. Finish with per-project instructions from [engineering-tutorials.md](engineering-tutorials.md), actual artifact links and the precise remaining engineering work.
