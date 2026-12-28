from studio import *

wall = mat('wall', '#F4F2ED', .7)
slab = mat('slab', '#FBFAF7', .6)
wood = mat('wood', '#D3B690', .55)
woodd = mat('woodd', '#A98660', .5)
blue = mat('blue', '#2446C9', .35, coat=.4)
fab = mat('fab', '#C9CDD6', .95)
fabb = mat('fabb', '#3D5BD0', .9)
cream = mat('cream', '#EDE7DB', .9)
glass = mat('glass', '#DCE8F2', .04, trans=1, ior=1.2)
metal = mat('metal', '#3A3D44', .4, metal=.7)
leaf = mat('leaf', '#86A472', .7)
leaf2 = mat('leaf2', '#9DB987', .7)
bark = mat('bark', '#7B6552', .8)
soil = mat('soil', '#DDE0DC', .9)
grass = mat('grass', '#C5D0B4', .95)
warm = mat('warm', '#FFE3B0', .5, emit=2.2)
B = lambda *a, m=slab, b=.012: box(*a, m, b)

# plinth
prism(rrect(0, 0, 13.4, 9.4, .35), 0, .32, slab, .04)
prism(rrect(-.1, .2, 12.6, 8.5, .2), .32, .36, soil, .01)
z = .36
F = 2.75                    # storey height
X0, X1, XR = -4.9, 1.5, 4.7  # open wing, solid wing
Y0, Y1 = -1.9, 2.7
t = .14

# floors
B(X0 - .1, XR + .1, Y0 - .1, Y1 + .1, z, z + .16)
B(X0, X1, Y0, Y1, z + .16, z + .19, m=wood, b=0)
z1 = z + .19
z2 = z + F
B(X0 - .1, XR + .1, Y0 - .1, Y1 + .1, z2, z2 + .2)
B(X0, X1, Y0, Y1, z2 + .2, z2 + .23, m=wood, b=0)
z3 = z2 + .23
# floor plank seams
seam = mat('seam', '#B8976F', .6)
boxes([(X0, X1, y, y + .012, zz, zz + .002) for zz in (z1, z3) for y in [Y0 + .3 * i for i in range(1, 16)]], seam, 0)

# back and left walls (cutaway), with window openings on the back wall
def back(za, zb, wins):
    x = X0
    for a, b, c, d in wins:
        B(x, a, Y1 - t, Y1, za, zb, m=wall)
        B(a, b, Y1 - t, Y1, za, c, m=wall)
        B(a, b, Y1 - t, Y1, d, zb, m=wall)
        B(a, b, Y1 - t * .6, Y1 - t * .4, c, d, m=glass, b=0)
        B((a + b) / 2 - .02, (a + b) / 2 + .02, Y1 - t, Y1, c, d)
        x = b
    B(x, X1 + .05, Y1 - t, Y1, za, zb, m=wall)
back(z1, z2, [(-4.2, -2.6, z1 + .9, z2 - .5)])
back(z3, z3 + 2.2, [(-3.9, -2.5, z3 + .8, z3 + 1.8)])
B(X0, X0 + t, Y0, Y1 - t, z1, z2, m=wall)
B(X0, X0 + t, Y0, Y1 - t, z3, z3 + 2.2, m=wall)

# solid wing
H2 = z2 + .2 + 2.35
def facade_front(za, zb, x0, x1, holes):
    x = x0
    for a, b, c, d in holes:
        B(x, a, Y0, Y0 + t, za, zb, m=wall, b=0)
        if c > za: B(a, b, Y0, Y0 + t, za, c, m=wall, b=0)
        B(a, b, Y0, Y0 + t, d, zb, m=wall, b=0)
        x = b
    B(x, x1, Y0, Y0 + t, za, zb, m=wall, b=0)
def facade_side(za, zb, holes):
    y = Y0 + t
    for a, b, c, d in holes:
        B(XR - t, XR, y, a, za, zb, m=wall, b=0)
        B(XR - t, XR, a, b, za, c, m=wall, b=0)
        B(XR - t, XR, a, b, d, zb, m=wall, b=0)
        B(XR - .08, XR - .06, a, b, c, d, m=glass, b=0)
        B(XR - .1, XR + .03, (a + b) / 2 - .025, (a + b) / 2 + .025, c, d)
        B(XR - .02, XR + .1, a - .06, b + .06, c - .07, c)
        y = b
    B(XR - t, XR, y, Y1 - t, za, zb, m=wall, b=0)
