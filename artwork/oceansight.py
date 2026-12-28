from studio import *
import json
import numpy as np

white = mat('white', '#F5F7FA', .35, coat=.4)
blue = mat('blue', '#2446C9', .3, coat=.5)
orange = mat('orange', '#F0693A', .4, coat=.4)
steel = mat('steel', '#C9D0DA', .3, metal=1)
dark = mat('dark', '#16233F', .2, coat=.6)
wood = mat('wood', '#C49A6B', .6)
lamp = mat('lamp', '#FFF1C9', .4, emit=3)

A, B, TOP = 7.2, 5.0, 1.75
W = [(1.0, .35, .085, 1.35, .3), (.55, -.9, .06, 2.1, 1.7), (-.4, 1, .04, 3.3, 4.0), (1, .9, .026, 5.2, 2.2), (-1, .4, .016, 8.3, .7), (.3, 1, .010, 13., 3.1), (1, -.5, .007, 19., 5.1)]
def h(x, y):
    s = 0
    for dx, dy, a, k, p in W:
        n = math.hypot(dx, dy)
        q = np.sin((dx * x + dy * y) / n * k + p + .5 * np.sin(.6 * x - .8 * y + p))
        s = s + a * (2 * ((q + 1) / 2) ** 1.6 - .9)
    return s

# water block: displaced surface plus skirts
NX, NY = 460, 320
v = []
for j in range(NY + 1):
    y = -B + 2 * B * j / NY
    X = np.linspace(-A, A, NX + 1)
    v += [(float(a), y, TOP + float(b)) for a, b in zip(X, h(X, y))]
ix = lambda i, j: j * (NX + 1) + i
f = [(ix(i, j), ix(i + 1, j), ix(i + 1, j + 1), ix(i, j + 1)) for j in range(NY) for i in range(NX)]

def nodes(name, sides):
    m = mat(name, '#0B3C86', .06 if not sides else .16, coat=0 if not sides else .7, ior=1.38)
    nt = m.node_tree
    geo = nt.nodes.new('ShaderNodeNewGeometry')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    r = nt.nodes.new('ShaderNodeValToRGB')
    mp = nt.nodes.new('ShaderNodeMapRange')
    nt.links.new(geo.outputs['Position'], sep.inputs[0])
    nt.links.new(sep.outputs['Z'], mp.inputs['Value'])
    lo, hi = (.35, TOP + .1) if sides else (TOP - .2, TOP + .24)
    mp.inputs['From Min'].default_value, mp.inputs['From Max'].default_value = lo, hi
    nt.links.new(mp.outputs[0], r.inputs[0])
    e = r.color_ramp.elements
    if sides:
        e[0].color, e[1].color = lin('#071F55'), lin('#3F7FD6')
        x = e.new(.6); x.color = lin('#164BA6')
    else:
        e[0].color, e[1].color = lin('#0A3178'), lin('#3678C6')
        x = e.new(.55); x.color = lin('#15509F')
    p = nt.nodes['Principled BSDF']
    nt.links.new(r.outputs[0], p.inputs['Base Color'])
    if not sides:
        no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 9
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .12; bp.inputs['Distance'].default_value = .05
        nt.links.new(no.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], p.inputs['Normal'])
    else:
        nt.links.new(r.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = .12
    return m
mesh('sea', v, f, nodes('sea', False), smooth=True)
Z0 = .34
def skirt(P):
    n = len(P)
    mesh('skirt', [(x, y, Z0) for x, y, _ in P] + P, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], nodes('side', True))
skirt([v[ix(i, 0)] for i in range(NX + 1)])
skirt([v[ix(NX, j)] for j in range(NY + 1)])
skirt([v[ix(NX - i, NY)] for i in range(NX + 1)])
skirt([v[ix(0, NY - j)] for j in range(NY + 1)])
prism(rrect(0, 0, 2 * A + .5, 2 * B + .5, .2), 0, Z0, white, .04)

def place(objs, x, y, rz=0, rx=0, ry=0, dz=0, s=1):
    e = bpy.data.objects.new('e', None); S.collection.objects.link(e)
    for o in objs: o.parent = e
    e.location = (x, y, TOP + float(h(np.float64(x), y)) + dz); e.rotation_euler = (rx, ry, rz); e.scale = (s, s, s)
    return [o for o in objs if o.type == 'MESH']

