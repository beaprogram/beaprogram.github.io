"""Agent Platform: a reasoning core, a loop of at most five steps, and three tools."""
from studio import *
from mathutils import Matrix

white = mat('white', '#F5F7FB', .45)
soft = mat('soft', '#DCE2EE', .55)
glass = mat('glass', '#E6EDFF', .16, trans=.96, ior=1.22)
lens = mat('lens', '#DDE8FF', .04, trans=1, ior=1.35)
steel = mat('steel', '#D3D9E4', .22, metal=1)
blue = mat('blue', '#2446C9', .3, coat=.5)
light = mat('light', '#8FA9FF', .4, emit=2.6)
core = mat('core', '#5F82FF', .4, emit=4.5)
dim = mat('dim', '#5A6FB8', .5)
dark = mat('dark', '#16233F', .25, coat=.5)
ink = mat('ink', '#A9B4CC', .6)

prism(rrect(0, 0, 14.6, 10.6, .5), 0, .34, white, .05)
z = .34

# loop track with five steps around the core
cx, cy, r = 0, 0, 2.75
cyl(cx, cy, z, z + .1, 3.25, soft, n=140, bevel=.02)
C = lambda rad, h: [(cx + rad * math.cos(i * math.pi / 90), cy + rad * math.sin(i * math.pi / 90), h) for i in range(180)]
tube(C(r, z + .16), .075, steel, 5, True)
for i in range(5):
    a = math.radians(-45 + 72 * i)
    x, y = cx + r * math.cos(a), cy + r * math.sin(a)
    on = i in (0, 1, 4)
    cyl(x, y, z + .1, z + .3, .42, white, bevel=.03)
    cyl(x, y, z + .3, z + .36, .29, light if on else dim, bevel=.01)

# glass core
prism(rrect(cx, cy, 2.5, 2.5, .4), z + .1, z + .42, blue, .05)
prism(rrect(cx, cy, 2.1, 2.1, .42), z + .42, z + 2.5, glass, .12, 5)
ball(cx, cy, z + 1.46, .52, core)
for t in (0, 60, 120):
    o = tube([(.8 * math.cos(i * math.pi / 45), .8 * math.sin(i * math.pi / 45), 0) for i in range(90)], .018, steel, 3, True)
    o.matrix_world = Matrix.Translation((cx, cy, z + 1.46)) @ Matrix.Rotation(math.radians(t), 4, 'Z') @ Matrix.Rotation(math.radians(62), 4, 'X')
prism(rrect(cx, cy, 1.5, 1.5, .3), z + 2.5, z + 2.56, white, .02)


def tile(x, y, w, h):
    prism(rrect(x, y, w, h, .3), z, z + .24, white, .04)
    prism(rrect(x, y, w - .3, h - .3, .2), z + .24, z + .27, soft, .01)
    return z + .27


def wire(pts):
    p = rounded(pts, .35, 10)
    ribbon(p, .24, z, z + .05, blue)
    ribbon(p, .06, z + .05, z + .065, light)


wire([(-2.0, -2.3), (-4.4, -2.3)])
wire([(2.7, 1.2), (4.7, 1.2)])
wire([(.6, -2.9), (.6, -3.5), (3.9, -3.5)])
wire([(-1.0, 3.1), (-1.0, 3.9), (-4.4, 3.9)])

# tool 1: search over documents
t = tile(-5.15, -2.6, 3.2, 3.6)
for i in range(7):
    o = prism(rrect(0, 0, 1.7, 2.2, .08), 0, .07, white if i % 3 else blue, .012)
    o.location = (-5.3 + .03 * i, -2.45, t + i * .085)
    o.rotation_euler.z = math.radians((-1) ** i * (2 + i % 3))
h = t + 7 * .085
for i, w in enumerate((1.1, 1.3, .9, 1.25, .7)):
    box(-5.85, -5.85 + w, -1.75 - i * .3, -1.67 - i * .3, h, h + .012, blue if i == 0 else ink, 0)
M = Matrix.Translation((-4.75, -2.95, h + .42)) @ Matrix.Rotation(math.radians(-35), 4, 'Z')
for o in (tube([(.62 * math.cos(i * math.pi / 40), .62 * math.sin(i * math.pi / 40), 0) for i in range(80)], .085, steel, 5, True), cyl(0, 0, -.03, .03, .6, lens, n=80), tube([(.7, 0, 0), (1.05, 0, 0)], .05, steel, 4), tube([(1.0, 0, 0), (1.75, 0, 0)], .11, blue, 5)):
    o.matrix_world = M

# tool 2: current time
t = tile(5.3, 1.4, 3.0, 3.2)
M = Matrix.Translation((5.25, 1.75, t + 1.22)) @ Matrix.Rotation(math.radians(45), 4, 'Z') @ Matrix.Rotation(math.radians(68), 4, 'X')
face = [cyl(0, 0, -.2, .12, 1.12, blue, n=90, bevel=.04), cyl(0, 0, .12, .15, .98, white, n=90)]
for i in range(12):
    a = i * math.pi / 6
    b = box(-.02, .02, .74, .88, .15, .165, dark if i % 3 == 0 else ink, 0)
    b.data.transform(Matrix.Rotation(a, 4, 'Z'))
    face.append(b)
for a, l, w in ((-55, .5, .04), (58, .74, .028)):
    b = box(-w, w, -.08, l, .17, .19, dark if w > .03 else blue, 0)
    b.data.transform(Matrix.Rotation(math.radians(a), 4, 'Z'))
    face.append(b)
face.append(cyl(0, 0, .15, .22, .06, steel))
for o in face:
    o.matrix_world = M
box(4.6, 5.9, 1.55, 2.2, t, t + .22, white, .04)

# tool 3: calculator
t = tile(5.2, -3.3, 3.0, 3.0)
c = [prism(rrect(0, 0, 1.75, 2.35, .18), 0, .28, blue, .05), prism(rrect(0, .78, 1.42, .48, .07), .28, .3, dark, .005)]
for i in range(4):
    for j in range(4):
        c.append(prism(rrect(-.54 + i * .36, .27 - j * .36, .27, .27, .07), .28, .37, light if (i, j) == (3, 3) else (steel if i == 3 else white), .015))
for i in range(3):
    c.append(box(.28 + i * .14, .36 + i * .14, .68, .88, .3, .305, light, 0))
for o in c:
    o.matrix_world = Matrix.Translation((5.2, -3.3, t + .04)) @ Matrix.Rotation(math.radians(8), 4, 'Z') @ Matrix.Rotation(math.radians(5), 4, 'X')

# session memory: stacked drives
t = tile(-5.1, 3.4, 2.8, 2.7)
for i in range(4):
    cyl(-5.1, 3.4, t + i * .36, t + .3 + i * .36, .82, white if i % 2 else soft, n=80, bevel=.04)
    if i < 3:
        cyl(-5.1, 3.4, t + .3 + i * .36, t + .36 + i * .36, .76, light if i == 1 else blue, n=80)

studio(21.4, (.05, -.05, .95), '#152F86', .72, .8, .6).data.shift_y = -.022
render('agent')
