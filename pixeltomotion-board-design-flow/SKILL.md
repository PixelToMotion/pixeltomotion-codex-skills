---
name: pixeltomotion-board-design-flow
description: Develop, continue, or audit complex FPGA, SoC, mixed-signal, carrier, and daughtercard boards from requirements and reference reuse through PCB convergence, manufacturing and first-board bring-up. Also use for board-related Vivado/Vitis setup, embedded Linux environments, FPGA/SoC test projects and engineering tutorials. Use the companion pixeltomotion-kicad-schematic-readability skill for presentation-only schematic cleanup; this workflow is not for unrelated desktop Linux administration.
---

# PixelToMotion 复杂电路板 AI 开发流程

## 硬件研发顺序与 PCB 授权

每块自研板的新设计、改版和接续工作均按以下顺序执行。逐板核对适用版本，在现有项目记录中注明用户确认、许可和评审结论的出处。

1. **确认系统架构与接口。** 核对板卡分工、跨板引脚、方向、电平、供电、时钟、复位及安全状态。
2. **完成器件选型、原理图设计与评审。** 核对器件和封装、网表、ERC 及跨板接口，记录未决项。
3. **由用户本人确认 PCB 设计输入。** 以下四组均须确认，缺项列为待确认，不能自行选用默认值。
   - 板卡尺寸、外形、安装孔和机械限制。
   - 层数、叠层、板材、板厚及铜厚。
   - 板厂及加工工艺、最小线宽线距、孔径。
   - 阻抗要求、布局约束及成本目标。
4. **获得用户明确许可后才可开始或恢复 PCB 布局。** 确认参数不等于许可布局。布局完成后提交评审，记录对应版本和结论。
5. **布局评审通过后才可布线和制造验证。** 试布、扇出、铺铜、自动布线及制板文件生成同样受限。投板、下单仍需另行授权。

此前的笼统授权、历史交接提示、既有草案和工具检查通过均不能替代上述确认、许可或评审。规则同样适用于临时副本、其他工作树、脚本和自动流程。输入改变或授权撤回时暂停受影响的工作，保留草案和验证记录，核对变更后的确认与许可范围。

未获布局许可时，不创建或改动板框、安装孔、器件位置、铜层或走线，不将原理图变更同步到 PCB。可以只读核查草案、记录图板差异、整理候选参数，并继续系统接口和原理图工作。

## Deliverables within the approved phase

Deliver the next usable engineering artifact and its evidence, within the user's requested scope. This skill supports AI implementation as well as human drawing: editable EDA for board work, and reproducible sources/builds/documentation for FPGA software work. A plan or clean parser result alone is not an implementation.

## Establish scope and current truth

1. Read project instructions, the current-state/risk/next-action sections of the handoff, and any active-design pointer such as `CURRENT_DESIGN.json`. Then open the board and controlled sources needed for this task. Do not mechanically load the entire project history.
2. Identify the active revision, source schematic/PCB, project rules, libraries, current interface maps, latest native checkpoint, and which outputs are stale. Resolve conflicting pointers before editing affected objects. Read-only archaeology may explain an old decision; it does not make an archived board current.
3. Count **required functions**, **physical bindings**, **connected spare/reserved resources**, and **unconnected pad groups** separately. Recompute from current rows rather than copying a historical headline. Count a powered bank and its downstream loads together.
4. Verify the current board, approved inputs, explicit layout permission and layout review against the sequence above. Reuse documented decisions that still apply. Perform routine operations only within the permitted phase. A general implementation request cannot open the next phase.
5. Preserve working originals and make reviewable copies/diffs. Ask only for missing decisions that materially affect the design or a controlled change outside authorization. Unknown pin identity, unsafe voltage, ambiguous mating, or conflicting ratings stop that affected decision; continue independent work.

`FROZEN` means approved revision input, not electrically proven. `VALIDATED` must name scope and method: source check, native EDA, calculation, simulation, or measurement. Keep `OPEN/PROVISIONAL`, accepted prototype risks, and production release separate. No built board means no measured hardware claims.

## Choose the working mode

- **New design or phase change:** read [workflow-gates.md](references/workflow-gates.md). Partition only the boards the product needs. Optional starter and structural validator are bundled; resolve `scripts/` relative to this skill, not the user's repository:

  ```text
  python <skill-directory>/scripts/init_board_project.py <output-directory> --boards core,carrier
  python <skill-directory>/scripts/validate_board_package.py <project-directory>
  ```

  These create/check tables; they do not synthesize circuits, run ERC/DRC, or certify hardware. Follow an existing project's schema rather than imposing the starter layout. Read [artifact-schemas.md](references/artifact-schemas.md) when creating controlled tables.
