"""HFX Connect: community services around a visitor, with a search radius drawn on the ground."""
from studio import *

white = mat('white', '#F8F7F4', .6)
slab = mat('slab', '#FBFAF8', .6)
ground = mat('ground', '#ECEDEE', .8)
path = mat('path', '#D9DCE2', .85)
hill = mat('hill', '#C5D2B3', .95)
blue = mat('blue', '#2446C9', .32, coat=.5, emit=.08)
ring = mat('ring', '#2446C9', .4, emit=.25)
tint = mat('tint', '#D3DBF6', .8)
grey = mat('grey', '#AEB5C2', .4, coat=.3)
wood = mat('wood', '#C9A67C', .6)
glass = mat('glass', '#CFE0F0', .06, trans=.9, ior=1.2)
win = mat('win', '#8FA3C4', .15, coat=.6)
warm = mat('warm', '#FFE3B0', .5, emit=1.6)
cream = mat('cream', '#EDE7DB', .9)
leaf = mat('leaf', '#86A472', .7)
leaf2 = mat('leaf2', '#9DB987', .7)
bark = mat('bark', '#7B6552', .8)
metal = mat('metal', '#3A3D44', .4, metal=.7)


def disc(r, a, b, m, bev=.02, n=160):
    return cyl(0, 0, a, b, r, m, n=n, bevel=bev)


disc(7.7, 0, .34, slab, .05)
disc(7.45, .34, .4, ground, .01)
z = .4
# area inside the search radius
disc(4.75, z, z + .012, tint, 0)
for r, w in ((1.7, .02), (3.2, .02), (4.75, .055)):
    tube([(r * math.cos(i * math.pi / 90), r * math.sin(i * math.pi / 90), z + .02) for i in range(180)], w, ring, 3, True)
# paths
for a in (35, 100, 160, 215, 275, 335):
    t = math.radians(a)
    ribbon([(1.0 * math.cos(t), 1.0 * math.sin(t)), (7.1 * math.cos(t), 7.1 * math.sin(t))], .42, z, z + .016, path)
disc(1.05, z, z + .05, slab, .02)


def at(objs, a, r, rz=0):
    """Place a building at polar position a, r, turned by rz degrees."""
    t = math.radians(a)
    e = bpy.data.objects.new('e', None)
    S.collection.objects.link(e)
    for o in objs:
        o.parent = e
    e.location = (r * math.cos(t), r * math.sin(t), z)
    e.rotation_euler.z = math.radians(rz)
    return r * math.cos(t), r * math.sin(t)


def windows(x0, x1, y, z0, z1, n, m=win):
    w = (x1 - x0) / n
    return [box(x0 + i * w + .07, x0 + (i + 1) * w - .07, y - .02, y + .03, z0, z1, m, .008) for i in range(n)]


def side(x, y0, y1, z0, z1, n, m=win):
    w = (y1 - y0) / n
    return [box(x - .03, x + .02, y0 + i * w + .07, y0 + (i + 1) * w - .07, z0, z1, m, .008) for i in range(n)]


def library():
    o = [box(-1.35, 1.35, -.85, .95, 0, .14, slab), box(-1.2, 1.2, -.6, .85, .14, 1.35, white), box(-1.35, 1.35, -.82, .95, 1.35, 1.5, slab, .02)]
    o += [cyl(-1.12 + i * .448, -.72, .14, 1.35, .075, slab) for i in range(6)]
    o += windows(-1.1, 1.1, -.61, .3, 1.2, 5) + side(1.2, -.5, .75, .35, 1.15, 3)
    o += [box(-1.1, 1.1, -1.0, -.85, 0, .07, slab)]
    # a stack of books on the roof
    for i, (m, a) in enumerate(((blue, .1), (cream, -.12), (white, .2), (blue, -.05))):
        b = box(-.5, .5, -.34, .34, 1.5 + i * .15, 1.63 + i * .15, m, .02)
        b.rotation_euler.z = a
        o.append(b)
    return o


def clinic():
    o = [box(-1.0, 1.0, -.8, .8, 0, 1.7, white, .03), box(-1.08, 1.08, -.88, .88, 1.7, 1.8, slab, .02), box(1.0, 1.75, -.8, .5, 0, .95, white, .03), box(.98, 1.83, -.88, .58, .95, 1.03, slab, .02)]
    o += windows(-.9, .9, -.81, 1.05, 1.5, 4) + windows(-.9, -.1, -.81, .3, .8, 2) + side(1.75, -.65, .35, .3, .75, 2)
    o += [box(.15, .75, -.84, -.79, 0, .8, glass), box(.05, .85, -1.15, -.8, .82, .88, blue, .01)]
    o += [box(-.38, .38, -.13, .13, 1.8, 1.92, blue, .02), box(-.13, .13, -.38, .38, 1.8, 1.921, blue, .02)]
    return o


