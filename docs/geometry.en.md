# How to draw a 51-star American flag

[Project overview](../README.md) · [Three construction sheets](../drawings/construction.en.pdf) · [Star centers](../data/centers.csv)

Start with the flag height $H$. The ratios below work in any unit. The [attachment to Executive Order 10834](https://uscode.house.gov/us/usc/t4/s1/) supplies the flag proportions, stripe height, canton dimensions, and star diameter. The 10 by 12 grid and the 51 positions are specific to this proposal.

## 1. Flag and canton

![The flag has a height-to-length ratio of 10 to 19. The blue canton covers the first two-fifths of the top seven stripes.](../drawings/01-proportions.en.svg)

Take the upper left corner as the origin. Let $x$ increase to the right and $y$ increase downward. Draw 13 equal horizontal stripes, starting and ending with red. Fill the upper left rectangle blue down to the bottom of the seventh stripe.

| Dimension | Proportion | Drawing units |
| --- | --- | ---: |
| Flag height $H$ | $H$ | 136500 |
| Flag length $W$ | $19H/10$ | 259350 |
| Stripe height $S$ | $H/13$ | 10500 |
| Canton width $U$ | $2W/5=19H/25$ | 103740 |
| Canton height $V$ | $7S=7H/13$ | 73500 |
| Horizontal step $p$ | $U/10=19H/250$ | 10374 |
| Vertical step $q$ | $V/12=7H/156$ | 6125 |
| Star diameter $K$ | $0.0616H=77H/1250$ | 8408.4 |
| Outer radius $R$ | $K/2=77H/2500$ | 4204.2 |

The canton occupies 40% of the flag length and exactly seven stripe heights. Its width-to-height ratio is $247/175$. The star diameter is the diameter of the circle through its five tips. The table in the executive order labels that dimension $K$.

The artwork retains the sRGB colors from my original design. The red is `#B32134`, the blue is `#3B3B6D`, and the white is `#FFFFFF`.

## 2. Star centers

![Star centers on a 10 by 12 grid](../drawings/02-layout.en.svg)

Draw nine interior vertical lines and eleven interior horizontal lines. Number the vertical lines from 0 at the left edge to 10 at the right edge. Number the horizontal lines from 0 at the top to 12 at the bottom. The center at each selected intersection is

$$
(x,y)=(ip,jq)=(iU/10,jV/12).
$$

| Column type | Vertical lines $i$ | Horizontal lines $j$ | Count |
| --- | --- | --- | ---: |
| Long | 1, 3, 4, 6, 7, 9 | 1, 3, 5, 7, 9, 11 | 36 |
| Short | 2, 5, 8 | 2, 4, 6, 8, 10 | 15 |

The distance between adjacent columns is $p$. Stars in each column are $2q$ apart. A short column starts $q$ below a long one and has one fewer star. Once the first three columns are complete, translate the block by $3p$ and $6p$ to the right for a total of $3(6+5+6)=51$ stars.

**Symmetry.** Left-right reflection sends $(i,j)$ to $(10-i,j)$, preserving column type. Top-bottom reflection sends it to $(i,12-j)$, preserving row parity. Both transformations preserve the set of centers. Star 26 lies at $(5p,6q)$. The other 50 centers form 25 pairs opposite each other across that point. This symmetry describes the centers. Reflecting an upright star across a horizontal axis would turn its top tip down.

**Clearance.** The closest centers are $q$ from the top or bottom and $p$ from the sides. Both exceed $R$. Centers in different columns are at least $p$ apart, and centers in the same column are separated by at least $2q>p$. Since $2R<p$, even the circumscribed circles remain disjoint.

## 3. Compass and straightedge

![Three steps to construct the solid upright star](../drawings/03-construction.en.svg)

To construct $R=77H/2500$ with a straightedge and compass, first construct $7H/50$, then take $11/50$ of that length. For either step, draw an auxiliary ray from the start of the segment and mark 50 equal steps on it. Join the 50th mark to the far end of the segment. Draw a parallel through the seventh or eleventh mark, respectively. Its intersection with the original segment gives the required fraction.

1. Draw a circle of radius $R$ about center $O$ and construct horizontal and vertical diameters. Mark the highest point $A$ and the rightmost point $T$.
2. Bisect $OT$ at $M$. With center $M$ and radius $MA$, draw an arc that meets the horizontal diameter to the left of $O$ at $P$. Set the compass to $AP$.
3. Beginning at $A$, step this chord clockwise around the circle to obtain $B,C,D,E$ and return to $A$. Join $A,C,E,B,D,A$ in that order.
4. Trace the outline through the five tips and five inner corners. Remove the guides and fill the entire shape white, including the central pentagon. Keep every star upright.

**Why the chord works.** The right triangle $AOM$ gives $AM=\sqrt5 R/2$. Hence $OP=AM-OM=(\sqrt5-1)R/2$. The Pythagorean theorem gives $AP=R\sqrt{(5-\sqrt5)/2}=2R\sin36^\circ$, the side of the inscribed regular pentagon.

## 4. Polygon coordinates

The inner radius is $r=R(3-\sqrt5)/2$. Set $\theta_k=k\pi/5$ for $k=0,1,\ldots,9$. Use $\rho_k=R$ for even $k$ and $\rho_k=r$ for odd $k$. Starting at the top and proceeding clockwise, draw the vertices

$$
X_k=x+\rho_k\sin\theta_k,\qquad Y_k=y-\rho_k\cos\theta_k.
$$

Close the polygon from vertex 9 to vertex 0. The circumscribed diameter is $2R$. The actual bounding box is $2R\cos18^\circ$ wide and $R(1+\cos36^\circ)$ high.

## 5. Worked example and data

For a flag 130 mm high, the length is 247 mm and each stripe is 10 mm high. The canton measures 98.8 by 70 mm. The star diameter is 8.008 mm and the radius is 4.004 mm. These dimensions illustrate one scale. The construction drawings use ratios throughout.

- [JSON specification](../data/flag.json) uses 136500 drawing units per flag height. Every star center has integer coordinates in this system. Multiply a value by the desired height and divide by 136500 to scale it.
- [Centers](../data/centers.csv) are indexed from left to right, then top to bottom within each column. In the example, the first, middle and last centers are $(9.88,35/6)$, $(49.4,35)$ and $(88.92,385/6)$ mm. IDs are for lookup only.
- The [vertex table](../data/vertices.csv) lists ten vertices per star. Both CSVs use `x,y` for drawing units and `x_mm,y_mm` for the 247 × 130 mm example. Decimal exports round to at most nine places. The formulas give the exact geometry.
- Import the [canton DXF](../artwork/canton-mm.dxf) in millimeters. Its origin is the lower left of the canton, with positive y upward, so $y_{DXF}=70-y_{mm}$. The 98.8 × 70 mm frame is on `FRAME_MM`. The 51 closed star polylines are on `STARS_MM`.
