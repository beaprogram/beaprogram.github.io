from studio import *

glass = mat('glass', '#EEF2FF', .26, trans=.93, ior=1.3)
clear = mat('clear', '#F6F9FF', .1, trans=1, ior=1.4)
blue = mat('blue', '#1B38B8', .28, metal=.35, coat=.6)
silver = mat('silver', '#DDE2EC', .22, metal=1)
gold = mat('gold', '#E9D9B4', .24, metal=1)
white = mat('white', '#F7F9FF', .4)
line = mat('line', '#9DB2FF', .35, emit=.35)
dark = mat('dark', '#0E1F7A', .3, coat=.5)

W, H, T = 4.3, 2.7, .09
G = 1.0
Z = [.55 + G * i for i in range(4)]
R = .26


def card(z, m, t=T):
    return prism(rrect(0, 0, W, H, R, 14), z, z + t, m, .022, 4)


# 0: solid base card with fine traces
card(Z[0], blue)
top = Z[0] + T
for i in range(7):
    y = -1.02 + i * .17
    x1 = -.2 + (i % 3) * .5
    p = rounded([(-1.85, y), (x1, y), (x1 + .4, y + .4), (1.85, y + .4)], .08)
    tube([(a, b, top + .004) for a, b in p], .0085, line, 2)
    cyl(1.85, y + .4, top, top + .02, .032, silver, n=24)
    cyl(-1.85, y, top, top + .02, .032, silver, n=24)

# 1: frosted, metallic stripe
card(Z[1], glass)
prism(rrect(0, .72, W - .02, .46, .01), Z[1] + T, Z[1] + T + .018, dark, .004)
prism(rrect(-.55, -.25, 2.5, .34, .05), Z[1] + T, Z[1] + T + .018, white, .005)

# 2: frosted decision matrix
card(Z[2], glass)
for i in range(13):
    for j in range(7):
        x, y = -1.68 + i * .28, -.84 + j * .28
        on = (i, j) in {(1, 0), (2, 0), (3, 1), (4, 0), (6, 0), (7, 1), (9, 0), (11, 1), (12, 3), (12, 5)}
        cyl(x, y, Z[2] + T, Z[2] + T + (.12 if on else .025), .07 if on else .042, white if on else silver, n=28, bevel=.008)

# 3: top glass card with chip
card(Z[3], glass)
t = Z[3] + T
cx, cy = -1.25, .28
prism(rrect(cx, cy, .82, .64, .1), t, t + .022, gold, .008)
groove = mat('g', '#7D6C48', .45, metal=1)
for a, b, w, h in ((-.2, 0, .016, .6), (.2, 0, .016, .6), (-.3, .1, .2, .016), (-.3, -.1, .2, .016), (.3, .1, .2, .016), (.3, -.1, .2, .016), (0, .16, .4, .016), (0, -.16, .4, .016)):
    box(cx + a - w / 2, cx + a + w / 2, cy + b - h / 2, cy + b + h / 2, t + .021, t + .0245, groove, 0)
for i, w in enumerate((.62, .62, .62, .62)):
    prism(rrect(-1.4 + i * .86, -.42, w, .1, .05), t, t + .02, white, .005)
prism(rrect(-1.05, -.82, 1.32, .08, .04), t, t + .02, white, .005)
prism(rrect(1.45, .82, .62, .3, .15), t, t + .022, silver, .008)

# exploded-view guide rods
for x in (-W / 2 + .2, W / 2 - .2):
    for y in (-H / 2 + .2, H / 2 - .2):
        cyl(x, y, .0, Z[3] + T + .16, .011, silver, n=16)
        for z in Z:
            cyl(x, y, z + T, z + T + .03, .042, silver, n=24, bevel=.006)

studio(10.2, (0, 0, 1.86), '#304EC4', .75, .85, .55)
render('decisionrail')
