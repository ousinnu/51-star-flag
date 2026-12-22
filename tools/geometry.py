"""Exact grid for three copies of the same 6-5-6 block. No image input."""
from math import pi, sin, cos, sqrt

# Keep the original coordinate system so all 51 centers remain exact integers.
# For the 247 x 130 mm example there are 1,050 units per millimeter.
S = 10500
H = 13*S
W = 19*H//10
U, V = 2*W//5, 7*S
P, Q = U//10, V//12
# Executive Order 10834, dimension K. Star diameter is 0.0616 of the hoist.
K = 77*H/1250
R = K/2
INNER = R*(3-sqrt(5))/2
PER_MM = 1050
RED, BLUE, WHITE = '#B32134', '#3B3B6D', '#FFFFFF'
LAYOUT = (6, 5, 6)*3

def grid():
    """Column i, grid line j, center x, center y. Origin is top left."""
    for i in range(1,10):
        for j in range(2 if i in (2,5,8) else 1, 12, 2):
            yield i, j, i*P, j*Q

STARS = tuple(grid())

def star(x=0, y=0, radius=R):
    """Simple polygon, clockwise from its upward tip in screen coordinates."""
    ratio = (3-sqrt(5))/2
    return [(x+d*sin(k*pi/5),y-d*cos(k*pi/5))
            for k in range(10)
            for d in [radius if k%2==0 else radius*ratio]]

def num(n):
    return f'{n:.9f}'.rstrip('0').rstrip('.') if abs(n)>5e-10 else '0'

def points(vertices):
    return ' '.join(f'{num(x)},{num(y)}' for x,y in vertices)
