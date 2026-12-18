# PixelToMotion Codex Skills

面向板级开发、原理图和代码可读性的 Codex skills，分目录维护，可单独安装，也可配合使用。

这些技能提供工程方法、检查清单和辅助脚本。它们不包含具体产品的原理图、PCB、器件库、商业 EDA 软件或已验证硬件设计。

## 关注微信公众号：PixelToMotion

我的核心专长是 **FPGA 与芯片设计，擅长 Verilog RTL 开发**，同时熟悉信号处理、数据采集和仪器设计。电路设计与硬件调试也是我的技能之一，本仓库整理的是其中的板级开发工具。

欢迎关注 **微信公众号「PixelToMotion」**，交流 FPGA / ISP 芯片设计、Verilog、计算机视觉、信号处理、数据采集、仪器设计与机械臂控制，了解项目中的设计取舍、开发过程和调试复盘。

> 这里是一个软硬兼施的极客阵地，用于分享学习心得和个人思考。围绕计算机视觉（CV）、ISP芯片设计、FPGA应用，机械臂控制，打通“感知（眼）-加速（脑）-控制（手）”的全栈技术链路。关注我，一起让芯片看懂世界，让机器拥有双手！

**关注方式：打开微信 → 搜索 `PixelToMotion` → 选择「公众号」→ 关注。**

GitHub 保存可复用的工具与 skills，公众号记录项目如何一步步推进。如果这些工具对你有帮助，也欢迎 Star 本仓库。

## 选择技能

| Skill | 用途 | 入口 |
| --- | --- | --- |
| `pixeltomotion-board-design-flow` | FPGA/SoC板卡设计、PCB与制造，以及Vivado/Vitis安装、独立Linux环境、首板测试工程和工程教程 | [SKILL.md](pixeltomotion-board-design-flow/SKILL.md) |
| `pixeltomotion-kicad-schematic-readability` | 整理已有 KiCad 原理图的符号、连线、分页和文字，并比较修改前后的逐 Pin 连接与元数据 | [SKILL.md](pixeltomotion-kicad-schematic-readability/SKILL.md) |

主流程在需要美化原理图时调用独立的可读性技能；只做原理图整理时，可以直接使用后者。主流程说明以英文为主，可读性技能说明以中文为主。

软件与首板调试分支包括[FPGA工具链安装](pixeltomotion-board-design-flow/references/fpga-toolchain-setup.md)、[独立Linux与SD启动](pixeltomotion-board-design-flow/references/embedded-linux-bringup.md)、[测试工程实现](pixeltomotion-board-design-flow/references/fpga-test-projects.md)和[工程教程写法](pixeltomotion-board-design-flow/references/engineering-tutorials.md)。覆盖本机安装检查、XSA/FSBL/U-Boot/DTS/Buildroot、LED/OCM/DDR/SD/DMA/ADC测试及DDR/LVDS/BITSLIP原理说明；按任务读取对应分支，不因软件任务重新启动PCB审查。具体版本、板卡引脚、延时和实板结果仍来自目标项目。

主流程还包含[铜皮 DFM、安装孔与紧固件禁布、工厂 CAM 核对](pixeltomotion-board-design-flow/references/copper-dfm-and-mounting-keepouts.md)：检查实际铺铜中的微缝、细铜与窄颈，分别核对孔壁间距和螺钉/垫片/垫柱接触范围，并对照原始网络检查生产文件中的连接变化。文中的数值示例不作为其他项目的默认制造规则。

需要板卡审查或投板判断时，可使用[kicad-happy 与人工联合审查流程](pixeltomotion-board-design-flow/references/kicad-happy-system-review.md)：复核自动分析候选，检查核心板/底板的实际路径、电平、供电、启动模式及装配条件，并给出对应原型目标的明确建议。未安装分析器时说明检查方式与覆盖限制；静态检查和名义匹配不等于首板实测通过。

