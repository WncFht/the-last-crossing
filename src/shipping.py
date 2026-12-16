"""A little shipping in the backlight. Distinct silhouettes keep the scale
changes legible without repeating the design of the large boat."""

from layout import *
from water import glitter, lantern_path
from shore import glow


def mooring(x, y, d, h, c):
    for i in range(31):
        xx = G(x, 0.23 * d)
        yy = y + abs(G(0, h * 0.37))
        wid = U(0.05, 0.22) * h
        dash(
            xx,
            yy,
            d * U(0.19, 0.89),
            G(0, wid * 0.43),
            wid,
            var(c),
            U(0.32, 0.91),
            choice([BRIGHT, SPLIT, HOG]),
            p=[0.18, 1, 0.48],
            b=G(0, wid * 0.41),
        )
    for i in range(16):
        xx = G(x, 0.26 * d)
        yy = y + U(0, h)
        col = choice(["bd8677", "598194", "fa9f56"])
        glitter(xx, yy, U(0.032, 0.41) * d, U(0.018, 0.083) * h, col, opacity=U(0.21, 0.63))


def sampan(x, y, size, drift, ink):
    """A small punt, a person with a bamboo pole and a wicker shelter."""

    def T(p):
        return (x + p[0] * size * drift, y + p[1] * size)

    def draw(points, w, c, pr=None, br=BRIGHT, a=0.94, b=0):
        mark([T(p) for p in points], size * w, c, a, br, pr, smooth=b)

    mooring(x, y, 99 * size, 25 * size, ink)
    for q in [(-25, -34, 2.4), (-27, -28, 7.2), (-29, -22, 3.2)]:
        for j in range(9):
            xx, yy = T((G(q[0], 5), -q[1] * U(0.56, 1.31)))
            dash(xx, yy, U(8, 19) * size, U(-1, 1), size * U(1.2, 3.7), ink, U(0.29, 0.63), SPLIT)
    draw(
        [(-62, -12), (-46, -5), (-23, -2), (14, -2), (44, -4), (64, -13)],
        7,
        ink,
        [0.27, 0.86, 1.3, 1.3, 0.84, 0.14],
        FILBERT,
        b=3,
    )
    draw([(-53, -8), (-19, -10), (29, -9), (56, -10)], 4.8, ink, [0.63, 1.1, 1, 0.19])
    draw(
        [(-61, -13), (-43, -10), (-2, -8), (42, -10), (63, -13)],
        1.6,
        "fc9253",
        [0.22, 0.86, 0.9, 1, 0.2],
        KNIFE,
        b=3,
    )
    draw(
        [(5, -9), (7, -15), (11, -20), (19, -21), (31, -20), (38, -16), (40, -10)],
        4.5,
        ink,
        br=FILBERT,
        b=2,
    )
    draw([(10, -14), (29, -16), (38, -13)], 8.3, ink)
    draw([(8, -17), (15, -22), (28, -22), (37, -18)], 2.2, "724357", br=BRIGHT)
    for xx in [10, 14, 25, 32]:
        draw([(xx, -20), (xx + 1, -15), (xx + 3, -10)], 1.24, "a56450", br=HOG, a=0.64)
    draw([(33, -19), (37, -14), (38, -10)], 1.64, "ffc276", br=LINER)
    draw([(39, -27), (40, -9)], 1.24, ink, br=LINER)
    draw([(36, -26), (44, -26)], 1.03, ink)
    glow(*T((44, -21)), 3.9 * size, 0.83)
    lantern_path(*T((44, 2)), 45 * size, 3.6 * size, 0.64)
    # A push towards the last light: planted feet, hips behind the shoulders.
    draw(
        [(-34, -10), (-31, -18), (-25, -24), (-23, -15), (-18, -8)],
        3.74,
        ink,
        [0.59, 1, 1.23, 0.91, 0.57],
        LINER,
    )
    draw([(-27, -19), (-26, -27), (-22, -34)], 6.4, ink, [1.46, 1.07, 0.9], FILBERT)
    draw([(-24, -35), (-21, -39)], 4.7, ink, br=LINER)
    draw([(-29, -39), (-22, -43), (-14, -40)], 3.1, ink, [0.23, 1.19, 0.22], LINER)
    draw([(-28, -39), (-16, -40)], 1.8, ink)
    draw([(-25, -31), (-19, -26), (-13, -28)], 2.6, ink, [1.24, 1, 0.42], LINER)
    draw([(-25, -32), (-25, -26), (-29, -24)], 2.6, ink, [1.24, 1, 0.42], LINER)
    draw([(-19, -38), (-21, -35), (-21, -31)], 1.36, "ffab4e", br=KNIFE)
    draw([(-66, 5), (-30, -22), (-9, -32), (6, -42)], 1.5, ink, [0.74, 1, 0.77, 0.44], LINER, b=3)
    draw([(-70, 5), (-57, 5), (-52, 4)], 1.03, "ff9d3f", br=KNIFE)
    for i in range(17):
        xx, yy = T((G(42, 27), G(2, 3)))
        dash(
            xx,
            yy,
            U(3, 18) * size,
            G(0, 0.4),
            U(0.8, 2.4) * size,
            choice(["ae9688", "fce0a8", "5998af"]),
            U(0.43, 0.93),
            KNIFE,
        )


