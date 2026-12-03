# 验证与交付证据

## 根工程导出

在匹配版本的 KiCad 中执行以下形态的命令，具体参数先查看本机帮助。引号和输出路径按当前工程设置，不使用上次任务的临时路径。

```bash
kicad-cli sch export netlist --format kicadxml -o before.xml original/root.kicad_sch
kicad-cli sch erc --format json -o before_erc.json original/root.kicad_sch
kicad-cli sch export netlist --format kicadxml -o after.xml edited/root.kicad_sch
kicad-cli sch erc --format json -o after_erc.json edited/root.kicad_sch
kicad-cli sch export pdf -o readable.pdf edited/root.kicad_sch
```

只对命令成功退出且完整的导出文件继续验证。保存最终原理图哈希及 KiCad 版本。不得将导出失败、空 XML 或缺少 component/net 数据视为相等。

## 连通性比较

运行随技能提供的 `scripts/compare_netlists.py`。它不修改工程，输出 JSON 检查报告和 CSV 新旧网络名映射。默认忽略 KiCad `#` 开头的虚拟电源标号，将物理 `(reference, pin-number)` 集合作为一个网络的身份；检测漏脚、多脚、短接、拆网、原有字段丢失、DNP/排除状态及可从导出中识别的 NC 类型标记变化。对于含 `units/unit/pins` 的导出，还比较声明的物理 pin 集合。

- `--strict-net-names`：把名称/层级路径变化也视为失败；已有按完整网络名匹配的规则时优先使用。
- `--strict-pin-types`：把所有导出的电气类型变化视为失败；普通运行仍在报告中列出这些变化，需逐项解释。
- 退出码 0 为所比较的不变量通过，1 为差异，2 为输入/解析失败。

该脚本不是厂家引脚核验，也不证明 UUID/PCB 关联、隐藏/共享引脚语义、没有导出的孤立单位、变体配置或 NC 标记几何位置正确。另从最终原理图审查完整单位及引脚清单、所有 NC、UUID/路径和项目变体；脚本报告未覆盖声明引脚时必须补做清单核对。脚本允许新增显示字段，但不允许原字段丢失；Sheetname/Sheetfile 是层级元数据，单独观察其变化。

计数相同不代表连线相同。自动命名的 NC 网络名可能变化；页内标签会产生页名前缀。保留拓扑且名称变化时，提供映射，不声称“网络名完全未变”。

## 几何辅助检查

`check_layout.py` 读取独立从**最终原理图**提取的全局几何 JSON，不直接解析 KiCad。尺寸单位统一为 mm，所有坐标都必须包含旋转/镜像变换。格式如下：

```json
{
  "source_sha256": "最终根原理图的实际 SHA-256",
  "pages": [{
    "name": "power",
    "expected_owners": ["符号实例UUID/unit1", "另一个符号实例UUID/unit1"],
    "objects": [
      {"id": "body1", "owner": "符号实例UUID/unit1", "kind": "body", "bbox": [10, 10, 30, 30]},
      {"id": "ref1", "owner": "符号实例UUID/unit1", "kind": "text", "bbox": [10, 5, 20, 8]},
      {"id": "pinname1", "owner": "符号实例UUID/unit1", "kind": "text", "internal": true, "bbox": [12, 15, 20, 17]},
      {"id": "body2", "owner": "另一个符号实例UUID/unit1", "kind": "body", "bbox": [50, 10, 55, 20]}
    ],
    "wires": [{"id": "w1", "a": [32, 20], "b": [48, 20]}]
  }]
}
```

body 是实际实体图形范围，不含可被导线接入的引脚引线；text 覆盖每个可见位号、值、网络名、页标题等的渲染边界。`internal: true` 仅用于有意画在自身实体内的引脚名/内部标记，不用于掩盖外部字段重叠。expected_owners 从完整放置实例清单得到，不从提供给检查器的对象列表反推。脚本拒绝未覆盖的 symbol owner。

检查器报告本体/文字框相交和导线穿越本体/文字。轴对齐包围框对曲线和旋转图形是保守近似，可能误报；逐项查看实际图形，不伪造边界消除结果。它不验证网络，不推导 junction，也不证明文本提取完整或哈希来源真实。若没有可靠提取器，做原生渲染检查并如实说几何自动检查未执行。

## ERC 与渲染

比较前后 ERC 的类型、关联引脚/网名及数量，不以改变 unit 数造成的重复警告变化推断电路变坏或变好。保留源问题清单。修正本次新引入的离网格、悬空标签、重复位号、库不匹配等；原有电路错误不擅自修改。

用 PDF/SVG 原生输出渲染所有页面，检查总览和关键局部。关心符号本体、位号和值的相互遮挡、母线下端的 GND、跨接端接的间距、fan-out 不穿 IC、图框与长层级标题。修改任一影响布局/连线的对象后重导出受影响证据。

交付验证摘要时分别给出：物理器件/引脚/网络计数、拓扑差异、字段差异、NC/单位覆盖、ERC 错误与警告、几何检查覆盖范围、人工渲染检查及名称/UUID/路径影响。不把所有检查合并成无条件的“全部通过”。
