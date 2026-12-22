# 一种极为对称的 51 星美国国旗方案

[English](README.en.md) · [矢量原图](artwork/flag.svg) · [作图图纸](drawings/construction.zh.pdf) · [坐标与公式](docs/geometry.zh.md)

如果美国有一天迎来第 51 个州，国旗也要随之改变。根据[《美国法典》第 4 编第 2 条](https://uscode.house.gov/us/usc/t4/s2/)，每当一个新州加入联邦，国旗的蓝色星区就要增加一颗星，变更在该州加入后的第一个 7 月 4 日生效。

**多出来的那颗星，应该放在哪里？**

我给出了一种极为对称的排法。我希望人们第一眼看到的仍是熟悉的星条旗，仔细数过才发现，原来已经有了 51 颗星。

![51 星美国旗。蓝色星区由三组相同的六星、五星、六星列组成。](artwork/flag.svg)

## 从三列开始

我把 51 拆成三个 17。先竖着排六颗星，旁边一列排五颗，正好对准第一列的五个空隙。第三列再排六颗，和第一列齐平。把这三列向右重复两次，就得到完整的九列。

**6 · 5 · 6　｜　6 · 5 · 6　｜　6 · 5 · 6**

我特别在意蓝色星区的四个角。最左和最右两列都排满六颗星，上下两端齐平，星阵的外轮廓就和蓝色矩形一致。沿着水平或竖直中线对折，每个星心都能找到重合的位置。两条中线恰好交在一颗星的中心，它和另外五十颗星一样大，也有一个角朝上。

![蓝色星区的星心网格。红点是星心，虚线是星心分布的两条对称轴。](drawings/02-layout.zh.svg)

## 如何复绘

将蓝色星区横向分成 10 等份，纵向分成 12 等份，从左上角开始，边线编号为 0。第 1、3、4、6、7、9 列取奇数横线，第 2、5、8 列取偶数横线。所有星心都在内部格线上。

[三页作图图纸](drawings/construction.zh.pdf)给出旗面尺寸、星心位置和单颗五角星的尺规画法。[数学说明](docs/geometry.zh.md)列出可用于任意尺寸的公式、对称性验证和尺寸示例。

| 用途 | 文件 |
| --- | --- |
| 显示与编辑 | [通用 SVG](artwork/flag.svg) · [分层 SVG](artwork/flag-layered.svg) · [精简 SVG](artwork/flag-compact.svg) |
| 印刷与排版 | [矢量 PDF](artwork/flag.pdf) · [EPS](artwork/flag.eps) · [黑白轮廓](artwork/flag-outline.svg) |
| 单独使用星区 | [蓝底星区](artwork/canton.svg) · [透明底白星](artwork/stars.svg) · [毫米制 DXF](artwork/canton-mm.dxf) |
| 计算与复核 | [参数 JSON](data/flag.json) · [51 个星心](data/centers.csv) · [510 个轮廓点](data/vertices.csv) · [生成与校验](tools/README.md) |

这是我的个人设计提案。旗面长宽比、条纹和星区外框参照[美国国会《Our Flag》第 10 页](https://www.govinfo.gov/content/pkg/CDOC-109sdoc18/pdf/CDOC-109sdoc18.pdf#page=16)。九列星位和星径采用本方案的制图规格。

设计者 · [ousinnu](https://github.com/ousinnu)
