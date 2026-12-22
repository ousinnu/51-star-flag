# 生成与校验 / Build and verify

[中文首页](../README.md) · [English overview](../README.en.md)

以下命令均在仓库根目录运行。Python 3.9 或以上版本的标准库即可生成矢量图、制图 SVG 和数据表，校验脚本会比较各版星位、两条对称轴、星形轮廓、边界和文件链接。

Run these commands at the repository root with Python 3.9 or newer. The standard library is sufficient for the SVG, EPS, DXF, data tables and verification. The source geometry is in [geometry.py](geometry.py). No reference image is required.

```sh
python3 tools/build.py
python3 tools/plates.py
python3 tools/verify.py
```

## 生成 PDF / PDF output

仓库内已包含 PDF。重新生成时，先安装依赖。图纸使用 [Noto Sans SC 可变字体](https://github.com/google/fonts/tree/main/ofl/notosanssc)。将下载的 TTF 路径传给生成脚本即可。旗面 PDF 不需要字体文件。

PDF files are included. To regenerate them, install the dependencies and provide the path to the [Noto Sans SC variable TrueType font](https://github.com/google/fonts/tree/main/ofl/notosanssc). The artwork PDF itself is font-free. The following example uses a POSIX shell and a local virtual environment.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tools/requirements.txt
mkdir -p .cache
curl -fL 'https://raw.githubusercontent.com/google/fonts/main/ofl/notosanssc/NotoSansSC%5Bwght%5D.ttf' -o .cache/NotoSansSC.ttf
.venv/bin/python tools/build.py --pdf
.venv/bin/python tools/plates.py --pdf-font .cache/NotoSansSC.ttf
.venv/bin/python tools/verify.py
```

## 输出说明 / Export notes

- [通用 SVG](../artwork/flag.svg)按组和列组织，每颗星都是独立多边形。[分层 SVG](../artwork/flag-layered.svg)把条纹、蓝底和三组星分为五个 Inkscape 图层。[精简 SVG](../artwork/flag-compact.svg)只定义一颗星，用引用重复构图。
- The plain SVG has individual polygons grouped by block and column. The layered version supplies five Inkscape layers. The compact version reuses one star definition.
- [透明白星](../artwork/stars.svg)在白底上会隐去，请叠放在有色背景上。DXF 导入时选毫米，停用外框图层可单独取星。
- The white star overlay needs a colored background. Import the DXF in millimeters and hide the frame layer for the stars alone.
- 输出为 RGB 矢量图。A4 图纸请以 100% 打印，第一页校准尺应为 20 mm。第二、三页为放大示意。
- Color artwork uses RGB. Print the A4 sheets at 100% and check the 20 mm scale on the first page. The other two pages are enlarged details.
