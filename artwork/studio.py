"""Shared studio: one camera angle, one light rig, one set of helpers for all four artworks."""
import bpy, math, random, sys
from mathutils import Vector

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene


def lin(h):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1,)


def mat(name, color, rough=.6, metal=0, trans=0, ior=1.45, emit=0, coat=0, sss=0, alpha=1):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    c = lin(color)
    i = b.inputs
    i['Base Color'].default_value = c
    i['Roughness'].default_value = rough
    i['Metallic'].default_value = metal
    i['Transmission Weight'].default_value = trans
    i['IOR'].default_value = ior
    i['Coat Weight'].default_value = coat
    i['Alpha'].default_value = alpha
    if sss:
        i['Subsurface Weight'].default_value = sss
        i['Subsurface Scale'].default_value = .1
    if emit:
        i['Emission Color'].default_value = c
        i['Emission Strength'].default_value = emit
    return m


def mesh(name, v, f, m, bevel=0, seg=3, smooth=False):
    me = bpy.data.meshes.new(name)
    me.from_pydata(v, [], f)
    me.update()
    o = bpy.data.objects.new(name, me)
    S.collection.objects.link(o)
    me.materials.append(m)
    if bevel:
        b = o.modifiers.new('b', 'BEVEL')
        b.width = bevel
        b.segments = seg
        b.limit_method = 'ANGLE'
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    return o


BF = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]


def boxv(x0, x1, y0, y1, z0, z1):
    return [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]


def box(x0, x1, y0, y1, z0, z1, m, bevel=.015):
    return mesh('box', boxv(x0, x1, y0, y1, z0, z1), BF, m, bevel)


def boxes(lst, m, bevel=.01):
    v, f = [], []
    for b in lst:
        n = len(v)
        v += boxv(*b)
        f += [tuple(n + i for i in q) for q in BF]
    return mesh('boxes', v, f, m, bevel, 2)


def prism(pts, z0, z1, m, bevel=0, seg=3):
    n = len(pts)
    v = [(x, y, z0) for x, y in pts] + [(x, y, z1) for x, y in pts]
    f = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    return mesh('prism', v, f, m, bevel, seg)


def rrect(cx, cy, w, h, r, n=10):
    p = []
    for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for i in range(n + 1):
            t = math.radians(a + 90 * i / n)
            p.append((cx + sx * (w / 2 - r) + r * math.cos(t), cy + sy * (h / 2 - r) + r * math.sin(t)))
    return p


def cyl(x, y, z0, z1, r, m, r2=None, n=40, bevel=0):
    r2 = r if r2 is None else r2
    v = [(x + r * math.cos(6.28319 * i / n), y + r * math.sin(6.28319 * i / n), z0) for i in range(n)]
    v += [(x + r2 * math.cos(6.28319 * i / n), y + r2 * math.sin(6.28319 * i / n), z1) for i in range(n)]
    f = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    o = mesh('cyl', v, f, m, bevel)
    for p in list(o.data.polygons)[2:]:
        p.use_smooth = True
    return o


def ball(x, y, z, r, m, sz=1):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=r, location=(x, y, z))
    o = bpy.context.object
    o.scale.z = sz
    o.data.materials.append(m)
    bpy.ops.object.shade_smooth()
    return o


def tube(pts, r, m, res=6, cyclic=False):
    c = bpy.data.curves.new('t', 'CURVE')
    c.dimensions = '3D'
    c.bevel_depth = r
    c.bevel_resolution = res
    c.use_fill_caps = True
    s = c.splines.new('POLY')
    s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts):
        p.co = (*q, 1)
    s.use_cyclic_u = cyclic
    o = bpy.data.objects.new('t', c)
    S.collection.objects.link(o)
    c.materials.append(m)
    return o


def rounded(pts, r, n=8):
    """Round the corners of a 2D polyline."""
    out = [pts[0]]
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        A, B, C = (Vector(p) for p in (a, b, c))
        p, q = B + (A - B).normalized() * r, B + (C - B).normalized() * r
        for i in range(n + 1):
            t = i / n
            out.append(tuple(p * (1 - t) ** 2 + B * 2 * t * (1 - t) + q * t * t))
    return out + [pts[-1]]


def ribbon(pts, w, z0, z1, m, bevel=.01):
    L, R = [], []
    for i, p in enumerate(pts):
        a, b = Vector(pts[max(i - 1, 0)]), Vector(pts[min(i + 1, len(pts) - 1)])
        d = (b - a).normalized()
        n = Vector((-d.y, d.x)) * w / 2
        L.append(tuple(Vector(p) + n))
        R.append(tuple(Vector(p) - n))
    N = len(pts)
    v = [(x, y, z) for z in (z0, z1) for side in (L, R) for x, y in side]
    f = []
    for i in range(N - 1):
        l0, r0, l1, r1 = i, N + i, 2 * N + i, 3 * N + i
        f += [(l1, r1, r1 + 1, l1 + 1), (l0, l0 + 1, r0 + 1, r0), (l0, l1, l1 + 1, l0 + 1), (r0, r0 + 1, r1 + 1, r1)]
    f += [(0, N, 3 * N, 2 * N), (N - 1, 3 * N - 1, 4 * N - 1, 2 * N - 1)]
    return mesh('ribbon', v, f, m, 0)