def boat():
    n, k = 40, 12
    vv, ff = [], []
    for i in range(n + 1):
        t = i / n
        x = -1.25 + 2.7 * t
        w = .47 * (1 - max(0, (t - .42) / .58) ** 2.3) * (.86 + .14 * min(1, t / .25))
        top = .36 + .26 * t ** 2.4
        bot = -.24 + .3 * max(0, (t - .7) / .3) ** 2
        for j in range(k + 1):
            a = math.pi * j / k
            c, s_ = math.cos(a), math.sin(a)
            vv.append((x + .1 * t * (1 - s_), w * math.copysign(abs(c) ** .55, c), top - (top - bot) * s_ ** .75))
    for i in range(n):
        for j in range(k):
            a = i * (k + 1) + j
            ff.append((a, a + 1, a + k + 2, a + k + 1))
    ff.append(tuple(range(k + 1)))
    hull = mesh('hull', vv, ff, blue, smooth=True)
    so = hull.modifiers.new('s', 'SOLIDIFY'); so.thickness = .04
    P = [vv[i * (k + 1)] for i in range(n + 1)]; Q = [vv[i * (k + 1) + k] for i in range(n + 1)]
    deck = mesh('deck', [(x, y * .96, zz - .1) for x, y, zz in P + Q], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], wood)
    o = [hull, deck]
    o += [tube([(x, y, zz + .01) for x, y, zz in P + Q[::-1]], .028, white, 4, True)]
    o += [box(-.55, .35, -.29, .29, .28, .84, white, .04), box(-.62, .45, -.34, .34, .84, .9, white, .02),
          box(.32, .362, -.23, .23, .54, .78, dark, .01), box(-.42, .2, -.302, -.285, .54, .78, dark, .01), box(-.42, .2, .285, .302, .54, .78, dark, .01),
          cyl(-.15, 0, .9, 1.62, .018, steel), box(-.17, -.13, -.2, .2, 1.32, 1.35, steel, 0), cyl(.18, .12, .9, .98, .07, orange, .05),
          box(-1.08, -.72, -.2, .16, .28, .5, orange, .02), cyl(-.15, 0, 1.6, 1.68, .035, lamp)]
    return o
def buoy(m):
    o = [cyl(0, 0, -.16, .1, .3, m, .36, bevel=.03), cyl(0, 0, .1, .2, .36, white, .24, bevel=.02), cyl(0, 0, .2, .72, .15, m, .08), cyl(0, 0, .72, .76, .13, white), cyl(0, 0, .76, .88, .055, lamp, bevel=.01)]
    for a in range(4):
        c, s = math.cos(a * 1.571 + .4), math.sin(a * 1.571 + .4)
        o.append(tube([(.28 * c, .28 * s, .16), (.12 * c, .12 * s, .73)], .012, steel, 2))
    return o
def drum():
    o = [cyl(0, 0, -.42, .42, .25, white, bevel=.02)]
    o += [cyl(0, 0, k - .02, k + .02, .262, blue, bevel=.008) for k in (-.4, -.14, .14, .4)]
    return o
def crate():
    o = [box(-.28, .28, -.28, .28, -.24, .24, mat('w2', '#A67C50', .7), .01)]
    for k in (-.2, 0, .2):
        o += [box(-.31, .31, k - .075, k + .075, .24, .27, wood, .006), box(-.31, .31, -.31, -.28, k - .075, k + .075, wood, .006), box(.28, .31, -.31, .31, k - .075, k + .075, wood, .006)]
    return o
def bottle():
    return [cyl(0, 0, -.3, .16, .12, mat('pet', '#BFE0EC', .08, trans=.8, ior=1.2), bevel=.03), cyl(0, 0, .16, .27, .12, mat('pet2', '#BFE0EC', .08, trans=.8, ior=1.2), .045), cyl(0, 0, .27, .35, .055, orange, bevel=.01)]

D = {
    'vessel': place(boat(), -.7, .3, math.radians(-28), .05, -.05, -.02, 1.65),
    'buoy': place(buoy(orange), 4.2, 1.9, 0, .1, .09, 0, 1.25),
    'buoy ': place(buoy(white), -4.7, -2.2, 0, -.1, -.08, 0, 1.15),
    'drum': place(drum(), 2.9, -2.8, .5, 1.45, 0, .06, 1.15),
    'crate': place(crate(), 1.5, 3.7, .5, .2, .16, .06, 1.1),
    'bottle': place(bottle(), 5.6, -1.4, 1.0, 1.4, 0, .05, 1.2),
}
studio(20.4, (.3, -.3, .95), '#0C2C6B', .7, .8, .6)
json.dump({k.strip() + ('2' if k.endswith(' ') else ''): screen_box(o) for k, o in D.items()}, open('./boxes.json', 'w'))
render('oceansight')
