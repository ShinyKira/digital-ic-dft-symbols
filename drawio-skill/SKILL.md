---
name: digital-ic-drawio
description: 强制使用本 Skill 随附的 75 器件自定义标准 IEEE/DFT SVG 图元库资源（assets/digital_ic_dft_library.xml + references/symbol_manifest.json + scripts/compile_drawio.py）生成教科书级数字 IC、RTL 与 DFT（OCC / EDT / SSN / IJTAG / JTAG / MBIST）架构及门级电路原理图的 Draw.io（.drawio）文件。严禁使用任何 Draw.io 自带电气/逻辑门/流程图图形，全库统一 20px 引脚桩与 10px 网格，覆盖 2/3/4 输入门、三态缓冲/三态反相器、AOI/OAI、ALU、MUX/DEMUX、译码器/编码器、DFF/Latch/Sync、SDFF/SDFFR/SDFFS/ICG/OCC/SSH/EDT/SIB/TDR/TAP/独立 BFD/独立 BFM/OutputPipeline/Receiver1xPipeline/SSN Pipeline(L→R/R→L)/N-bit Pipe/SSN Mux/N-bit Bus、SRAM/FIFO/PLL/分频器/Pad/Tie Cell。
---

# Digital IC & DFT Draw.io 绘图技能 v2.7（强制 75 器件自定义库 · 引脚级原生锚点 · 统一 20px 引脚桩）

本 Skill 专为 **数字 IC / VLSI / RTL / DFT 工程师** 设计，指导 AI 输出**未压缩的原生 Draw.io XML（`.drawio`）**，严格遵循 **IEEE Std 91 / MIL-STD-806B** 教科书原理图规范。全库 **75 个器件**严格执行 **`PIN_LEN = 20px` 全向统一引脚桩**、**`2.0px` 统一线宽（内置 `vector-effect="non-scaling-stroke"`）**、**精确引脚级 Draw.io 连接锚点（`points=[...]`，可直接从每个引脚拉线）** 与 **`10px` 网格整数倍外框**。

---

## 🔴 最高优先级铁律：只准用随附自定义库 + 严禁放大/拉伸器件！

**AI 每次画图必须无条件遵守以下禁令与强制执行路径：**

1. **🚫 严禁调用任何 Draw.io 自带图库**：
   - 绝对禁止在 `.drawio` XML 中出现 `shape=mxgraph.electrical.*`、`shape=mxgraph.digital.*`、`shape=mxgraph.flowchart.*` 或任何 Draw.io 内置逻辑门/电路符号！
   - 绝对禁止用普通矩形框写字（如写 `"AND"`、`"DFF"`、`"SDFFR"`）冒充电路器件！
2. **🚫 严禁放大、缩小或非等比拉伸器件（防线条变粗变丑）**：
   - **必须严格 1:1 按速查表中的原生 `w × h` 填写 `<mxGeometry width="..." height="..."/>`**（例如 `and2` 只能是 `100×60`，`and4` 只能是 `100×80`，`sdffr` 只能是 `110×110`），**绝不允许为了撑满画布而把门放大到 1.5× / 2×**！
   - 器件样式中应带 `resizable=0;` 防止误拉伸；如果画布显得空旷或模块较多，**正确做法是调整画布 `pageWidth × pageHeight` 与模块间距**，而不是放大单个逻辑门！
   - 外部连线统一用 `strokeWidth=2;`（与本库 SVG 内部 `2.0px` 线条完全等粗，视觉无缝衔接）。
