# Draw.io 数字电路防重叠与正交布线规范（v2.7 自定义库版）

AI 直接生成 `.drawio` XML 时，80% 的丑图和乱线问题都源于**未指定精确引脚锚点**、**反馈线未给绕行拐点**以及**连线 `parent` 归属错误**。遵守以下 6 条规则（并与 [`gate-styles-cheatsheet.md`](gate-styles-cheatsheet.md) 中的精确 75 器件坐标对齐）即可达到教科书级整洁度：

## 1. 常用器件精确引脚锚点示例（严禁使用 Draw.io 内置图形）

以下锚点均对应本库 `LIB:<id>` 的 1:1 原生尺寸与统一 `20px` 引脚桩；完整 75 器件锚点表请查阅 [`gate-styles-cheatsheet.md`](gate-styles-cheatsheet.md)：

| 自定义库器件 (`LIB:<id>`) | 原生尺寸 | 引脚 | 锚点属性（直接拼进 `<edge>` 的 `style`） |
| :--- | :---: | :--- | :--- |
| **2 输入逻辑门** (`LIB:and2` / `or2` / `xor2` 等) | `100×60` | `in0` / `in1` / `out` | `entryX=0;entryY=0.3333;` / `entryX=0;entryY=0.6667;` / `exitX=1;exitY=0.5;` |
| **3 输入逻辑门** (`LIB:and3` / `or3` / `xor3` 等) | `100×70` | `in0` / `in1` / `in2` / `out` | `entryY=0.2143;` / `entryY=0.5;` / `entryY=0.7857;` / `exitX=1;exitY=0.5;` |
| **反相器 / 缓冲器** (`LIB:not` / `LIB:buf`) | `90×50` / `80×50` | `in` / `out` | `entryX=0;entryY=0.5;` / `exitX=1;exitY=0.5;` |
| **D 触发器** (`LIB:dff`) | `100×80` | `d` / `clk` / `q` / `qn` | `entryX=0;entryY=0.3;` / `entryX=0;entryY=0.725;` / `exitX=1;exitY=0.3;` / `exitX=1;exitY=0.7;` |
| **扫描触发器** (`LIB:sdff`) | `110×90` | `d` / `si` / `se` / `clk` / `q` | `entryY=0.2444;` / `0.4333;` / `0.6;` / `0.7667;` / `exitX=1;exitY=0.2889;` |
| **MUX 2:1** (`LIB:mux2`) | `80×100` | `in0` / `in1` / `sel` / `out` | `entryY=0.28;` / `entryY=0.6;` / `entryX=0.5;entryY=1;` / `exitX=1;exitY=0.44;` |

## 2. 反馈回路必须手写 `<Array as="points">`

例如 `Sticky DFF` 的 `Q → OR` 自锁回路，必须给出顶部或底部绕行折点，否则 Draw.io 会把线直接横穿在 DFF 本体上方：

```xml
<mxCell id="w_feedback" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#0F766E;strokeWidth=2;endArrow=none;exitX=1;exitY=0.3;exitDx=0;exitDy=0;entryX=0;entryY=0.3333;entryDx=0;entryDy=0;" edge="1" parent="1" source="u_dff" target="u_or_sticky">
  <mxGeometry relative="1" as="geometry">
    <Array as="points">
      <mxPoint x="650" y="138"/>
      <mxPoint x="650" y="70"/>
      <mxPoint x="420" y="70"/>
      <mxPoint x="420" y="123"/>
    </Array>
  </mxGeometry>
</mxCell>
```

## 3. 分支节点必须放实心黑点（Junction Dot）

当一条信号线（如 `AND` 输出或时钟总线）一分为二时，在分叉坐标 `(cx, cy)` 放一个 `8×8` 实心圆点（`x = cx - 4, y = cy - 4`，样式 `ellipse;fillColor=#1E293B;strokeColor=none;aspect=fixed;`），让人一眼区分“电气连接（有圆点）”与“导线跨接不连（无圆点）”。

## 4. 连线风格统一（与 SVG 内部 `2.0px` 线条等粗）

- **普通门间连线**：`edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#1E293B;strokeWidth=2;endArrow=none;`
- **主输入/输出箭头**：`endArrow=block;endFill=1;endSize=5;`
- **控制/旁路虚线**：加 `dashed=1;dashPattern=5 4;`
- **不要滥用 `rounded=1`**：数字电路原理图用直角（`rounded=0`）最像教科书与 EDA Schematic Viewer。

## 5. 容器与 Z-Order 规则

- 虚线模块框（如 `SSH`、`Decompressor`、`Compactor`）使用普通 `vertex="1"` 矩形置于 XML 最前部，**不要把内部器件强行设成它的 `parent`**（全部统一 `parent="1"` 用绝对坐标排版），可彻底避免 Draw.io 跨容器连线坐标偏移 Bug。
- 模块标题放在框顶部内侧（`verticalAlign=top;align=left;spacingLeft=8;spacingTop=4;`）。

## 6. 出图前快速检查清单

1. 所有 `id` 唯一、无 XML 注释、无未转义 `&` / `<`（HTML 换行用 `&lt;br&gt;`）。
2. 所有器件严格使用 `LIB:<id>` 的 1:1 原生宽高且带 `resizable=0;`，`x, y` 对齐 `10px` 网格，列间距 ≥ `140px`，行间距 ≥ `90px`。
3. 任意多输入门的多条输入线 `entryY` 严格对照 `gate-styles-cheatsheet.md`（如 2 输入门为 `0.3333` 与 `0.6667`）。
4. 任意回环反馈线均已配置 `<Array as="points">` 绕开器件本体。
5. 所有器件 `value=""` 留空，实例名使用独立透明 `text` 放置，不用文字覆盖器件图形。
6. 执行 `python3 scripts/compile_drawio.py draft.drawio output.drawio` 并确认 `0 built-in shapes`。
