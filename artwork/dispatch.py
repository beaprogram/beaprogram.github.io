from studio import *

R = random.Random(21)
white = mat('white', '#F8F7F4', .65)
slab = mat('slab', '#FBFAF8', .6)
ground = mat('ground', '#ECEDEE', .8)
road = mat('road', '#CDD1D8', .85)
mark = mat('mark', '#F7F8FA', .7)
blue = mat('blue', '#2446C9', .32, coat=.5, emit=.12)
wire = mat('wire', '#6E86E6', .5, emit=.15)
water = mat('water', '#A9BCD2', .08, coat=1)
leaf = mat('leaf', '#7C9A69', .7)
leaf2 = mat('leaf2', '#93AE7D', .7)
bark = mat('bark', '#7B6552', .8)
hill = mat('hill', '#CBD6BB', .9)
metal = mat('metal', '#F1F3F6', .4)
darkg = mat('darkg', '#2B2F38', .25, coat=.5)

# plinth 16 x 11, harbour along the +x edge
PX, PY, z = 8.0, 5.5, .45
prism(rrect(0, 0, 2 * PX, 2 * PY, .3), 0, .3, slab, .04)
SH = 5.15  # shoreline
box(-PX + .15, SH, -PY + .15, PY - .15, .3, z, ground, .02)
# water surface with faint ripples
v, f, nx, ny = [], [], 60, 200
for j in range(ny + 1):
    for i in range(nx + 1):
        x, y = SH - .05 + (PX - .15 - SH + .05) * i / nx, -PY + .15 + (2 * PY - .3) * j / ny
        v.append((x, y, .385 + .012 * math.sin(5 * x + 3 * y) + .008 * math.sin(9 * y - 4 * x)))
for j in range(ny):
    for i in range(nx):
        a = j * (nx + 1) + i
        f.append((a, a + 1, a + nx + 2, a + nx + 1))
mesh('sea', v, f, water, smooth=True)

# streets
xs = [-7.85, -5.9, -3.9, -1.9, .1, 2.1, 4.1, SH]
ys = [-5.35, -3.7, -2.0, -.3, 1.4, 3.1, 4.7, 5.35]
W = .46
rx, ry = xs[1:-1], ys[1:-1]
boxes([(x - W / 2, x + W / 2, -PY + .15, PY - .15, z, z + .012) for x in rx] + [(-PX + .15, SH, y - W / 2, y + W / 2, z, z + .0121) for y in ry], road, 0)
dash = []
for x in rx:
    y = -5.2
    while y < 5.2:
        if min(abs(y + .1 - q) for q in ry) > .42: dash.append((x - .012, x + .012, y, y + .17, z + .012, z + .016))
        y += .34
for y in ry:
    x = -7.7
    while x < SH - .2:
        if min(abs(x + .1 - q) for q in rx) > .42: dash.append((x, x + .17, y - .012, y + .012, z + .012, z + .016))
        x += .34
for x in rx:            # crossings
    for y in ry:
        for k in range(5):
            o = -.17 + k * .085
            dash.append((x + o - .018, x + o + .018, y - W / 2 - .13, y - W / 2 - .03, z + .012, z + .016))
            dash.append((x + W / 2 + .03, x + W / 2 + .13, y + o - .018, y + o + .018, z + .012, z + .016))
boxes(dash, mark, 0)

# route along the street centres
pts = [(-5.9, -4.6), (-5.9, -2.0), (-1.9, -2.0), (-1.9, -.3), (2.1, -.3), (2.1, 3.1), (3.4, 3.1)]
ribbon(rounded(pts, .2, 10), .17, z + .012, z + .075, blue)
def near(cx, cy):       # is a lot on the camera side of the route?
    best = 9
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        for k in range(13):
            px, py = ax + (bx - ax) * k / 12, ay + (by - ay) * k / 12
            dx, dy = cx - px, py - cy
            if dx > -.6 and dy > -.6 and abs(dx - dy) < 2.0: best = min(best, max(dx, dy))
    return best

