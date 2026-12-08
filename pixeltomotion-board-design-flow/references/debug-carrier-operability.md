# Development/debug carrier operability

Use before placement/routing, when the power architecture or daughtercards change, and at final review. A routed board can still lack a usable switch, reset, visible indicators, probe ground or complete assembly files. These checks do not require identical parts or features on every board.

## Close the operating workflow before routing

Read the user's scope and relevant mature reference board. Record each required operation, its circuit and physical implementation, assembled access, evidence and unresolved decision. Reuse existing authorization rather than asking again.

| Operation | Decision to settle before placement |
| --- | --- |
| Power input | Single or separate sources; USB data-only versus whole-board power; adapter, plug/polarity/current, cable and simultaneous loads. |
| On/off | How the assembled board is switched; power-contact current versus low-current enable control; which rails remain live when off. An eFuse alone is not a hand-operated switch. |
| Reset/recovery | Accessible reset target/domain, boot selection and recovery. Distinguish POR, warm reset and PL reconfiguration; verify which reset samples straps. |
| Observation | Input-present, system-rail and daughtercard indicators where needed; voltage LEDs are not qualified PGOOD. Verify actual native components, not historical names or a diode reference. |
| Probing | Rail points and nearby GND points accessible with the core, cards and supports installed. A bottom copper pad is not automatically accessible; a DNP hook is not fitted. |
| Basic test | JTAG/UART, first-time debugger EEPROM provisioning, boot media and requested user-test function. Add a second debugger only for a demonstrated recovery need. |
| Assembly | PCB count versus assembled count; SMD/THT ownership, headers/jump caps, supply/cables/supports, factory procurement and soldering scope. |

Compare functions rather than peripheral counts. Ethernet, SD, serial and JTAG may already cover Linux development. HDMI, USB host, RTC battery, extra buttons and displays stay optional unless required. Record intentional omissions rather than expanding every carrier into a feature-rich development board.

## Use power numbers according to their meaning

Label each value as measured draw, datasheet maximum, typical estimate, connector rating, regulator capacity, supply recommendation or provisional budget. A daughtercard marking `INPUT 5V–12V 3A` does not prove 36W continuous dissipation. Adding every regulator's output rating describes a capacity stress scenario, not normal power consumption.

Treat a user-selected adapter as the shared upstream budget. Allocate simultaneous loads and conversion losses with explicit startup reserve; do not promise all independently rated branches can reach their maxima together. Unknown draw needs a stated uncertainty and first-board current check. Do not repeatedly enlarge a user-fixed adapter without a concrete calculated conflict.

Audit the real instantiated reference circuit, inductor saturation/thermal current, effective MLCC capacitance, footprint provenance and PCB layers. A symbol present only in lib_symbols is not an installed converter. An old source table is not a validated layout. Reused thermal holes, drills, footprint attributes and power-pad networks must still meet current manufacturing rules.

Check current from connector to load: contacts, fuse/eFuse, pad exits, narrow copper sections, layer transitions, parallel vias and return paths. Record continuous/startup current assumptions, minimum copper section and length, copper thickness, via/plating assumptions, voltage drop and thermal basis. Whole-net copper area or nominal route width does not bound a bottleneck. Static IR is not measured temperature; a short pad escape and a long thin feeder require different treatment.

## Treat on/off as a power-state problem

Cover startup, controlled switch-off, brownout/abrupt loss and an independently powered daughtercard. A startup PGOOD interlock is not complete shutdown protection. Removing the source does not instantly discharge downstream capacitors or ensure an attached device stops driving an unpowered FPGA bank.

Use the minimum justified branch protection, enable sequencing, discharge, rail monitoring and Ioff/level isolation. Distinguish controlled-shutdown guarantees from abrupt-loss limits. An isolated DC/DC does not galvanically isolate a shared-ground FMC and direct signals; preserve continuous signal returns. A small switch may command the electronic power stage instead of carrying full system current, but verify its contact rating and minimum load.

Reuse available supervisors/open-drain reset paths. Check button minimum contact current against the actual pull-up current: a weak supervisor internal pull-up may be insufficient for the selected switch. Do not assume every tactile switch or reset label is suitable. Linux orderly shutdown, hardware reset and a power switch are distinct; a fixed delay does not flush a filesystem.

## Add test loading without breaking the interface

For an expansion-pin LED, verify the complete physical chain: silicon ball, core contact, actual mating contact, carrier native pad and daughtercard pin. Confirm the exact module leaves it unused. Names such as SPARE or PL_LED and historical allocations are insufficient.

Preserve active camera/ADC clocks and data. Prefer an existing suitable high-impedance buffer or low-capacitance branch, removable isolation resistor, defined default state and separate LED current. Check power-off behavior. Update the interface contract and firmware/XDC notes: the pin is no longer an entirely unloaded spare even when the present daughtercard marks it NC. Never reuse an already reassigned data pin for the test LED.

Place controls, labels, indicators and probes against assembled core/card/support envelopes, including gripping space and nearby probe ground. Avoid long high-speed test stubs. Missing 3D models are an evidence limit, not justification for deferring all operability review until after routing.

Respect the user's implementation priorities. When new test points are optional or lowest priority, retain only those that fit and connect easily; omit them if they displace a necessary switch, obstruct power copper or require routing detours. Do not delay required functions to complete an optional probing checklist.

For board-edge switches, verify the actuator's physical protrusion direction separately from its sliding direction and ON/OFF contact mapping. Use the exact native footprint and manufacturer drawing; then check the actual 3D model when available. A missing model does not verify a three-dimensional fit.

## Close the changed scope and assembly delivery

A late power/interface requirement changes the acceptance baseline: preserve old validated files and mark their package unsuitable for the new scope. Implement in a reviewable copy, then perform affected native checks and a meaningful merged regression. Do not relabel an old ZIP as the new design.

If the factory buys and solders THT parts, include every FIT THT reference, exact procurement identity, quantity, native X/Y, side, rotation, pin-1/polarity and insertion drawing. Supply the supported SMD upload plus a separate THT table/drawing when the factory requires it. Do not silently omit connectors as manual work or assume an SMD CPL covers insertion. DNP, bare copper and mounting holes are not assembly items. State PCB and assembled quantities and use one validated revision throughout.

Final review separates implemented requirements, intentional omissions, accepted prototype risks and remaining factory/first-board checks. Unknown consumption, estimated timing, risk acceptance and generated manufacturing files never become measured performance.
