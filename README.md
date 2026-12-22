# 51-Star American Flag Design | The 6-5-6 Pattern

If a 51st state joins the Union, the American flag will gain a star on the [first Fourth of July after admission](https://uscode.house.gov/us/usc/t4/s2/). Where should that star go?

I wanted this **51-star U.S. flag** to look so familiar that you'd have to count the stars to spot the change.

![Proposed 51-star American flag with three groups of 17 white stars and 13 red and white stripes.](artwork/flag.svg)

[Download the SVG](artwork/flag.svg) · [Print the flag](artwork/flag.pdf) · [View the construction drawings](drawings/construction.en.pdf) · [Get the coordinates](data/centers.csv)

## Why 6-5-6?

I started with six stars in a column. That left five gaps, so I put five stars in the next column, one beside each gap. I lined up the third column with the first. Those three columns gave me 17 stars.

Repeating the pattern three times gives all 51.

**6 · 5 · 6  |   6 · 5 · 6  |   6 · 5 · 6**

The four corners mattered to me. Both outside columns have six stars, so the star field fills a rectangle. Fold the blue field in half from top to bottom or from left to right, and the star centers line up. One star sits right where the folds meet. It's the same size as the other 50, with one point facing up.

![Star placement on a 10 by 12 grid. The second, fifth, and eighth columns each contain five stars. The other six columns each contain six.](drawings/02-layout.en.svg)

## What stays the same?

The flag keeps the proportions of the current U.S. flag, as specified in the [attachment to Executive Order 10834](https://uscode.house.gov/us/usc/t4/s1/). My proposal changes the number and placement of the stars.

| Feature | Proportion |
| --- | --- |
| Flag height to length | 10 to 19 |
| Height of each of the 13 stripes | 1/13 of the flag height |
| Width of the blue field (canton) | 2/5 of the flag length |
| Height of the canton | 7/13 of the flag height |
| Diameter of the circle through each star's five tips | 6.16% of the flag height |

To draw the pattern at any size, divide the canton into 10 equal parts across and 12 down. Count grid lines from zero at the top left. In columns 2, 5, and 8, place stars on the even interior horizontal lines. Use the odd lines in the other six columns.

## Artwork and construction files

| For | Files |
| --- | --- |
| Web and illustration | [SVG](artwork/flag.svg) · [Layered SVG](artwork/flag-layered.svg) · [Compact SVG](artwork/flag-compact.svg) |
| Printing | [Vector PDF](artwork/flag.pdf) · [EPS](artwork/flag.eps) · [Black-and-white outline](artwork/flag-outline.svg) |
| Blue field and stars | [Canton](artwork/canton.svg) · [White stars on a transparent background](artwork/stars.svg) · [DXF](artwork/canton-mm.dxf) |
| Drawing by hand | [Flag proportions](drawings/01-proportions.en.svg) · [Star placement](drawings/02-layout.en.svg) · [Five-pointed star](drawings/03-construction.en.svg) · [All three sheets as a PDF](drawings/construction.en.pdf) |
| Math and data | [Exact formulas](docs/geometry.en.md) · [JSON specification](data/flag.json) · [51 centers](data/centers.csv) · [510 vertices](data/vertices.csv) |
| Reproducing the design | [Build and verify the files](tools/README.md) |

An independent design proposal by [ousinnu](https://github.com/ousinnu).
