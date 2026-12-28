"""WireCheck: three test lanes. Two let everything through, the third gate stops the planted fault."""
from studio import *

white = mat('white', '#F7F8FA', .5)
soft = mat('soft', '#E4E8F0', .6)
belt = mat('belt', '#39415A', .55)
seam = mat('seam', '#566080', .6)
steel = mat('steel', '#D3D9E4', .25, metal=1)
blue = mat('blue', '#2446C9', .3, coat=.5)
glow = mat('glow', '#7F9BFF', .4, emit=2.2)
orange = mat('orange', '#F0693A', .4, coat=.4)
oglow = mat('oglow', '#FF7A45', .4, emit=3)
glass = mat('glass', '#E8EEFF', .12, trans=.95, ior=1.25)
dark = mat('dark', '#16233F', .25, coat=.5)

prism(rrect(0, 0, 14.4, 10.2, .4), 0, .32, white, .05)
z = .32
lanes = (-3.1, 0, 3.1)
X0, X1 = -4.35, 4.5


def packet(x, y, zz, m, band, rz=0):
    """A transfer: a rounded block with a band and a seal."""
    p = [prism(rrect(0, 0, .92, .72, .1), 0, .44, m, .05), box(-.1, .1, -.366, .366, -.002, .452, band, .01),
         cyl(0, 0, .45, .475, .13, steel, bevel=.008)]
    for o in p:
        o.location = (x, y, zz)
        o.rotation_euler.z = rz


for k, y in enumerate(lanes):
    # conveyor
    for x in (-3.9, -1.6, 1.6, 4.0):
        for s in (-.62, .62):
            box(x - .06, x + .06, y + s - .06, y + s + .06, z, z + .55, steel, .01)
    prism(rrect((X0 + X1) / 2, y, X1 - X0, 1.36, .3), z + .5, z + .72, soft, .03)
    prism(rrect((X0 + X1) / 2, y, X1 - X0 - .2, 1.08, .24), z + .72, z + .76, belt, .01)
    boxes([(X0 + .4 + i * .42, X0 + .415 + i * .42, y - .53, y + .53, z + .76, z + .764) for i in range(20)], seam, 0)
    for s in (-.64, .64):
        box(X0 + .3, X1 - .3, y + s - .03, y + s + .03, z + .72, z + .86, white, .015)
    top = z + .764
    # scanner gate
    gx = .35
    hot = k == 0
    for s in (-.86, .86):
        prism(rrect(gx, y + s, 1.15, .2, .08), z, z + 2.15, white, .03)
    prism(rrect(gx, y, 1.15, 1.92, .1), z + 2.0, z + 2.3, white, .05)
    for s in (-.755, .755):
        box(gx - .42, gx + .42, y + s - .012, y + s + .012, z + 1.0, z + 1.9, oglow if hot else glow, .01)
    prism(rrect(gx, y, .7, 1.2, .08), z + 2.3, z + 2.36, dark, .01)
    prism(rrect(gx, y, .46, .3, .1), z + 2.36, z + 2.4, oglow if hot else glow, .01)
    cyl(gx + .4, y + .75, z + 2.3, z + 2.62, .02, steel)
    ball(gx + .4, y + .75, z + 2.7, .11, oglow if hot else glow)
    box(gx + .575, gx + .585, y - .3, y + .3, z + 2.08, z + 2.22, oglow if hot else glow, 0)
    # packets
    xs = (-3.55, -2.15, 1.75, 3.1) if not hot else (-3.55, -2.15)
    for i, x in enumerate(xs):
        packet(x, y, top, blue if (i + k) % 3 == 1 else white, steel if (i + k) % 3 == 1 else blue, .06 * (-1) ** i)
    if hot:
        packet(1.42, y, top, orange, white, .32)
        # raised barrier in front of the stopped transfer
        for s in (-.72, .72):
            box(2.25, 2.37, y + s - .06, y + s + .06, z + .72, z + 1.5, steel, .01)
        box(2.28, 2.34, y - .66, y + .66, z + 1.0, z + 1.42, glass, .01)
        box(2.27, 2.35, y - .7, y + .7, z + 1.4, z + 1.47, orange, .01)

# sending banks and one receiving account
for y in lanes:
    prism(rrect(-5.55, y, 1.7, 2.1, .1), z, z + .16, white, .02)
    box(-6.1, -5.05, y - .8, y + .8, z + .16, z + 1.55, soft, .02)
    for i in range(4):
        cyl(-4.93, y - .66 + i * .44, z + .16, z + 1.45, .085, white, bevel=.01)
    box(-6.25, -4.75, y - .92, y + .92, z + 1.45, z + 1.62, white, .02)
    v = [(-6.25, y - .92, z + 1.62), (-4.75, y - .92, z + 1.62), (-4.75, y + .92, z + 1.62), (-6.25, y + .92, z + 1.62), (-6.25, y, z + 2.15), (-4.75, y, z + 2.15)]
    mesh('ped', v, [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4), (0, 3, 2, 1)], white, .015)
    cyl(0, 0, 0, .03, .15, blue).matrix_world = __import__('mathutils').Matrix.Translation((-4.75, y, z + 1.8)) @ __import__('mathutils').Matrix.Rotation(math.pi / 2, 4, 'Y')
prism(rrect(5.75, 0, 1.75, 8.6, .2), z, z + .5, white, .04)
prism(rrect(5.75, 0, 1.35, 8.2, .14), z + .5, z + .54, soft, .01)
R = random.Random(4)
for i in range(9):
    y = -3.6 + i * .9
    for j in range(R.randint(2, 6) if abs(i - 4) < 5 else 1):
        cyl(5.75 + R.uniform(-.03, .03), y + R.uniform(-.03, .03), z + .54 + j * .15, z + .67 + j * .15, .33, blue if (j + i) % 4 == 0 else steel, bevel=.02)

studio(21, (.15, -.1, 1.0), '#304EC4', .72, .8, .55).data.shift_y = -.01
render('wirecheck')
