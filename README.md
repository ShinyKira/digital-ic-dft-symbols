# Digital IC / RTL / DFT Standard IEEE Symbol Library & Draw.io AI Skill (v2.7)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Symbols](https://img.shields.io/badge/Symbols-75%20IEEE%20SVG-0F766E.svg)](#75-器件清单7-大类)
[![Tools](https://img.shields.io/badge/Tools-Draw.io%20%7C%20Visio%20%7C%20AI%20Skill-1D4ED8.svg)](#快速开始)

专为 **数字 IC / RTL / SoC / DFT（OCC / EDT / SSN / IJTAG / JTAG / MBIST）** 工程师打造的 **75 器件教科书级 IEEE Std 91 / MIL-STD-806B 标准符号库**，同步提供 **Draw.io `<mxlibrary>` 侧边栏库**、**Microsoft Visio 原生 `.vssx` 矢量模具**、**独立矢量 SVG 源文件**，以及**强制使用自定义库的离线 Draw.io AI Skill**。

> An open-source **75-symbol IEEE Std 91 / MIL-STD-806B vector library** for Digital IC, RTL, SoC, and DFT (OCC / EDT / SSN / IJTAG / JTAG / MBIST) schematics — ready for **Draw.io**, **Microsoft Visio**, raw **SVG**, and **AI-assisted Draw.io generation**.

全库严格执行 **`PIN_LEN = 20px` 全向统一引脚桩长度**、**`2.0px` 统一线宽（内置 `vector-effect="non-scaling-stroke"`）**、**精确引脚级原生连接锚点** 与 **`10px` 网格整数倍外框**。

![75 器件总览](./symbol_sheet_preview.png)

---

## 快速开始

### 1. Draw.io（推荐）
1. 下载 [`digital_ic_dft_library.xml`](./digital_ic_dft_library.xml)（或一键下载整套 [`digital-ic-drawio-kit.zip`](./digital-ic-drawio-kit.zip)）。
2. 在 Draw.io（Web / Desktop）中点击 **`File → Open Library from → Device...`**，选择 `digital_ic_dft_library.xml`。
3. 拖出任意器件即自带**逐引脚精确连接点（`points=[...]`）**与 **`resizable=0`（防止拉伸变粗）**，外部连线设置 `strokeWidth = 2px` 即可无缝对齐。

### 2. Microsoft Visio
1. 下载 [`visio/digital_ic_dft_stencil.vssx`](./visio/digital_ic_dft_stencil.vssx)（支持 Visio 2013–2021 / Plan 2）。
2. 在 Visio 左侧 **形状** 面板点击 **`更多形状 → 打开模具...`** 导入，或复制到 `文档\我的形状\` 目录自动加载。
3. 详细说明与 Windows 本机 COM 重生成脚本见 [`visio/README.md`](./visio/README.md)。

### 3. AI 辅助绘制 Draw.io 原理图（离线 AI Skill）
- 将 [`drawio-skill/`](./drawio-skill/SKILL.md) 目录直接配置为你的 Coding Agent / Claude / Antigravity / Codex Skill，或在对话中附带 `SKILL.md` + `references/symbol_manifest.json`。
- 草稿 XML 中使用 `style="LIB:<symbol_id>"`，然后通过内置编译器校验并打包：
  ```bash
  python3 drawio-skill/scripts/compile_drawio.py draft.drawio output.drawio
  ```
- 编译器会自动内联 1:1 原生 SVG 尺寸并**硬性拦截**任何 Draw.io 自带粗糙形状。

---

## 目录结构

| 路径 | 说明 |
| :--- | :--- |
| [`digital_ic_dft_library.xml`](./digital_ic_dft_library.xml) | Draw.io `<mxlibrary>` 图元库（75 个标准符号，拖出自带逐引脚精确锚点与 `resizable=0`） |
| [`svg/`](./svg/) | 全部 75 个独立矢量 SVG 源文件（统一 `#1E293B`、`2.0px` 线宽、`20px` 引脚桩、纯白填充） |
| [`symbol_sheet_preview.png`](./symbol_sheet_preview.png) | 高清全量 75 符号对照预览表（v2.7） |
| [`visio/`](./visio/README.md) | **Microsoft Visio 原生矢量模具（v2.7，75 器件）**：含直接可用的 `digital_ic_dft_stencil.vssx`（每个引脚末端内置精确 Connection Points）与 Windows 本机重生成脚本 `build_visio_stencil.ps1` |
| [`drawio-skill/`](./drawio-skill/SKILL.md) | **完整离线 AI Skill（v2.7）**：强制 100% 使用随附自定义库资源、严禁 Draw.io 自带图形，内置 `scripts/compile_drawio.py` 编译器与强校验器、`references/symbol_manifest.json`（含 75 器件 Base64 SVG 与精确引脚坐标）、`references/gate-styles-cheatsheet.md`、`assets/digital_ic_dft_library.xml` 及 3 个已编译样例 |
| [`digital-ic-drawio-kit.zip`](./digital-ic-drawio-kit.zip) | 一键打包下载整套资料（含 75 SVG + Draw.io 图库 + Visio 模具 + v2.7 Skill） |

---

## 75 器件清单（7 大类）

1. **基础逻辑门与三态器件（20 个）**：`and2/3/4`、`nand2/3/4`、`or2/3/4`、`nor2/3/4`、`xor2/3`、`xnor2/3`、`not`、`buf`、`tribuf`、`triinv`（三态反相器）
2. **复合门与算术/数据通路（8 个）**：`xor_circle` (⊕)、`aoi22`、`oai22`、`adder` (+)、`multiplier` (×)、`comparator` (`==/>`)、`alu`、`shifter` (`≪/≫`)
3. **多路选择、译码器与编码器（8 个）**：`mux2`、`mux4`、`demux2`、`demux4`、`decoder` (`N:2^N`)、`dec2to4`（带 EN 2:4 译码器）、`encoder` (`2^N:N`)、`clk_mux`（无毛刺时钟 Mux）
4. **时序与跨时钟域（7 个）**：`dff`、`dff_neg`、`dff_arst`、`dff_en`、`latch`、`sync_2ff`、`reg_file`
5. **DFT / OCC / EDT / SSN / IJTAG / JTAG（21 个）**：`sdff`、`sdffr`（带异步复位 RN）、`sdffs`（带异步置位 SN）、`lockup_latch`、`icg`、`occ`、`ssh`、`edt_decomp`、`edt_comp`、`sib`（带 `SEL` / `toSEL`）、`sib_detail`（展开版 SIB，带 `SEL` / `toSEL`）、`tdr`（IJTAG TDR，带 `SEL`）、`tap_ctrl`（IEEE 1149.1）、`bfd`（独立降频加宽）、`bfm`（独立升频缩窄）、`output_pipe`、`rx1x_pipe`、`ssn_mux`（SSN 旁路 Mux）、`ssn_pipe`（L→R `D Q`）、`ssn_pipe_rl`（R→L `Q D`）、`pipe_stage`（通用 N-bit Pipe）
6. **SSN N-bit 总线与位宽互连（4 个）**：`ssn_bus_n`（N-bit 总线 `/N`）、`bus_arrow_n`（单向 N-bit 箭头总线）、`bus_split`（总线拆分 `N→hi/lo`）、`bus_merge`（总线合并 `hi/lo→N`）
7. **SoC 宏块、时钟、IO 与 Tie Cell（7 个）**：`sram`、`fifo`、`pll`、`clk_div`（分频器 ÷N）、`io_pad`、`tie1` (`1'b1`)、`tie0` (`1'b0`)

---

## 版本演进摘要

- **v2.7（72 → 75 器件）**：将旧 `bfd_bfm` 拆分为独立的官方风格 `bfd` 与 `bfm`，新增反向流水线 `ssn_pipe_rl`（R→L）与通用 N-bit `pipe_stage`，同步更新 Draw.io 库、Visio 模具与离线压缩包。
- **v2.6（72 器件）**：为 `tdr` 与 `sib` 新增 `SEL` 输入引脚，为 `sib` / `sib_detail` 新增 `toSEL` 输出引脚（Draw.io + Visio 同步更新）。
- **v2.5（64 → 72 器件）**：新增 `tdr`、`sib_detail`、`ssn_mux`、`ssn_pipe`、`ssn_bus_n`、`bus_arrow_n`、`bus_split`、`bus_merge`，并同步重构 Visio `.vssx` 模具。

---

## License

本项目采用 [MIT License](LICENSE) 开源，欢迎自由使用、二次扩展、提交 Issue 与 PR。