def lugger(x, y, k, direction, light, haze):
    ink = mix("201e36", "bc6255", haze)
    bright = mix(light, "ffb448", 0.47)

    def T(p):
        return (x + p[0] * k * direction, y + p[1] * k)

    def L(points, w, c, a=0.95, br=BRIGHT, p=None, e=None, b=0):
        mark([T(q) for q in points], k * w, c, a, br, p, e, smooth=b)

    mooring(x, y, 114 * k, 38 * k, ink)
    for i in range(42):
        xx, yy = T((G(-7, 10), U(9, 93)))
        dash(
            xx,
            yy,
            k * U(6, 41),
            G(0, 1.2),
            U(1.3, 6) * k,
            var(choice([ink, light])),
            U(0.27, 0.71),
            choice([BRIGHT, FILBERT, HOG]),
            b=G(0, 0.97),
        )
    for j in range(27):
        xx, yy = T((G(19, 4), U(5, 67)))
        dash(
            xx,
            yy,
            k * U(6, 27),
            G(0, 1.2),
            U(0.8, 4) * k,
            var(ink),
            U(0.17, 0.63),
            choice([KNIFE, SPLIT]),
        )
    L(
        [(-61, -13), (-38, -4), (1, -3), (36, -5), (64, -18)],
        10,
        ink,
        p=[0.41, 0.85, 1, 0.92, 0.23],
        b=2,
    )
    L([(-53, -13), (-25, -11), (27, -12), (57, -16)], 7, ink, p=[0.79, 1, 1, 0.29], b=2)
    L([(-61, -14), (-6, -10), (40, -14), (70, -21)], 1.7, bright, 0.91, KNIFE, b=2)
    L([(-56, -15), (-52, -18), (-34, -20), (-21, -16)], 6, ink, p=[0.24, 1, 1, 0.22])
    L([(-13, -11), (-9, -157)], 2.71, ink, 0.96, LINER, [1, 0.48])
    L([(28, -16), (34, -94)], 2.12, ink, 0.97, LINER, [1, 0.47])
    for a, b in [
        ((-9, -148), (-52, -14)),
        ((-10, -136), (48, -18)),
        ((33, -89), (66, -20)),
        ((33, -86), (-6, -28)),
    ]:
        L([a, b], 0.84, ink, 0.71, LINER)
    for P, Q, m, col in [
        (
            [(-11, -146), (-24, -136), (-35, -123), (-42, -108), (-45, -89), (-45, -67), (-38, -45)],
            [(-6, -118), (-3, -105), (0, -91), (3, -78), (6, -65), (8, -50), (9, -34)],
            1,
            light,
        ),
        (
            [(34, -91), (22, -81), (15, -68), (13, -56), (14, -43), (19, -30)],
            [(34, -78), (37, -68), (40, -59), (42, -48), (44, -39), (46, -28)],
            0.7,
            mix(light, "f98737", 0.31),
        ),
    ]:
        for i in range(len(P) - 1):
            # Slender slivers of the glowing side are visible even in silhouette.
            for j in range(6):
                t = j / 5
                p = interp(P[i], P[i + 1], t)
                q = interp(Q[i], Q[i + 1], t)
                u = off(interp(p, q, 0.54), 2, -1)
                L(
                    [p, u, q],
                    4.4 * m,
                    var(mix(col, ink, 0.23 + 0.49 * t), 4),
                    0.96,
                    BRIGHT,
                    [1, 1.2, 0.9],
                    mix(col, bright, 0.12),
                )
        for p, q in zip(P, Q):
            L([p, q], 1.44 * m, ink, 0.87, LINER)
        L(P, 1.81 * m, ink, 0.87, LINER, b=2)
        L(Q, 1.32 * m, bright, 0.92, KNIFE, b=2)
    L(
        [(-8, -155), (-14, -157), (-22, -156), (-38, -152)],
        3.4,
        "ac3a2b",
        0.92,
        FILBERT,
        [1, 1, 0.6, 0.09],
        b=2,
    )
    L([(-13, -11), (-7, -145)], 2.48, ink, 0.81, LINER, [1, 0.47])
    L([(-48, -18), (-39, -25), (-23, -25), (-18, -18)], 3.2, ink, 0.98, LINER, b=2)
    L([(-33, -14), (-30, -24)], 1.6, ink)
    L([(-44, -24), (-31, -24), (-18, -24)], 1.67, bright)
    for x0 in [7, 17, 31]:
        L([(x0, -12), (x0 - 1, -22), (x0 + G(0, 1), -26)], 3.87, ink, br=LINER, p=[0.82, 1, 0.68])
    glow(*T((-28, -19)), 3.31 * k, 0.86)
    lantern_path(*T((-28, 3)), 58 * k, 3 * k, 0.65)
    for i in range(24):
        xx, yy = T((G(19, 40), G(1, 3)))
        dash(
            xx,
            yy,
            k * U(4, 19),
            G(0, 0.81),
            k * U(0.8, 2.9),
            choice(["eca467", "91a3a3", "e6c18a"]),
            U(0.47, 0.97),
            KNIFE,
        )