dz = z + .16
facade_front(dz, z2, X1, XR, [(1.95, 2.95, dz, dz + 2.05), (3.35, 4.3, dz + .75, dz + 2.05)])
facade_front(z2 + .2, H2, X1, XR, [(2.0, 4.25, z2 + .5, z2 + 2.0)])
facade_side(dz, z2, [(-1.0, .3, dz + .75, dz + 2.05), (.9, 2.1, dz + .75, dz + 2.05)])
facade_side(z2 + .2, H2, [(-1.0, 2.1, z2 + .75, z2 + 2.0)])
B(X1, X1 + t, Y0 + t, Y1 - t, z1, z2, m=wall, b=0)
B(X1, X1 + t, Y0 + t, Y1 - t, z2 + .2, H2, m=wall, b=0)
B(X1 + .05, XR, Y1 - t, Y1, dz, H2, m=wall, b=0)
# interior of solid wing: warm glow through windows
B(X1 + .3, XR - .3, Y1 - .5, Y1 - .4, dz + .2, z2 - .2, m=warm, b=0)
B(X1 + .3, XR - .3, Y1 - .5, Y1 - .4, z2 + .4, H2 - .2, m=warm, b=0)
B(3.35, 4.3, Y0 + .05, Y0 + .07, dz + .75, dz + 2.05, m=glass, b=0)
B(2.0, 4.25, Y0 + .05, Y0 + .07, z2 + .5, z2 + 2.0, m=glass, b=0)
for x in (2.75, 3.5):
    B(x - .025, x + .025, Y0 - .02, Y0 + .1, z2 + .5, z2 + 2.0)
B(3.8, 3.85, Y0 - .02, Y0 + .1, dz + .75, dz + 2.05)
# roof slab, parapet and planting
B(X1 - .15, XR + .22, Y0 - .22, Y1 + .15, H2, H2 + .18, b=.02)
B(X1 + .1, XR - .05, Y0 + .05, Y1 - .1, H2 + .18, H2 + .21, m=soil, b=0)
B(1.95, 3.0, .9, 1.9, H2 + .18, H2 + .6)
B(3.3, 4.4, -1.4, -.95, H2 + .18, H2 + .48, m=cream)
for i in range(4):
    tree(3.45 + i * .27, -1.18, H2 + .34, .72, leaf if i % 2 else leaf2, bark, i, .5)
# the cobalt door
B(1.98, 2.92, Y0 - .03, Y0 + .07, dz + .01, dz + 2.02, m=blue, b=.012)
for k in range(1, 5):
    B(1.98 + k * .188 - .004, 1.98 + k * .188 + .004, Y0 - .034, Y0 - .028, dz + .06, dz + 1.98, m=mat('bd', '#1A349B', .4), b=0)
B(2.76, 2.8, Y0 - .11, Y0 - .07, dz + .75, dz + 1.35, m=mat('h', '#E6E8EC', .25, metal=1))
B(1.75, 3.15, Y0 - .85, Y0, dz + 2.12, dz + 2.22, b=.01)
B(1.8, 3.1, Y0 - .75, Y0 - .1, z, z + .1)
B(1.6, 3.3, Y0 - 1.15, Y0 - .1, z, z + .05)
# path and lawns
for i in range(4):
    B(1.75, 3.15, -3.4 - i * .22 - .0, -3.4 - i * .22 + .17, z, z + .035) if i < 3 else None
B(-5.9, 1.2, -4.0, -2.35, z, z + .05, m=grass, b=.02)
B(3.7, 6.0, -4.0, -2.35, z, z + .05, m=grass, b=.02)
B(5.15, 6.0, -2.2, 4.2, z, z + .05, m=grass, b=.02)

# ground floor furniture
B(-3.8, -2.0, -1.45, .5, z1, z1 + .02, m=cream)
def sofa(x, y, zz):
    B(x, x + 2.0, y, y + .85, zz + .08, zz + .36, m=fab, b=.06)
    B(x, x + 2.0, y + .62, y + .9, zz + .3, zz + .78, m=fab, b=.08)
    for xx in (x - .16, x + 1.96):
        B(xx, xx + .2, y, y + .9, zz + .08, zz + .56, m=fab, b=.07)
    B(x + .08, x + .5, y + .42, y + .6, zz + .36, zz + .72, m=fabb, b=.06)
    B(x + 1.45, x + 1.88, y + .42, y + .6, zz + .36, zz + .7, m=cream, b=.06)
for a in ((-4.7, -3.9, -1.55, .55, .08, .36), (-4.72, -4.46, -1.55, .55, .3, .8), (-4.7, -3.9, -1.7, -1.5, .08, .56), (-4.7, -3.9, .5, .7, .08, .56)):
    B(*a[:4], z1 + a[4], z1 + a[5], m=fab, b=.06)
