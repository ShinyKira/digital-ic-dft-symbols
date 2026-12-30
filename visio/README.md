# Microsoft Visio 专用标准数字 IC / DFT 模具库（v2.7 · 75 器件）

Draw.io 的 `digital_ic_dft_library.xml`（`<mxlibrary>`）不能直接导入 Microsoft Visio；本目录提供 **Visio 专用 `.vssx` 模具**（适用 Visio 2013 / 2016 / 2019 / 2021 / Visio Plan 2）：

## 文件说明

| 文件 | 说明 |
| :--- | :--- |
| [`digital_ic_dft_stencil.vssx`](./digital_ic_dft_stencil.vssx) | **直接可用版 Visio 模具（v2.7，75 器件）**：75 个器件全部转为 Visio 原生矢量 `<Geometry>`（非位图，任意缩放清晰可改色），每个引脚末端内置精确 Visio 连接点（`<Section N="Connection">`，可直接从引脚拉线）并锁定纵横比（`LockAspect=1`），比例统一为 `10px = 0.1 in`（`20px` 引脚桩 = `0.2 in`）。 |
| [`build_visio_stencil.ps1`](./build_visio_stencil.ps1) | **Windows 一键本机重生成脚本（备用/二次扩充）**：若公司旧版 Visio 对纯 XML 打包模具提示兼容性问题，或你后续新增了自定义 SVG，在装有 Visio 的 Windows 上右键 PowerShell 运行 `powershell -ExecutionPolicy Bypass -File .\build_visio_stencil.ps1`，即可调用本机 Visio COM 接口 15 秒生成带缩略图与精确引脚连接点的 `digital_ic_dft_stencil_com.vssx`。 |

## 在 Visio 中导入方法

1. 打开 Microsoft Visio → 左侧 **形状** 面板点击 **更多形状 → 打开模具...**
2. 选择 `digital_ic_dft_stencil.vssx` 即可在左侧看到全部 75 个标准器件（也可复制到 `文档\我的形状\` 目录以便每次启动自动出现）。
3. 拖出任意器件后，将“连接线”工具悬停在引脚末端，出现绿色连接点 `×` 即可直接吸附拉线。