3. **✅ 100% 强制使用本 Skill 随附资源文件中的 75 器件 SVG 图元**：
   - 随附资源清单：
     - `references/symbol_manifest.json`：全部 75 器件的完整 Draw.io `style`（`image=data:image/svg+xml,<BASE64>` + 精确 `points=[...]`）
     - `references/gate-styles-cheatsheet.md`：75 器件 1:1 原生尺寸与 `(entryX/Y, exitX/Y)` 速查表
     - `scripts/compile_drawio.py`：自动将 `LIB:<id>` 编译为内联 SVG、**自动将超标尺寸强制锁回 1:1 原生 `w×h`**，并**硬性拦截任何 Draw.io 自带图形**
     - `assets/digital_ic_dft_library.xml`：Draw.io 侧边栏 `<mxlibrary>` 导入文件（采用原生压缩 `<mxGraphModel>` 格式，拖出即自带每个引脚的精确连接点与 `resizable=0`）
   - **有 Python 环境（强烈推荐）**：草稿 XML 中所有器件统一写 `style="LIB:<symbol_id>"`（例如 `style="LIB:bfd"`、`style="LIB:bfm"`、`style="LIB:ssn_pipe"`、`style="LIB:tdr"`、`style="LIB:sib"`），随后**必须执行**：
     ```bash
     python3 scripts/compile_drawio.py draft.drawio output.drawio
     ```
     脚本会自动内联本库 Base64 SVG 并锁定 1:1 原生尺寸；若检测到任何 Draw.io 内置形状则直接报错终止。
   - **纯对话 / 无脚本内网 Web AI**：直接从随附的 `references/symbol_manifest.json` 检索对应器件，原样粘贴其完整 `style` 字段（并在末尾附加 `resizable=0;`）与**精确 1:1 原生 `w × h`**，绝不缩放器件，绝不退回使用 Draw.io 自带形状。
4. **仅以下非器件辅助元素允许使用 Draw.io 基础图元**：
   - 模块虚线分组框：`rounded=0;whiteSpace=wrap;html=1;fillColor=none;strokeColor=#94A3B8;dashed=1;dashPattern=6 4;strokeWidth=1.2;verticalAlign=top;align=left;spacingLeft=8;spacingTop=4;fontStyle=1;fontSize=11;fontColor=#475569;`
   - 纯文字端口/实例标签：`text;html=1;strokeColor=none;fillColor=none;align=right;verticalAlign=middle;fontFamily=Helvetica;fontSize=12;fontStyle=1;fontColor=#1E293B;`
   - 连线分支实心点（8×8）：`ellipse;fillColor=#1E293B;strokeColor=none;aspect=fixed;`
   - 正交信号线/总线：`edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#1E293B;strokeWidth=2;endArrow=none;`

---

## 1. 随附 75 器件自定义库总览（7 大类，统一 20px 引脚桩）

完整尺寸与精确引脚锚点见 [`references/gate-styles-cheatsheet.md`](references/gate-styles-cheatsheet.md)：

| 分类 | 数量 | 可用符号 ID（`LIB:<id>`） |
| :--- | :---: | :--- |
| **A. 基础逻辑门与三态缓冲/反相器** | 20 | `and2`, `and3`, `and4`, `nand2`, `nand3`, `nand4`, `or2`, `or3`, `or4`, `nor2`, `nor3`, `nor4`, `xor2`, `xor3`, `xnor2`, `xnor3`, `not`, `buf`, `tribuf`, `triinv`（三态反相器） |
| **B. 复合门与算术/数据通路** | 8 | `xor_circle` (⊕), `aoi22`, `oai22`, `adder` (+), `multiplier` (×), `comparator` (`==/>`), `alu`, `shifter` (`≪/≫`) |
| **C. 多路选择、译码器与编码器** | 8 | `mux2`, `mux4`, `demux2`, `demux4`, `decoder` (`N:2^N`), `dec2to4`（带 EN 2:4 译码器）, `encoder` (`2^N:N`), `clk_mux`（无毛刺时钟 Mux） |
| **D. 时序与跨时钟域** | 7 | `dff`, `dff_neg`（下降沿）, `dff_arst`（异步复位）, `dff_en`（带使能）, `latch`, `sync_2ff`（双级同步）, `reg_file` |
| **E. DFT / OCC / EDT / SSN / IJTAG / JTAG** | 21 | `sdff`, `sdffr`（异步复位 RN）, `sdffs`（异步置位 SN）, `lockup_latch`, `icg`, `occ`, `ssh`, `edt_decomp`, `edt_comp`, `sib`（带 SEL/toSEL）, `sib_detail`（展开版 SIB）, `tdr`（带 SEL）, `tap_ctrl`, `bfd`（独立降频加宽）, `bfm`（独立升频缩窄）, `output_pipe`, `rx1x_pipe`, `ssn_mux`, `ssn_pipe`（L→R D Q）, `ssn_pipe_rl`（R→L Q D）, `pipe_stage`（通用 N-bit Pipe） |
| **F. SSN N-bit 总线与位宽互连** | 4 | `ssn_bus_n`（`N`-bit 总线 `/N`）, `bus_arrow_n`（单向 `N`-bit 箭头总线）, `bus_split`（总线拆分 `N→hi/lo`）, `bus_merge`（总线合并 `hi/lo→N`） |
| **G. SoC 宏块、时钟、IO 与 Tie Cell** | 7 | `sram`, `fifo`, `pll`, `clk_div`（分频器 ÷N）, `io_pad`, `tie1` (`1'b1`), `tie0` (`1'b0`) |