B(-4.47, -4.28, -1.42, -1.0, z1 + .36, z1 + .74, m=fabb, b=.06)
B(-4.47, -4.28, .02, .44, z1 + .36, z1 + .72, m=cream, b=.06)
cyl(-2.95, -.55, z1 + .32, z1 + .37, .48, woodd, bevel=.01)
cyl(-2.95, -.55, z1, z1 + .32, .05, metal)
cyl(-2.82, -.5, z1 + .37, z1 + .47, .07, blue, .09)
cyl(-4.3, .95, z1, z1 + .03, .16, metal); cyl(-4.3, .95, z1, z1 + 1.3, .015, metal)
cyl(-4.3, .95, z1 + 1.25, z1 + 1.55, .22, warm, .14)
# kitchen island + stools
B(-1.2, .45, -.75, -.1, z1, z1 + .84, m=slab)
B(-1.28, .53, -.83, -.02, z1 + .84, z1 + .91, m=woodd)
for x in (-.9, -.35, .2):
    cyl(x, -1.2, z1 + .52, z1 + .58, .16, blue if x == -.35 else cream, bevel=.01)
    cyl(x, -1.2, z1, z1 + .52, .02, metal)
    cyl(x, -1.2, z1, z1 + .02, .13, metal)
B(-1.1, 1.45, 1.95, 2.5, z1, z1 + .85, m=cream)
B(-1.1, 1.45, 1.9, 2.5, z1 + .85, z1 + .9, m=slab)

# upper floor
B(-1.15, -1.03, .2, Y1 - t, z3, z3 + 1.15, m=wall)
B(-4.35, -2.35, -.05, 2.35, z3 + .1, z3 + .34, m=woodd, b=.03)
B(-4.28, -2.42, .0, 2.25, z3 + .34, z3 + .58, m=slab, b=.07)
B(-4.32, -2.38, -.03, 1.45, z3 + .42, z3 + .64, m=fabb, b=.07)
for x in (-4.15, -3.28):
    B(x, x + .74, 1.65, 2.15, z3 + .56, z3 + .76, m=slab, b=.08)
B(-4.4, -2.3, 2.35, 2.5, z3, z3 + 1.05, m=woodd, b=.03)
B(-2.1, -1.55, 1.8, 2.35, z3, z3 + .45, m=cream)
cyl(-1.82, 2.08, z3 + .45, z3 + .6, .03, metal); cyl(-1.82, 2.08, z3 + .6, z3 + .82, .14, warm, .1)
B(-3.2, -.2, -1.45, -.35, z3, z3 + .02, m=cream)
# desk, monitor, chair, shelves
B(-4.72, -4.1, -1.7, -.45, z3 + .72, z3 + .78, m=woodd)
for x in (-1.66, -.54):
    B(-4.7, -4.14, x, x + .05, z3, z3 + .72, m=metal, b=0)
B(-4.6, -4.56, -1.5, -.7, z3 + .95, z3 + 1.42, m=metal); B(-4.6, -4.55, -1.15, -1.05, z3 + .78, z3 + .96, m=metal)
B(-4.56, -4.55, -1.47, -.73, z3 + .98, z3 + 1.39, m=blue, b=0)
B(-3.95, -3.45, -1.35, -.8, z3 + .42, z3 + .5, m=fab, b=.03); B(-3.48, -3.41, -1.35, -.8, z3 + .5, z3 + .95, m=fab, b=.03)
cyl(-3.7, -1.08, z3, z3 + .42, .03, metal); cyl(-3.7, -1.08, z3, z3 + .03, .22, metal)
B(-1.03, -.55, .5, 2.1, z3, z3 + .55, m=slab)
for i, c in enumerate((blue, cream, fab, woodd, cream, blue)):
    B(-.95, -.65, .7 + i * .1, .78 + i * .1, z3 + .55, z3 + .85 - .04 * (i % 3), m=c, b=.004)
# glass balustrade
B(X0 + .1, X1 - .05, Y0 + .02, Y0 + .05, z3, z3 + .75, m=glass, b=0)
B(X0 + .1, X1 - .05, Y0 + .005, Y0 + .065, z3 + .75, z3 + .79)

# plants
def pot(x, y, zz, h, s):
    cyl(x, y, zz, zz + .26 * h, .12 * h, slab, .16 * h, bevel=.01)
    tree(x, y, zz + .12 * h, h, leaf2, bark, s, .6)
pot(-4.45, 2.1, z1, 1.5, 3); pot(.8, -1.2, z3, 1.2, 4); pot(1.05, .9, z1, 1.2, 5)
tree(-5.75, -3.0, z, 3.3, leaf, bark, 11, 1.5)
tree(5.55, 3.5, z, 3.0, leaf, bark, 12, 1.6)
tree(5.5, -3.5, z, 1.7, leaf2, bark, 13, 1.3)
tree(-3.2, -3.3, z, 1.5, leaf2, bark, 14, 1)
R = random.Random(5)
for i in range(9):
    tree(-2.1 + i * .36, -2.62, z - .12, .62 + .08 * R.random(), leaf if i % 2 else leaf2, bark, 30 + i, .45)
for i in range(6):
    tree(3.85 + i * .3, -2.55, z - .12, .62, leaf if i % 2 else leaf2, bark, 50 + i, .45)

studio(21, (.2, -.2, 1.85), '#E9EBEF', .62, .72).data.shift_y = -.012
render('homebase')
