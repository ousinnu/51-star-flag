# Drawing the 51-star flag

[Overview](../README.en.md) · [中文](geometry.zh.md) · [A4 construction sheets](../drawings/construction.en.pdf)

Choose any flag height $H$. This example uses 130 mm. To divide a segment into $n$ equal parts with a compass and straightedge, draw an auxiliary ray from its first endpoint. Step off $n$ equal lengths along the ray. Join the last mark to the other endpoint and draw parallels through the remaining marks.

## 1. Flag and canton

![Overall dimensions and a scale check](../drawings/01-proportions.en.svg)

Use the upper left as the origin. Positive $x$ runs right and positive $y$ runs down. Draw 13 equal horizontal stripes, with the odd stripes red and the even stripes white. Fill the upper left rectangle blue, down to the bottom edge of the seventh stripe.

| Length | Exact expression | Example in mm | Drawing units |
| --- | --- | ---: | ---: |
| Height $H$ | $13S$ | 130 | 136500 |
| Width $W$ | $19H/10$ | 247 | 259350 |
| Stripe width $S$ | $H/13$ | 10 | 10500 |
| Canton width $U$ | $2W/5$ | 98.8 | 103740 |
| Canton height $V$ | $7S$ | 70 | 73500 |
| Horizontal step $p$ | $U/10=19H/250$ | 9.88 | 10374 |
| Vertical step $q$ | $V/12=7H/156$ | 35/6 | 6125 |
| Outer radius $R$ | $3S/7=3H/91$ | 30/7 | 4500 |

The [reference proportions](https://www.govinfo.gov/content/pkg/CDOC-109sdoc18/pdf/CDOC-109sdoc18.pdf#page=16) apply to the flag, stripes and canton. The submitted JPEG cannot uniquely determine all drawing parameters. The chosen outer radius of $3S/7$ matches the measured 16.87 pixels at a flag height of about 511.8 pixels. The sRGB palette comes from the solid fields, with red `#B32134`, blue `#3B3B6D` and white `#FFFFFF`. The margin around the JPEG is excluded.

## 2. Star centers

![Star centers on a ten by twelve grid](../drawings/02-layout.en.svg)

Draw nine interior vertical lines and eleven interior horizontal lines. Number the vertical lines from 0 at the left edge to 10 at the right edge. Number the horizontal lines from 0 at the top to 12 at the bottom. The center at each selected intersection is

$$
(x,y)=(ip,jq).
$$

| Column type | Vertical lines $i$ | Horizontal lines $j$ | Count |
| --- | --- | --- | ---: |
| Long | 1, 3, 4, 6, 7, 9 | 1, 3, 5, 7, 9, 11 | 36 |
| Short | 2, 5, 8 | 2, 4, 6, 8, 10 | 15 |

The column pitch is $p$. Stars in each column are $2q$ apart. A short column starts $q$ below a long one and has one fewer star. Once the first three columns are complete, translate the block by $3p$ and $6p$ to the right for a total of $3(6+5+6)=51$ stars.

**Symmetry.** Left-right reflection sends $(i,j)$ to $(10-i,j)$, preserving column type. Top-bottom reflection sends it to $(i,12-j)$, preserving row parity. Both transformations preserve the set of centers. Star 26 lies at $(5p,6q)$. The other 50 centers form 25 opposing pairs. This symmetry describes the centers. Reflecting an upright star across a horizontal axis would turn its top tip down.

**Clearance.** The closest centers are $q$ from the top or bottom and $p$ from the sides. Both exceed $R$. Centers in different columns are at least $p$ apart, and centers in the same column are separated by at least $2q>p$. Since $2R<p$, even the circumscribed circles remain disjoint.

## 3. Compass and straightedge

![Three steps to construct the solid upright star](../drawings/03-construction.en.svg)

1. Divide $S$ into seven equal parts and take three of them as $R$. Draw a circle of radius $R$ about center $O$ and construct horizontal and vertical diameters. Mark the highest point $A$ and the rightmost point $T$.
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

## 5. Data and units

- [JSON specification](../data/flag.json) uses 136500 drawing units per flag height. All centers and the outer radius have integer coordinates or lengths. Multiply a value by the desired height and divide by 136500 to scale it.
- [Centers](../data/centers.csv) are indexed from left to right, then top to bottom within each column. In the example, the first, middle and last centers are $(9.88,35/6)$, $(49.4,35)$ and $(88.92,385/6)$ mm. IDs are for lookup only.
- [Vertices](../data/vertices.csv) lists ten vertices per star. Both CSVs use `x,y` for drawing units and `x_mm,y_mm` for the 247 × 130 mm example. Decimal exports round to at most nine places. The formulas give the exact geometry.
- Import the [canton DXF](../artwork/canton-mm.dxf) in millimeters. Its origin is the lower left of the canton, with positive y upward, so $y_{DXF}=70-y_{mm}$. The 98.8 × 70 mm frame is on `FRAME_MM`. The 51 closed star polylines are on `STARS_MM`.