def tree(x, y, z, h, leaf, bark, seed=0, dens=1.0):
    R = random.Random(seed)
    tube([(x, y, z), (x + .02 * h, y, z + .3 * h), (x, y + .015 * h, z + .62 * h)], .022 * h, bark, 3)
    cl = [(x, y, z + .72 * h, .27 * h)]
    for i in range(6):
        a = i * 1.047 + R.random()
        cx, cy, cz = x + .19 * h * math.cos(a), y + .19 * h * math.sin(a), z + (.52 + .28 * R.random()) * h
        cl.append((cx, cy, cz, .17 * h))
        tube([(x, y, z + .38 * h), (cx, cy, cz)], .008 * h, bark, 2)
    v, f = [], []
    for cx, cy, cz, r in cl:
        for _ in range(int(520 * dens * (r / (.17 * h)) ** 1.6)):
            d = Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized() * r * (.55 + .5 * R.random())
            c = Vector((cx, cy, cz)) + d
            u = Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1) * .5)).normalized()
            w = u.cross(d.normalized() + Vector((.01, .3 * R.random(), .3))).normalized()
            s = .03 * h * (.7 + .6 * R.random())
            n = len(v)
            v += [tuple(c - u * s), tuple(c + w * s * .45), tuple(c + u * s), tuple(c - w * s * .45)]
            f.append((n, n + 1, n + 2, n + 3))
    return mesh('leaves', v, f, leaf)


def area(loc, size, power, color=(1, 1, 1), target=(0, 0, 0)):
    l = bpy.data.lights.new('a', 'AREA')
    l.shape = 'DISK'
    l.size = size
    l.energy = power
    l.color = color
    o = bpy.data.objects.new('a', l)
    S.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()


def studio(width, target, floor, env=.55, key=1.0, floor_rough=.75):
    """Same lens, same 35 degree isometric angle, same key from upper left. `width` = scene units across the frame."""
    k = width / 10
    T = Vector(target)
    box(-80 * k, 80 * k, -80 * k, 80 * k, -1, 0, mat('floor', floor, floor_rough), 0)
    cam = bpy.data.cameras.new('c')
    cam.lens = 100
    cam.clip_end = 1000
    co = bpy.data.objects.new('c', cam)
    S.collection.objects.link(co)
    e = math.radians(35)
    d = Vector((math.cos(e) * .7071, -math.cos(e) * .7071, math.sin(e)))
    co.location = T + d * width * 100 / 36
    co.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    S.camera = co
    area(T + Vector((-7, -8, 13)) * k, 4.5 * k, 2600 * k * k * key, (1, .975, .94), T)
    area(T + Vector((9, 5, 7)) * k, 7 * k, 420 * k * k * key, (.86, .92, 1), T)
    w = bpy.data.worlds.new('w')
    S.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (.93, .96, 1, 1)
    w.node_tree.nodes['Background'].inputs[1].default_value = env
    return co


def render(name, exposure=0):
    final = 'final' in sys.argv
    S.render.engine = 'CYCLES'
    S.cycles.device = 'CPU'
    S.cycles.samples = 96 if final else 24
    S.cycles.use_adaptive_sampling = True
    S.cycles.adaptive_threshold = .015
    S.cycles.use_denoising = True
    S.cycles.denoiser = 'OPENIMAGEDENOISE'
    S.cycles.max_bounces = 14
    S.cycles.transmission_bounces = 14
    S.cycles.caustics_refractive = False
    S.cycles.caustics_reflective = False
    S.cycles.sample_clamp_indirect = 6
    S.render.resolution_x, S.render.resolution_y = (1600, 1000) if final else (800, 500)
    S.view_settings.view_transform = 'Khronos PBR Neutral'
    S.view_settings.exposure = exposure
    S.render.image_settings.file_format = 'PNG'
    S.render.filepath = f'./{name}{"" if final else "_p"}.png'
    bpy.ops.render.render(write_still=True)


def proj(p):
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update()
    q = wv(S, S.camera, Vector(p))
    return [round(q.x * 1600, 1), round((1 - q.y) * 1000, 1)]


def screen_box(o, pad=.006):
    """Projected bounding box in 0..1 frame coordinates, top-left origin."""
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update()
    objs = o if isinstance(o, list) else [o]
    P = [wv(S, S.camera, q.matrix_world @ v.co) for q in objs for v in q.data.vertices]
    xs, ys = [p.x for p in P], [1 - p.y for p in P]
    return [round(t, 4) for t in (min(xs) - pad, min(ys) - pad * 1.6, max(xs) + pad, max(ys) + pad * 1.6)]