core, plates, roofs, trees = [], [], [], []
def tower(x0, x1, y0, y1, h):
    n = max(2, round(h / .2)); s = h / n
    core.append((x0 + .035, x1 - .035, y0 + .035, y1 - .035, z, z + h))
    for i in range(n + 1):
        plates.append((x0, x1, y0, y1, z + i * s - (.0 if i == 0 else .035), z + i * s + .03))
    m = max(2, round((x1 - x0) / .16))
    for i in range(m + 1):
        x = x0 + .02 + (x1 - x0 - .04) * i / m
        plates.append((x - .012, x + .012, y0 + .005, y0 + .04, z, z + h))
    m = max(2, round((y1 - y0) / .16))
    for i in range(m + 1):
        y = y0 + .02 + (y1 - y0 - .04) * i / m
        plates.append((x1 - .04, x1 - .005, y - .012, y + .012, z, z + h))
    if x1 - x0 > .4: roofs.append((x0 + .12, x0 + .12 + .3 * (x1 - x0), y1 - .12 - .3 * (y1 - y0), y1 - .12, z + h, z + h + .12))

for i in range(len(xs) - 1):
    for j in range(len(ys) - 1):
        x0, x1 = xs[i] + (W / 2 + .1 if i else .12), xs[i + 1] - (W / 2 + .1 if i < len(xs) - 2 else .14)
        y0, y1 = ys[j] + (W / 2 + .1 if j else .1), ys[j + 1] - (W / 2 + .1 if j < len(ys) - 2 else .1)
        if x1 - x0 < .3 or y1 - y0 < .25: continue
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        if cx < -3.9 and cy > 1.4: continue              # citadel hill
        if (i, j) in {(3, 4), (1, 0)}:                    # parks
            box(x0, x1, y0, y1, z, z + .04, hill, .02)
            for _ in range(7): trees.append((R.uniform(x0 + .15, x1 - .15), R.uniform(y0 + .15, y1 - .15), R.uniform(.5, .75)))
            continue
        box(x0 - .05, x1 + .05, y0 - .05, y1 + .05, z, z + .025, slab, .008)
        d = near(cx, cy)
        cap = .36 if d < 1.3 else .75 if d < 2.6 else 1.3
        if cx > 0 and cy > 1.5: cap = max(cap, 1.0)
        if -4 < cx < 2 and cy > 1.3: cap = 2.3
        sx = [(x0, x1)] if x1 - x0 < .9 else [(x0, cx - .06), (cx + .06, x1)]
        sy = [(y0, y1)] if y1 - y0 < .8 else [(y0, cy - .06), (cy + .06, y1)]
        for a, b in sx:
            for c, e in sy:
                if R.random() < .1:
                    trees.append(((a + b) / 2, (c + e) / 2, .6)); continue
                g = R.uniform(0, .08)
                tower(a + g, b - g * .5, c + g * .6, e - g, cap * R.uniform(.45, 1))
boxes(core, mat('core', '#C6CBD4', .35), 0)
boxes(plates, white, 0)
boxes(roofs, white, .01)
for i, (x, y, h) in enumerate(trees): tree(x, y, z, h, leaf if i % 2 else leaf2, bark, i, .45)
for i in range(15): tree(4.72, -4.9 + i * .68, z, .46, leaf if i % 3 else leaf2, bark, 90 + i, .35)

# hill with a star-shaped fort
hx, hy = -5.9, 3.35
def star(r, k, n=8): return [(hx + (r if i % 2 else r * k) * 1.05 * math.cos(math.pi * i / n * 1 + .2), hy + (r if i % 2 else r * k) * .98 * math.sin(math.pi * i / n + .2)) for i in range(2 * n)]
for r, a, b in ((1.78, 0, .16), (1.6, .16, .32), (1.42, .32, .48)):
    prism([(hx + r * 1.03 * math.cos(6.28319 * i / 72), hy + r * .98 * math.sin(6.28319 * i / 72)) for i in range(72)], z + a, z + b, hill, .05)
prism(star(1.18, .74), z + .48, z + .7, white, .02)
prism(star(.98, .74), z + .7, z + .71, ground)
box(hx - .42, hx + .42, hy - .16, hy + .16, z + .7, z + 1.0, white)
box(hx - .1, hx + .1, hy - .1, hy + .1, z + 1.0, z + 1.35, white)
cyl(hx, hy, z + 1.35, z + 1.55, .09, blue, .0)
for i in range(9):
    a = i * .7
    tree(hx + 1.6 * math.cos(a), hy + 1.5 * math.sin(a), z + .12, .5, leaf if i % 2 else leaf2, bark, 130 + i, .4)