- **Part selection, reference BOM reuse, or PCBA quotation review.** Compare the fitted batch cost before freezing order codes and again against the assembler's matched BOM before ordering. Use [the part-cost review](references/workflow-gates.md#part-cost-review) to show the main cost drivers, qualified alternatives and savings at the user's quantity.
- **PCB or SMT process selection and quotations.** At stackup/via selection and again before order confirmation, apply the [fabrication fee review](references/workflow-gates.md#fabrication-fee-review). Recommend the lowest quoted configuration that meets this board's requirements and show which options account for the difference.
- **Complex-board implementation, dense BGA, reference transplant, or branch merge:** read [ai-complex-board-playbook.md](references/ai-complex-board-playbook.md). It contains the operational invariants learned during SoC core/carrier convergence.
- **Development/debug carrier planning, power-source changes, or pre-layout completeness:** read [debug-carrier-operability.md](references/debug-carrier-operability.md). Before dense routing, settle the assembled power-on/off, reset/recovery, observable rails and ground, service access and assembly workflow. Apply the user's chosen minimum scope; do not copy every peripheral from a reference board.
- **PCB layout/routing or DSN/SES/Freerouting:** also read [pcb-layout-routing-convergence.md](references/pcb-layout-routing-convergence.md). Tool/version-specific observations are diagnostic leads, not universal restrictions.
- **Copper-fill DFM, mounting-hole clearance, fabrication release or factory CAM changes:** read [copper-dfm-and-mounting-keepouts.md](references/copper-dfm-and-mounting-keepouts.md). Apply its filled-copper and fastener-envelope checks during PCB work, not only after a factory reports a problem.
- **User draws in EDA:** read [manual-eda-collaboration.md](references/manual-eda-collaboration.md). Give a drawable unit with exact pins, values, sources and required return evidence.
- **Install or repair a board's Vivado/Vitis and cross-development environment:** read [fpga-toolchain-setup.md](references/fpga-toolchain-setup.md). Inspect existing installations first, select the required device/tool components, validate real CLI/backend operation and preserve usable environments.
- **Independent U-Boot/Linux/Buildroot or SD-boot engineering:** read [embedded-linux-bringup.md](references/embedded-linux-bringup.md). Adapt the actual hardware handoff, bootloader, DTB, rootfs and image as separate artifacts; PetaLinux is an option, not an assumed prerequisite.
- **FPGA/SoC tests, memory/storage, DMA or ADC receiver implementation:** read [fpga-test-projects.md](references/fpga-test-projects.md). Build the requested stages from controlled pins and real vendor primitives, keep destructive tests isolated and distinguish generated artifacts from timing closure and board tests. For requested tutorials or per-project explanations, also read [engineering-tutorials.md](references/engineering-tutorials.md).
- **Existing schematic needs visual cleanup:** use the independent `pixeltomotion-kicad-schematic-readability` companion as described below. Do not restart an already readable schematic just because an old snapshot was poor.
- **Board review, core/carrier joint review, or “can I fabricate / how likely is first-board success?”:** read [kicad-happy-system-review.md](references/kicad-happy-system-review.md) and the applicable [engineering-review-checklists.md](references/engineering-review-checklists.md) sections. Use the installed kicad-happy analyzers as a baseline, then verify their candidates and the system-level gaps. Explain what was actually checked and give a prototype decision tied to the user's acceptance target. Do not turn routing work into this full workflow without a concrete review need.

## Develop the board

1. **Requirements and architecture.** Separate hard limits, targets, exclusions and simultaneous-use modes. Establish bandwidth, power, thermal, pin/bank and software/boot feasibility, board partition and acceptance tests. Distinguish first-board functional goals from full-rate or production claims. Before placement, walk through how the assembled board will be powered, switched off, reset, recovered and probed; record implemented, intentionally omitted and unresolved functions. An unmentioned basic operation is not automatically an intentional omission.
2. **Reference reuse.** Prefer relevant official evaluation boards, checklists and device guides; respect user-selected qualified references. Audit proven third-party modules where useful. Classify each block `REUSE/REUSE_WITH_AUDIT/ADAPT/REDESIGN/DELETE`, with source revision, differences and rationale. Preserve mature working topology and layout when conditions match. For memory/storage, reuse includes geometry, vias, power, decoupling and reference planes, not only schematic nets.
3. **Parts and exact geometry.** Follow the project's permitted footprint sources and modification policy. Prefer audited existing exact objects over recreating them. Do not impose another project's footprint policy, EDA brand, layer count or machine paths. If creation/conversion is permitted, treat it as separate package engineering with vendor land-pattern, pad numbering, EP, Pin 1, mask/paste, mechanical and assembly review. A name or suffix match is insufficient.
4. **Pins and interfaces.** Build physical ball/pad/contact rows covering signal, power, ground, reference, strap, NC/DNU and spare resources. Check exact device/package databases, P/N, clock capability, banks, voltage, direction, power-off state and cross-board mating. Resource feasibility or generated XDC is not a vendor implementation pass. Do not repurpose an unused-looking pin without checking its ownership and attached load.
5. **Power, clocks and reset.** Close worst-case load and startup budgets, sequence/fault truth tables, straps, PG/EN/reset ownership, clock accuracy/jitter and no-backpower paths. Exact programmed oscillators require the complete order code/configuration. Ordinary R/C/L can remain controlled by value/rating/tolerance/package where project policy allows; do not overselect brands, but preserve required dielectric and effective capacitance.
6. **Schematic implementation.** Implement with the authorized native tools or controlled generation path. Provide editable sources, native PDF, BOM, netlist, ERC and source/revision record. Compare actual exported physical pins, values, footprints and population to controlled tables. Check electrical-type coverage; all-bidirectional symbols can hide driver conflicts behind ERC zero. Release only reviewed interfaces into dependent routing.
7. **PCB construction.** Follow [Phase 6](references/workflow-gates.md#phase-6---pcb-prelayout-and-routing). After input confirmation and explicit layout permission, load approved rules, respect fixed modules and place components. Reserve screw, washer and standoff envelopes separately from drill clearance. Stop for layout review. Only after it passes, route in functional batches with high-speed escapes and return paths planned first. Track copper, pose and pad changes and preserve existing connectivity and reference planes.
8. **Review and converge.** At meaningful interface/block/merge checkpoints, refill and run native checks under verified rules, compare schematic/PCB physical identity, classify findings and remaining pad groups, and resolve batch regressions. For an FPGA/SoC carrier, review both boards' actual paths, pin/bank domains, power ownership and boot/mode settings; apply [the joint-review workflow](references/kicad-happy-system-review.md). Zero unconnected, zero copper DRC, all DRC dispositions, nominal timing, impedance and hardware function are different claims. Close a repaired issue against the repaired version rather than carrying an old blocker forward.
9. **Manufacturing and procurement.** Produce revision-matched Gerber/ODB++ as supported, drills, job/IPC/netlist, stack/process notes, BOM/CPL, assembly/Pin 1/DNP drawings, and audit the actual archive contents. Inspect refilled copper and exported Gerbers for microgaps, slivers and narrow necks; distinguish intended same-net connections from required isolation before filling or removing copper. Review factory order stackup, substitutions, package units, supply and orientation. When factory CAM changes arrive, compare them to the sent originals and original netlist rather than accepting screenshots as electrical equivalence. Prepare reviewable files before any required final approval; sending orders/messages/payment needs its own authorization.
10. **First board.** Use a staged current-limited bring-up plan tied to requirements: resistance, rails/ramp/reference/reset, boot/recovery, memory/storage, interfaces, analog and simultaneous operation. Implement prerequisites at the point they are needed: a DDR reference wait must happen before DDR initialization/training, including JTAG paths. Use the software references above when setup or test implementation is requested; do not restart EDA or change frozen interfaces to make a software example fit. Deliver each requested test with its build/run/acceptance explanation. Record instruments, firmware, conditions and raw data; calculations or replay never become measurements.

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

A requested fabrication review must end with an explicit recommendation for the user's intended prototype, the actual blockers or manufacturing conditions, and the dominant bring-up risks. Do not report only analyzer counts, fabricate a success percentage, or promise “WORK”/DDR performance from static checks. Follow the decision and evidence format in [kicad-happy-system-review.md](references/kicad-happy-system-review.md).

Do not require every possible analysis for every project. Apply the Gates and acceptance evidence justified by the user's product and risk. An explicitly accepted engineering prototype may proceed with documented risks within authorization; it remains distinct from performance validation or production release. End with a concrete editable result or a precise affected hold, while continuing work that does not depend on that hold.