def hall():
    o = [box(-1.1, 1.1, -.75, .75, 0, 1.0, white, .02)]
    v = [(-1.25, -.92, .97), (1.25, -.92, .97), (1.25, .92, .97), (-1.25, .92, .97), (-1.25, 0, 1.85), (1.25, 0, 1.85)]
    o.append(mesh('roof', v, [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4), (0, 3, 2, 1)], blue, .015))
    o += windows(-1.0, -.25, -.76, .3, .78, 2, warm) + windows(.25, 1.0, -.76, .3, .78, 2, warm) + [box(-.2, .2, -.8, -.74, 0, .72, wood, .01)] + side(1.1, -.6, .6, .3, .75, 3, warm)
    return o


def market():
    o = [box(-1.0, 1.0, -.25, .7, 0, 1.05, white, .02), box(-1.08, 1.08, -.33, .78, 1.05, 1.13, slab, .02)]
    n = 10
    for i in range(n):
        x0 = -1.0 + i * 2 / n
        v = [(x0, -.26, 1.0), (x0 + 2 / n, -.26, 1.0), (x0 + 2 / n, -1.0, .72), (x0, -1.0, .72)]
        o.append(mesh('aw', v + [(a, b, c - .035) for a, b, c in v], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], blue if i % 2 else white))
    for x in (-.95, .95):
        o.append(cyl(x, -.95, 0, .72, .02, metal))
    for i in range(4):
        o += [box(-.86 + i * .45, -.48 + i * .45, -.82, -.5, 0, .3, wood, .01), box(-.83 + i * .45, -.51 + i * .45, -.79, -.53, .29, .33, (leaf, mat('o%d' % i, '#E88A55', .6), leaf2, cream)[i], .02)]
    return o


def house():
    o = [box(-.7, .7, -.6, .6, 0, .95, white, .02)]
    v = [(-.82, -.74, .92), (.82, -.74, .92), (.82, .74, .92), (-.82, .74, .92), (-.82, 0, 1.6), (.82, 0, 1.6)]
    o.append(mesh('roof', v, [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4), (0, 3, 2, 1)], slab, .015))
    o += windows(-.6, -.05, -.61, .35, .72, 1) + [box(.15, .45, -.64, -.59, 0, .62, wood, .01)] + side(.7, -.45, .45, .35, .72, 2) + [box(-.5, -.3, .1, .3, 1.2, 1.75, white, .01)]
    return o


def lighthouse():
    o = [cyl(0, 0, 0, .16, .75, slab, .7), cyl(0, 0, .16, 2.1, .44, white, .28), cyl(0, 0, .75, 1.15, .391, blue, .357), cyl(0, 0, 2.1, 2.17, .4, slab), cyl(0, 0, 2.17, 2.5, .2, warm), cyl(0, 0, 2.5, 2.78, .27, blue, .03)]
    return o


def pin(x, y, h, m, r=.27):
    cyl(x, y, z + h, z + h + .72 * r / .27, .012, m, r * .93, n=48)
    ball(x, y, z + h + .72 * r / .27 + r * .36, r, m)


P = [(library(), 128, 3.35, 0, 2.35, blue), (clinic(), 48, 3.25, 0, 2.15, blue), (market(), 236, 3.0, 0, 1.35, blue), (hall(), 345, 3.05, 0, 2.05, blue),
     (house(), 78, 6.1, 0, 1.95, grey), (house(), 190, 6.15, 0, 1.95, grey), (lighthouse(), 20, 6.35, 0, 2.95, grey), (house(), 300, 6.1, 0, 1.95, grey)]
for o, a, r, rz, h, m in P:
    x, y = at(o, a, r, rz)
    pin(x, y, h, m, .3 if m is blue else .22)
# the visitor
pin(0, 0, .06, blue, .5)

R = random.Random(8)
T = [(150, 5.9), (165, 5.5), (110, 6.2), (60, 5.4), (2, 5.8), (340, 6.3), (310, 5.7), (258, 5.9), (245, 6.4), (215, 5.7), (175, 3.4), (185, 2.7), (85, 3.1), (275, 3.6), (290, 4.2), (205, 4.2), (140, 6.6), (35, 5.6), (325, 6.5), (225, 5.0)]
for i, (a, r) in enumerate(T):
    t = math.radians(a)
    x, y = r * math.cos(t), r * math.sin(t)
    cyl(x, y, z, z + .02, .32, hill)
    tree(x, y, z, R.uniform(.85, 1.35), leaf if i % 2 else leaf2, bark, i, .5)

studio(20.4, (0, 0, .8), '#E9EBEF', .6, .72).data.shift_y = 0
render('hfxconnect')