> **若遇 5 输入以上门或特殊子模块**：用本库 2/3/4 输入门级联或虚线框组合本库器件，**绝不退回使用 Draw.io 内置图形**。

---

## 2. 强制 XML 结构与布线规范

详细布线规则见 [`references/xml-routing-rules.md`](references/xml-routing-rules.md)。核心铁律：

1. **只输出原生未压缩 XML**：完整 `<mxfile> → <diagram> → <mxGraphModel>`，**严禁**写 XML 注释（`<!-- ... -->`），**严禁** Base64 压缩 `<diagram>`。
2. **器件 `value=""` 留空**：实例名（如 `U_SDFFR_0`、`U_DEC2TO4`）用独立透明 `text` 放在器件上方或下方。
3. **严格对齐引脚锚点**：连线必须显式设置 `exitX/exitY` 与 `entryX/entryY` 为 [`references/gate-styles-cheatsheet.md`](references/gate-styles-cheatsheet.md) 中的精确数值。
4. **从左到右信号流 + 10px 网格**：`Input → Logic → Output` 从左向右排列，坐标对齐 10px 网格，列间距 ≥ `140px`，行间距 ≥ `90px`；反馈线必须用 `<Array as="points">` 从上方/下方 `30–40px` 空白通道绕行。
5. **纯白底教科书配色（最多 4 语义色）**：通用信号 `#1E293B`、Scan/数据 `#1D4ED8`、时钟/SE/TE/EN/IJTAG `#0F766E`、输出压缩/Fail `#5B21B6`。

---

## 3. 标准 5 步执行流

1. **查随附库**：查阅 `references/gate-styles-cheatsheet.md` 或运行 `python3 scripts/compile_drawio.py --list`，确认每个器件对应的 `LIB:<id>`。
2. **分列排坐标**：按信号深度划分 `Col 0..K`，器件宽高严格使用库默认值（全为 `10px` 倍数，引脚桩统一 `20px`）。
3. **编写 XML**：底层虚线框在前，器件写 `style="LIB:<id>"`（无脚本环境直接填 `symbol_manifest.json` 的 `style`），连线与分支实心点在后。
4. **编译并强制校验**：执行 `python3 scripts/compile_drawio.py draft.drawio output.drawio`，确认输出 `0 built-in shapes`。
5. **0 报错交付**：如有任何 `ERROR` 立即修正并重跑校验。

---

## 4. 开箱即用参考样例（100% 随附自定义库编译）

- [`examples/ssn_on_chip_compare.drawio`](examples/ssn_on_chip_compare.drawio)
- [`examples/edt_xmask_compactor.drawio`](examples/edt_xmask_compactor.drawio)
- [`examples/and4_decoder_demo.drawio`](examples/and4_decoder_demo.drawio)