# piers and a suspension bridge over the harbour
for y in (-4.6, -3.6, .6):
    box(SH - .1, SH + 1.25, y - .13, y + .13, .37, z + .02, slab, .01)
    boxes([(SH + .3 + k * .4, SH + .36 + k * .4, y - .16, y + .16, .3, z - .02) for k in range(3)], white, 0)
by, bz = -1.15, z + .42
box(3.95, PX - .1, by - .17, by + .17, bz, bz + .06, white, .008)
box(3.95, PX - .1, by - .12, by + .12, bz + .06, bz + .065, road, 0)
for k in range(5): box(4.2 + k * .17, 4.26 + k * .17, by - .12, by + .12, z, bz, white, 0)
T = (5.6, 7.35)
for x in T:
    for s in (-.19, .19): box(x - .035, x + .035, by + s - .03, by + s + .03, .3, bz + 1.0, white, .006)
    for h in (.35, .95): box(x - .03, x + .03, by - .19, by + .19, bz + h, bz + h + .06, white, 0)
def cab(x):
    if x < T[0]: u = (x - 4.4) / (T[0] - 4.4); return bz + .06 + .94 * u * u
    if x > T[1]: u = (x - T[1]) / 1.2; return bz + 1 - .8 * u
    u = (x - T[0]) / (T[1] - T[0]) * 2 - 1; return bz + .16 + .84 * u * u
for s in (-.19, .19):
    X = [4.4 + (7.88 - 4.4) * i / 80 for i in range(81)]
    tube([(x, by + s, cab(x)) for x in X], .013, metal, 2)
    for x in X[2::3]: tube([(x, by + s, bz + .05), (x, by + s, cab(x))], .0045, metal, 1)

# spatial index: quadtree wires, finer around the destination
q = []
def quad(x0, x1, y0, y1, d):
    q.append((x0, x1, y0, y1))
    if d and x0 <= 3.4 <= x1 and y0 <= 3.1 <= y1:
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        for a, b in ((x0, mx), (mx, x1)):
            for c, e in ((y0, my), (my, y1)): quad(a, b, c, e, d - 1)
quad(-PX + .15, PX - .15, -PY + .15, PY - .15, 5)
# pins
def pin(x, y, m, h=.72, r=.3):
    cyl(x, y, z + .02, z + .09, .2, slab, bevel=.01)
    cyl(x, y, z + .09, z + h, .012, m, r * .93, n=48)
    ball(x, y, z + h + r * .36, r, m)
pin(-5.9, -4.6, blue); pin(3.4, 3.1, blue, .95, .36)

# delivery van
vx, vy = .35, -.3
box(vx - .27, vx + .17, vy - .125, vy + .125, z + .13, z + .43, slab, .025)
box(vx + .15, vx + .34, vy - .12, vy + .12, z + .13, z + .32, blue, .03)
box(vx + .19, vx + .3, vy - .124, vy + .124, z + .25, z + .33, darkg, .015)
box(vx - .2, vx + .1, vy - .128, vy - .12, z + .22, z + .29, blue, 0)
for a in (-.15, .22):
    for s in (-.115, .115):
        o = cyl(0, 0, -.025, .025, .062, darkg, n=24); o.rotation_euler.x = math.pi / 2; o.location = (vx + a, vy + s, z + .14)

studio(21.6, (.25, -.25, .55), '#E9EBEF', .6, .72).data.shift_y = -.022
import json
seen, L = set(), []
for x0, x1, y0, y1 in q:
    for a in ((x0, y0, x1, y0), (x0, y1, x1, y1), (x0, y0, x0, y1), (x1, y0, x1, y1)):
        k = tuple(round(t, 3) for t in a)
        if k not in seen: seen.add(k); L.append(proj((a[0], a[1], z)) + proj((a[2], a[3], z)))
json.dump(L, open('./quad.json', 'w'))
render('dispatch')
