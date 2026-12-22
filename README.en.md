# A symmetric 51-star American flag

[中文](README.md) · [Vector artwork](artwork/flag.svg) · [Construction sheets](drawings/construction.en.pdf) · [Coordinates and formulas](docs/geometry.en.md)

If the United States admits a 51st state, its flag will change, too. Under [4 U.S.C. § 2](https://uscode.house.gov/us/usc/t4/s2/), each new state adds one star to the blue canton. The change takes effect on the first July 4 following admission.

**Where should the extra star go?**

My proposal gives the 51 star centers two axes of symmetry. I wanted the flag to look so familiar at first glance that you would have to count the stars to notice the change.

![A proposed United States flag with 51 stars arranged in three identical groups of 17.](artwork/flag.svg)

## Start with three columns

I split 51 into three groups of 17. I started with a column of six stars and placed five more in the next column, level with the five gaps in the first. A third column of six lines up with the first. Repeat those three columns twice more and the field is complete.

**6 · 5 · 6　|　6 · 5 · 6　|　6 · 5 · 6**

The corners matter to me. With six stars in both outside columns, the top and bottom rows reach all four corners of the rectangle. Fold the canton along either centerline and the star centers line up in pairs. A single star sits at the intersection, the same size as every other star and pointing up like all the rest.

![Grid of the 51 star centers, with two dashed lines marking the axes of symmetry.](drawings/02-layout.en.svg)

## Draw it at any size

Divide the canton into 10 equal intervals across and 12 down. Count from zero at its upper left. Columns 1, 3, 4, 6, 7 and 9 use the odd horizontal grid lines. Columns 2, 5 and 8 use the even ones. Use only interior intersections.

The [three construction sheets](drawings/construction.en.pdf) show the flag dimensions, the placement grid and the compass-and-straightedge construction of a star. The [geometry notes](docs/geometry.en.md) give exact formulas, symmetry checks and a worked example.

| Use | Files |
| --- | --- |
| Display and editing | [Plain SVG](artwork/flag.svg) · [Layered SVG](artwork/flag-layered.svg) · [Compact SVG](artwork/flag-compact.svg) |
| Print and layout | [Vector PDF](artwork/flag.pdf) · [EPS](artwork/flag.eps) · [Outline](artwork/flag-outline.svg) |
| Canton alone | [Blue canton](artwork/canton.svg) · [White stars on transparent background](artwork/stars.svg) · [DXF in mm](artwork/canton-mm.dxf) |
| Data and code | [Parameters](data/flag.json) · [51 centers](data/centers.csv) · [510 vertices](data/vertices.csv) · [Build and verify](tools/README.md) |

This is my independent design proposal. The flag proportions, stripes and canton dimensions follow [*Our Flag*, U.S. Congress, p. 10](https://www.govinfo.gov/content/pkg/CDOC-109sdoc18/pdf/CDOC-109sdoc18.pdf#page=16). The nine-column layout and star diameter are specific to this proposal.

Design by [ousinnu](https://github.com/ousinnu)