规划开发/调试底板时，先核对[整机操作与装配流程](pixeltomotion-board-design-flow/references/debug-carrier-operability.md)，覆盖开关机、复位恢复、指示与探测点、电源预算和工厂焊接范围。选料及下单前还应进行[批量物料比价](pixeltomotion-board-design-flow/references/workflow-gates.md#part-cost-review)和[制造工艺费用复核](pixeltomotion-board-design-flow/references/workflow-gates.md#fabrication-fee-review)，结合真实焊盘、电气余量及对应批次报价判断可省项目。

## 目录

```text
pixeltomotion-codex-skills/
├── README.md
├── pixeltomotion-board-design-flow/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   ├── references/
│   │   ├── ai-complex-board-playbook.md
│   │   ├── debug-carrier-operability.md
│   │   ├── fpga-toolchain-setup.md
│   │   ├── embedded-linux-bringup.md
│   │   ├── fpga-test-projects.md
│   │   ├── engineering-tutorials.md
│   │   ├── pcb-layout-routing-convergence.md
│   │   ├── copper-dfm-and-mounting-keepouts.md
│   │   ├── workflow-gates.md
│   │   ├── engineering-review-checklists.md
│   │   ├── kicad-happy-system-review.md
│   │   ├── artifact-schemas.md
│   │   └── manual-eda-collaboration.md
│   └── scripts/
│       ├── init_board_project.py
│       └── validate_board_package.py
└── pixeltomotion-kicad-schematic-readability/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── assets/icon.svg
    ├── references/
    │   ├── layout-patterns.md
    │   ├── kicad-editing.md
    │   └── verification.md
    └── scripts/
        ├── compare_netlists.py
        └── check_layout.py
```

`SKILL.md` 是每个技能的入口；`references/` 按任务需要读取；`scripts/` 提供可独立运行的辅助工具；`agents/` 保存界面元数据。

## 安装

下载或克隆本仓库后，将需要的**完整技能文件夹**复制到当前 Codex 环境支持的技能目录。不要只复制 `SKILL.md`。

```bash
git clone https://github.com/PixelToMotion/pixeltomotion-codex-skills.git
cd pixeltomotion-codex-skills
```

以下示例在仓库根目录执行。若配置了 `CODEX_HOME`，使用其下的 `skills/`；否则使用用户目录下的 `.codex/skills/`。已有同名技能时先比较版本并保留本地修改。

### Linux / macOS

```bash
skill_dir="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skill_dir"
cp -R pixeltomotion-board-design-flow "$skill_dir/"
cp -R pixeltomotion-kicad-schematic-readability "$skill_dir/"
```

### Windows PowerShell

```powershell
$skillDir = if ($env:CODEX_HOME) {
    Join-Path $env:CODEX_HOME 'skills'
} else {
    Join-Path $env:USERPROFILE '.codex/skills'
}
New-Item -ItemType Directory -Force -Path $skillDir | Out-Null
Copy-Item -Recurse ./pixeltomotion-board-design-flow $skillDir
Copy-Item -Recurse ./pixeltomotion-kicad-schematic-readability $skillDir
```

也可以随项目放入其 `.agents/skills/` 目录。请使用当前运行环境实际支持的发现方式，并在技能列表中确认安装结果。

## 使用示例

推进现有板卡：

```text
使用 $pixeltomotion-board-design-flow 继续这个 SoC 核心板的 PCB 收敛。
先读取项目交接与活动版本，遵守已批准的固定模块和制造规则，
按功能批次施工，交付可编辑工程、原生检查结果和剩余风险。
```

整理已有原理图：

```text
使用 $pixeltomotion-kicad-schematic-readability 优化这份 KiCad 原理图。
保留电路、位号、值、封装、DNP 和 PCB 关联，改善符号、直接连线与分页，
交付可编辑工程、原生 PDF、修改前后网表比较和逐页检查结果。
```

建立开发环境、测试工程和教程：

```text
使用 $pixeltomotion-board-design-flow 检查并配置本机Vivado/Vitis和这块Zynq板的Linux开发环境。
沿用独立U-Boot、DTS和Buildroot路线，按本板真实参数建立首板测试工程。
每个工程写构建、运行、验收说明，详细解释DDR参数和需要的LVDS/训练原理；
分别记录主机编译、原生实现/时序、仿真和实板验证，保留未关闭问题。
```

提供当前根工程、项目库与规则、已批准的设计边界和输出目录。已有项目时优先沿用其文件结构和受控数据，不必重新初始化工程。

## 工具与脚本

辅助脚本仅依赖 Python 标准库，建议使用 Python 3.9 或更新版本。原理图导出、ERC、PCB DRC 和渲染仍需要能原生读取项目的 KiCad 版本及相关工具；先核对本机 CLI 帮助。脚本路径相对于仓库根目录，实际调用时也可使用技能安装目录的绝对路径。

| 脚本 | 功能与边界 |
| --- | --- |
| `init_board_project.py` | 创建需求、参考、Pin Map、接口及板卡审查表格骨架；保留已有文件，不生成电路或 PCB |
| `validate_board_package.py` | 检查配套工程骨架的文件、CSV、重复引脚/触点和状态；属于结构检查 |
| `compare_netlists.py` | 比较完整 KiCad XML 网表的物理连接、器件字段、NC 类型标记等，并输出网络名映射 |
| `check_layout.py` | 检查从最终图纸独立提取的几何 JSON 中的框重叠和导线穿越；不直接解析 KiCad，也不替代逐页目视检查 |

创建和检查可选工程骨架：

```bash
python pixeltomotion-board-design-flow/scripts/init_board_project.py ./my-board --boards core,carrier
python pixeltomotion-board-design-flow/scripts/validate_board_package.py ./my-board
```

比较修改前后的原生 XML 网表：

```bash
python pixeltomotion-kicad-schematic-readability/scripts/compare_netlists.py before.xml after.xml --report comparison.json --mapping net_names.csv
```

依赖完整网络名的项目可加 `--strict-net-names`；要求电气类型一致时可加 `--strict-pin-types`。几何输入格式及完整验证要求见[验证说明](pixeltomotion-kicad-schematic-readability/references/verification.md)。

主流程中提及的 [kicad-happy](https://github.com/aklofas/kicad-happy) 是可选第三方工具，需要另行安装；本仓库不捆绑其代码或依赖。

## 工程边界与维护

- 遵守目标项目的授权、器件资料、制造规则和已批准接口，不套用示例项目的层数、封装政策或机器路径。
- 原理图美化保留电气设计；需改变电压、引脚、器件或冻结类型的问题作为独立设计变更处理。
- 区分结构检查、原生 ERC/DRC、计算、仿真和实测。脚本通过、零未连接或制造资料齐备，各自只证明其检查覆盖的范围。
- 技能中的经验来自工程实践总结，尚无对应首板实测性能背书；具体项目仍需自己的制造、装配和硬件验证。
- 修改技能时同步检查入口、引用文件、脚本参数和界面元数据。分享时保留完整目录，排除缓存、凭证及私有项目资料。

## 代码可读性

[pixeltomotion-code-readability](pixeltomotion-code-readability/SKILL.md) 统一自有仓库的个人文件头、Python/C 可读性和生成代码规范，并提供只读的缺失与重复文件头检查。
