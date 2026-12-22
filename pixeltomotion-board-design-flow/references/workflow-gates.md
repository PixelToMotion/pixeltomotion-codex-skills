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

Track each board separately under the [five mandatory steps](../SKILL.md#硬件研发顺序与-pcb-授权). Phases 0–1 establish the system and confirm interface ownership. Phases 2–5 cover part selection, detailed interfaces and schematic review. Phase 6 separates user confirmation of PCB inputs, explicit layout permission, and passing layout review before routing and manufacturing verification.

| Phase | Minimum output | Exit evidence |
|---|---|---|
| 0 Requirements | Requirement/compliance matrix | User-approved acceptance boundaries |
| 1 Architecture | Board partition, bandwidth, power/clock/reset ownership | Feasibility review |
| 2 Evidence/reuse | Reference index and reuse matrix | Source conflicts resolved or held open |
| 3 Parts/interfaces | BOM candidates, pin resources, connector contracts, mechanics | Complete order codes and checked maps |
| 4 Construction package | Sheet manifest, pin tables, power calculations, checklists | `FROZEN_FOR_DRAWING` evidence |
| 5 Schematic release | PDFs, netlists, BOM, ERC, pin/footprint audit | All sheet Gates closed |
| 6 PCB | Confirmed inputs, explicit layout permission, placement review, then routing and verification | Board-specific approval evidence, passing layout review, DRC/DFM and interface reports |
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

For development/debug carriers, complete [the assembled operating workflow](debug-carrier-operability.md) before placement. Power on/off, reset/recovery, rail and ground probing, accessible indicators and assembly ownership need an implementation or explicit scope disposition; do not discover these basic decisions only after routing converges.

Exit only when unresolved requirements are tagged with impact and an owner.

## Phase 1 - architecture

Produce:

- board/function partition and interface diagram;
- raw and sustained bandwidth calculations;
- FPGA/SoC bank, transceiver, clock, memory, and DMA feasibility;
- power-tree ownership and worst-case source allocation;
- reset, boot, update, recovery, and controlled shutdown ownership;
- safety architecture independent of software where required;
- documented mechanical requirements and candidate dimensions for discussion only.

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

### Part cost review

1. Price the reference design at the intended **assembled** quantity before locking the footprint or MPN. Group fitted positions by purchasable part and exclude DNPs. Rank the lines by batch spend. Investigate expensive individual parts, repeated parts that add up, and large premiums over comparable parts. Spend the search effort where a selection could change the order total.
2. For each significant cost driver, look for a lower-cost, orderable alternative at the intended assembler. Compare complete MPN and assembly part number, dated unit price at the actual quantity, stock and lead time. At JLC use the matching quotation for the intended region and service. Catalogue or foreign-currency prices are estimates until the order confirms them. If keeping the original, state which performance constraint, unavailable stock or small net saving supports that decision.
3. Calculate each option at its own billable quantity, including placement loss, MOQ and order multiples. Add only fees that actually change, such as a new feeder setup, special sourcing or freight. A fee shared by several lines counts once. Show material subtotal, incremental fees, and **original batch cost minus alternative batch cost**. Mark missing fees or stock as pending.
4. Qualify a drop-in against the actual PCB lands and assembly envelope using manufacturer drawings. For a buck inductor, check pad spacing and height, inductance under DC bias, tolerance and regulator limits, peak current against saturation at the stated inductance drop, RMS current and temperature rise, and DCR/loss. Evaluate each rail when a part is reused. A lower-priced candidate with missing evidence stays a candidate. Keep the approved population until the change is authorized.
5. In the existing review or quote, give one row per significant choice with references, fitted pieces per board and per batch, original and candidate MPN/assembler codes, quote source/date/currency, cost difference and disposition. Recheck when the assembler substitutes a part, the quote changes materially or the build quantity changes.

**Worked example.** A two-board prototype used the same power inductor at L1–L4. The original JLC screen showed C6616463 (XGL4030-222MEC) at CNY 94.68 each. Four per board gives CNY 378.72 per board and eight gives CNY 757.44 in batch material alone. That line warrants a drop-in search before ordering. Use a fresh quote for the candidate to calculate savings.

## Phase 4 - electrical construction package

For each board create:

- sheet manifest;
- controlled BOM;
- device-ball and connector-contact construction tables;
- rail budget, regulator calculation, sequence and fault truth tables;
- clock/reset/default-state tables;
- decoupling and termination strategy;
- schematic checklist and explicit `HOLD-*` items;
- list of PCB inputs for user confirmation, with unknowns left open and no physical layout.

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

Record the schematic review and unresolved items. Sheet approval alone cannot authorize layout or routing. Keep existing PCB drafts unchanged and document schematic differences until the applicable approvals are in place.

## Phase 6 - PCB prelayout and routing

1. **Confirm inputs with the user.** Present all four groups in [step 3](../SKILL.md#硬件研发顺序与-pcb-授权) for the specific board and revision. Record confirmed values and sources. Obtain applicable dielectric data, Dk/Df, impedance structures, via options, surface finish and assembly limits. Keep proposals in documentation only.
2. **Check explicit user permission to begin or resume layout.** If any input or permission is missing, preserve drafts and continue upstream work. Do not start a trial layout, including on a copy.
3. **Place within the approved scope.** Lock outline, connector and hole coordinates, mating views and keepouts. Reserve complete fastener contact and access envelopes. Place memory, clocks, references, switch-mode loops, analog front ends, high-speed connectors and protection.
4. **Stop for layout review.** Check the placed revision against mechanical limits, mating, access, critical loops, isolation and feasible return paths. Record the review result and address findings. A missing, pending or failed review blocks routing and manufacturing verification, including fanout, trial routes, fills and CAM exports.
5. **After layout review passes**, derive timing and length constraints from budgets and route return paths and reference transitions with signals.
6. Review PDN, current density, copper neck-downs, thermal paths, crosstalk, ESD discharge paths, and test access.
7. Run DRC, DFM, 3D/envelope, and exported-netlist comparison. Inspect actual filled copper and exported Gerbers for microgaps/slivers/necks; use [copper-dfm-and-mounting-keepouts.md](copper-dfm-and-mounting-keepouts.md) rather than treating zero unconnected or hole-only clearance as sufficient.

Keep provisional widths in estimates only. If the stackup changes, pause affected work, recalculate and verify the user's updated inputs and permission before resuming. Review the affected placement again before routing. Preserve applicable mature reference modules and use actual project rules and native pad groups.

## Phase 7 - fabrication release

Separate manufacturing-data readiness, factory preflight, authorized engineering-sample risk acceptance, order placement, and formal production release. No first-board measurements is expected before a prototype order; it is not a reason to prohibit all prototypes or to claim their performance in advance. Apply the project’s defined release authority and risk-proportionate evidence rather than requiring every possible analysis.

For a requested review, use [kicad-happy-system-review.md](kicad-happy-system-review.md): validate automated candidates, review paired core/carrier paths and power/boot modes, and state an explicit prototype recommendation. Close repaired blockers against the actual final revision; do not carry stale issues forward or infer hardware success from nominal matching/zero DRC.

Archive:

- selected order stack and impedance calculator output;
- schematic/PCB revisions and clean or dispositioned ERC/DRC;
- generated netlist/interface-check results;
- Gerber/ODB++, drills, fabrication/assembly drawings, stack notes, impedance table, coupon request;
- BOM with approved substitutes, lifecycle, availability and the [part-cost review](#part-cost-review) reconciled to the assembler's final quote;
- centroid/CPL and polarity/Pin 1 assembly review;
- 1:1 connector overlay, 3D envelope, mating-sample plan;
- all-layer filled-copper microgap/neck dispositions and mounting fastener envelope evidence;
- when factory CAM changes are received, sent-versus-production alignment and independent original-netlist pad/barrel connectivity comparison, with compensation distinguished from circuit changes;
- SI/PI/thermal analyses required by project risk;
- signed release checklist.

### Fabrication fee review

审每块板自己的版本、用途和报价。在布线前用标准叠层、铜厚和孔径试算，尽早发现会触发整单加价的设计选择。下单前用最终 Gerber、钻孔、装配面和工厂报价复核。已冻结或已投板的设计，需改 PCB 才能省的钱单列为下版机会。

| 订单项目 | 选择较低价档前要核对什么 |
| --- | --- |
| 指定叠层、阻抗管控、测试报告 | 分清实物叠层、承诺的阻抗公差、是否交付测试报告。按高速网络核对参考层、介质厚度、成品铜厚、实际线宽/线距和允许偏差。若同一叠层的免费公差已满足接口和验收要求，选免费档。若只验证了标称阻抗，把公差余量列为待核。 |
| 板厚、板材、内外层铜厚 | 分层核对载流、压降、温升、细线间距、阻抗和连接器适配。改铜厚后重新检查受影响的电源路径和高速线，同时核对报价器联动更换的叠层。 |
| 焊盘表面处理、沉金厚度 | 比较本单可做的 OSP、无铅喷锡、沉金及金厚选项。按最细间距器件的焊盘平整度、双面回流次数、储存/返修条件和装配厂要求选择。金手指耐磨镀层按插拔寿命另核。 |
| 阻焊、过孔处理、三防涂覆 | 先辨认“镀膜”对应的订单行。阻焊开窗看 Gerber，过孔盖油、树脂填孔和电镀盖帽看孔与焊盘/钢网的相对位置及吸锡风险；三防漆看湿气、污染和使用环境，并核对连接器和探点的避涂范围。每项分别报价。 |
| 最小孔径/外径、特殊孔 | 从最终钻孔和铜层找出触发档位的孔、外径和焊环，区分 PTH/NPTH，核对工厂对孔径的定义。若现板确有超出便宜档能力的孔，保留费项并指出位置。若需改过孔或 BGA 逃线，将下一版的节省与本单分开。 |
| SMT 与附加服务 | 按封装、装配面、交付环境和验收要求评估特殊钢网、氮气、额外 X-Ray、付费报告、加急等，先核实标准服务包含什么。打样用不到的附加项默认跳过。 |

在现有报价复核中，每行列出工艺、页面已选档 → 建议档、整单差价、具体板上依据，以及“保留 / 可省 / 待核”。分别记录裸板数量和实贴数量。用同一批量、币种和交期重报价，比对完整配置的总价；联动或共用费用只计一次。示例中的 ¥200 阻抗、¥104 孔径、¥106 表面处理属于历史报价，只有逐项符合本版约束且组合重报价后才能计入可省金额。缺少报价就标待报价，缺少关键工程依据就指出要核哪一处。

核对订单能力可查[嘉立创工艺能力](https://www.jlc.com/portal/vtechnology.html)和[阻抗设计说明](https://www.jlc.com/portal/server_guide_38565.html)，价格以对应地区本单报价为准。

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
