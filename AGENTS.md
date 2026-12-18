# pixeltomotion-codex-skills


## 代码可读性与个人文件头（2026-12-15）

- 所有自研代码、测试、脚本、代码模板和生成源码均带 PixelToMotion 文件头，含 Author、Website、WeChat、File、稳定 Date 和 Description。网站为 https://www.pixeltomotion.com，公众号为 PixelToMotion。保留解释器入口、编码声明和原版权。第三方原件、冻结快照、归档及依赖不改写。
- Python 与 C/C++ 使用四空格缩进，展开分号拼接和单行控制流，按校验、初始化、计算和输出分组留空行。长表达式分行，复杂步骤采用明确命名或功能函数，尽量不用魔鬼数字。保持 API、数值运算次序、协议与错误语义。
- 应用全局 skill `pixeltomotion-code-readability`，规则真值在同级 pixeltomotion-codex-skills/pixeltomotion-code-readability/SKILL.md。生成器负责其输出的格式与文件头，交付前用该 skill 的只读脚本检查缺失和重复文件头。批量处理保留明确清单与原件，不碰其它窗口的冻结输入。