def far_vessel(x, y, h, ink, lit, side=1):
    c = var(ink, 3, 4)
    thin = 0.023 * h
    for i in range(13):
        dash(
            G(x, 0.092 * h),
            y + abs(G(0, 0.22 * h)),
            U(0.11, 0.44) * h,
            G(0, 0.4),
            U(0.023, 0.11) * h,
            var(c),
            U(0.27, 0.65),
            SPLIT,
        )
    mark(
        [
            (x - h * 0.47, y - h * 0.1),
            (x - h * 0.25, y),
            (x + h * 0.25, y),
            (x + h * 0.48, y - h * 0.13),
        ],
        0.1 * h,
        c,
        0.98,
        FILBERT,
        [0.22, 1, 1, 0.24],
        smooth=2,
    )
    mark([(x, y), (x + side * h * 0.05, y - h)], thin, c, 0.94, LINER, [1, 0.54])
    p = [
        (x + side * h * 0.031, y - h * 0.9),
        (x + side * h * 0.31, y - 0.28 * h),
        (x - side * h * 0.14, y - 0.22 * h),
    ]
    block(p, lambda X, Y: mix(c, lit, 0.24 + 0.54 * side * (X - x) / (0.31 * h)), 0.08 * h, br=BRIGHT)
    mark([p[0], p[1]], thin, lit, 0.95, LINER)
    line(x - h * 0.31, y - 0.11 * h, x + h * 0.28, y - 0.08 * h, 0.04 * h, c)
    dash(x, y + h * 0.04, 0.78 * h, 0.31, 0.022 * h, lit, 0.83, KNIFE)


def traffic():
    stage(
        "Other crossings",
        "A sail in half-light and the silhouette of a poleman carry the eye between the two shores.",
        65341,
    )
    far_vessel(411, 723, 45, "ae5542", "ffbe58", -1)
    far_vessel(382, 719, 19, "cd7d4a", "ffaf4f", 1)
    far_vessel(567, 713, 28, "ca7144", "f5a26d", 1)
    lugger(299, 773, 0.88, 1, "ab6956", 0.25)
    sampan(122, 821, 0.85, 1, "131f31")
