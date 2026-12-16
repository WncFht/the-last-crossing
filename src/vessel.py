"""The timber hull, spars, deck furniture, clothing and rigging of the junk.
In the mixed pigments a very dark violet is used where the eye sees black."""

from layout import *
from shore import glow

TAR = "100f1d"
PITCH = "241325"
WOOD = "47212b"
RED = "a5291d"
EDGE = "ffa53c"
LIGHT = "ffd471"


def cord(a, b, w=1, c="171322", sag=3, alpha=0.95, end=None, fray=0.22):
    """A catenary, softened slightly as the rigger runs out of paint."""
    pts = []
    press = []
    for i in range(8):
        t = i / 7
        p = interp(a, b, t)
        bend = 4 * t * (1 - t)
        pts.append(off(p, G(0, fray) * bend, G(0, fray) * bend + sag * bend))
        press.append(1 + G(0, 0.084))
    mark(pts, w, c, alpha, LINER, press, end, smooth=2)


def timber(a, b, w, base=PITCH, light="ab552d", k=0.92, knots=0):
    """Lengthwise scrape, dark return and a much thinner highlight."""
    sl = direction(a, b) + pi / 2
    if cos(sl) > 0.1 or (abs(cos(sl)) < 0.1 and sin(sl) > 0):
        sl += pi
    d = dist(a, b)
    mark([a, interp(a, b, 0.43), b], w, base, 0.99, BRIGHT, [1, 1, k], wet=0.02)
    mark(
        [point(a, sl + pi, 0.22 * w), point(b, sl + pi, w * 0.24 * k)],
        w * 0.51,
        mix(base, TAR, 0.74),
        0.98,
        FILBERT,
        [1, 0.83, k],
    )
    mark(
        [point(a, sl, w * 0.22), point(b, sl, w * 0.246 * k)],
        w * 0.33,
        mix(base, light, 0.5),
        0.96,
        HOG,
        [1, 1, k],
    )
    mark(
        [point(a, sl, w * 0.43), point(b, sl, w * 0.46 * k)],
        w * 0.13,
        light,
        0.91,
        KNIFE,
        [0.7, 1, 0.51 * k],
    )
    if w < 4:
        return
    for i in range(min(34, int(d / 23 + 1))):
        t = U(0.02, 0.96)
        u = min(1, t + U(0.02, 0.29))
        m = U(-0.44, 0.41) * lerp(1, k, t)
        f = point(interp(a, b, t), sl, w * m)
        g = point(interp(a, b, u), sl, w * (m + G(0, 0.036)))
        mark(
            [f, g],
            U(0.04, 0.15) * w,
            var(mix(base, light, U(0, 0.71)), 5),
            U(0.31, 0.86),
            choice([KNIFE, SPLIT, HOG]),
            [0.26, 1, 0.11],
        )
    for j in range(knots):
        t = (j + 1) / (knots + 1)
        whipping(interp(a, b, t), direction(a, b), w * lerp(1, k, t), ri(2, 4))


def whipping(p, angle, w, n=4):
    for i in range(n):
        u = point(p, angle, (i - (n - 1) * 0.5) * w * 0.176)
        a = point(u, angle + 1.48, 0.54 * w)
        b = point(u, angle - 1.66, 0.54 * w)
        mark([a, b], w * 0.27, "211522", 0.98, LINER)
        mark([a, b], w * 0.11, "96613c", 0.92, HOG, [0.3, 1, 0.5])
        mark([a, interp(a, b, 0.31)], w * 0.09, "e79c49", 0.94, KNIFE)


def ring(x, y, r, c, w, aspect=1, angle=0, a=1, span=(0, 2 * pi), br=LINER):
    pts = []
    for i in range(18):
        t = lerp(span[0], span[1], i / 17)
        q = point((x, y), angle, r * cos(t))
        pts.append(point(q, angle + pi / 2, r * aspect * sin(t)))
    mark(pts, w, c, a, br, [U(0.78, 1.23) for i in pts], wet=0.017)


def post(x, y, h, d, side=-1):
    timber((x, y), (x + side * 0.058 * h, y - h), d, "221625", "a1583b", 0.98)
    dash(x + side * 0.058 * h, y - h, d * 1.2, -0.51, d * 0.39, "61402f", 1, BRIGHT)
    dash(x + side * 0.058 * h, y - h - d * 0.14, d * 0.95, -0.42, d * 0.21, "eda53f", 1, KNIFE)


def far_deck():
    stage(
        "Masts and sheer",
        "Lean the masts into the wind and establish the shape of the far rail. The first stays disappear behind the sails.",
        9880,
    )
    # The side further from the viewer, glimpsed through the shrouds.
    rear = [
        (659, 771),
        (729, 783),
        (798, 791),
        (879, 793),
        (1010, 789),
        (1108, 778),
        (1200, 758),
        (1282, 739),
    ]
    block(rear + [(1259, 803), (1176, 828), (926, 864), (793, 844), (704, 805)], "28192a", 11)
    mark(rear, 7.3, "171525", 1, BRIGHT, [0.66, 1, 1, 1, 1, 0.92, 1, 0.91], smooth=3)
    mark(
        [off(p, 0, -3) for p in rear],
        1.83,
        "e87d30",
        0.94,
        KNIFE,
        [0.34, 0.88, 0.96, 0.37, 1, 0.42, 0.88, 0.26],
        smooth=2,
    )
    for i in range(54):
        x = U(700, 1265)
        yy = piece(rear, x) + U(6, 22)
        dash(
            x,
            yy,
            U(12, 73),
            1 - (x - 919) * 0.009,
            U(1.6, 9),
            choice(["090f1f", "69332d", "341e2c", "48242b"]),
            U(0.46, 0.85),
            BRIGHT,
        )
    for x in [719, 772, 808, 878, 958, 1001, 1025, 1106, 1188, 1263]:
        y = piece(rear, x)
        post(x, y + 6, U(9, 19), U(3.6, 6.1))
    # The rudder and the far steering sweep.
    timber((1250, 762), (1338, 847), 11, "23182a", "be6d36", 0.68, 1)
    mark([(1296, 812), (1323, 839), (1331, 860)], 14, "19162b", 0.99, FILBERT, [0.32, 0.94, 1.24])
    mark([(1301, 818), (1326, 849), (1329, 865)], 4, "68403b", 0.95, HOG)
    timber((1205, 771), (1385, 713), 5.1, WOOD, "c67844", 0.74, 1)
    # A short overhanging aftercastle.
    block([(1196, 758), (1260, 740), (1309, 735), (1275, 808), (1206, 819)], PITCH, 7, 1, BRIGHT, -0.31)
    mark([(1187, 765), (1237, 749), (1267, 741), (1309, 735)], 7.5, TAR, 1, BRIGHT)
    mark([(1187, 761), (1237, 746), (1267, 738), (1309, 732)], 2.27, "d77232", 0.96, KNIFE)
    # Supporting timber and the two masts.
    for (top, foot), d in [(MAST, 14.3), (FMAST, 10.6)]:
        timber(foot, top, d, "351a20", "d07c38", 0.51, 5)
        u = direction(top, foot)
        whipping(point(top, u, 19), u, d * 0.59, 5)
        whipping(point(top, u, 35), u, d * 0.59, 3)
        a = point(top, u, -3)
        daub(*a, d * 0.64, "1b101e", 1, LINER)
        daub(*off(a, -1.2, -2.1), d * 0.23, "e17524", 1, KNIFE)
    # Ropes in shade behind the cloth.
    for p, q, w, s in [
        ((878, 146), (1284, 749), 1.82, 14),
        ((879, 156), (1241, 779), 1.36, 21),
        ((877, 151), (714, 792), 1.58, 15),
        ((875, 154), (665, 363), 1.44, 21),
        ((671, 363), (947, 811), 1.01, 15),
        ((673, 386), (758, 813), 1.94, 6),
        ((672, 377), (617, 748), 1.56, 8),
        ((671, 372), (722, 796), 1.58, 6),
        ((900, 279), (1063, 797), 1.26, 16),
        ((933, 539), (999, 820), 1.79, 11),
        ((675, 391), (790, 803), 0.66, 27),
        ((693, 466), (820, 809), 1.34, 11),
    ]:
        cord(p, q, w, "271524", s, 0.91, "111526")
    for p, q, w in [
        ((908, 554), (967, 810), 1.9),
        ((906, 559), (982, 819), 1.2),
        ((853, 407), (832, 808), 1.01),
        ((665, 371), (658, 764), 1.06),
    ]:
        cord(p, q, w, "31202b", 18, 0.61)
    # Low deck boxes, barrels and a rolled awning.
    for x, y, w, h in [
        (785, 812, 61, 19),
        (830, 813, 38, 24),
        (885, 817, 42, 19),
        (928, 821, 57, 33),
        (986, 813, 43, 20),
        (1014, 811, 42, 24),
    ]:
        block(
            [(x - w * 0.54, y - h), (x + w * 0.4, y - h - 2), (x + w * 0.48, y), (x - w * 0.47, y + 5)],
            "241929",
            5,
        )
        dash(x - 0.13 * w, y - h, w * 1.01, -2, 3.43, "0b1221", 0.98, BRIGHT, end="82452e")
        dash(x - 0.16 * w, y - h - 2, w * 0.88, -2, 1.3, "bb834a", 0.96, KNIFE)
        dash(x - 0.42 * w, y - 0.46 * h, 2, h * 0.83, 3, "6a3833", 0.94, HOG)
        for j in range(7):
            dash(
                G(x, w * 0.26),
                G(y - h * 0.43, h * 0.23),
                U(3, w * 0.4),
                -1,
                U(2, 5),
                choice(["371f28", "181628", "2c1822", "7d3c29"]),
                0.66,
                SPLIT,
            )
    for x, y, s in [(731, 786, 1), (759, 788, 0.74), (1001, 786, 1.23)]:
        for i in range(5):
            dash(
                x,
                y - 3 * i,
                U(35, 49) * s,
                G(0, 2),
                5.7 * s,
                ["211726", "3c2430", "634032", "92553a", "c2753e"][i],
                0.93,
                BRIGHT,
                p=[0.6, 1, 0.73],
                b=3,
            )
        for p in [x - 14 * s, x + 11 * s]:
            line(p, y - 13, p + 1, y + 4, 2.6, "2f2026", 0.92, LINER)
            line(p - 1, y - 13, p, y - 8, 0.83, "ffad55", 0.99, LINER)


def hull_point(x, t):
    a = piece(SHEER, x)
    b = piece(KEEL, x)
    return (x, lerp(a, b, t))


def planks(x0, x1, t, w, c, a=0.98, br=BRIGHT, end=None, shake=0.23, press=None):
    # Follow the rising bow and stern. Hues and pressure vary along each strake.
    n = max(2, int((x1 - x0) / 21))
    pts = []
    p = []
    for i in range(n + 1):
        x = lerp(x0, x1, i / n)
        pts.append(off(hull_point(x, t), 0, G(0, shake)))
        p.append(U(0.86, 1.06))
    mark(pts, w, c, a, br, p if press is None else press, end, wet=0.04, smooth=2 if n < 8 else 0)


def hull():
    stage(
        "Lacquer and timber",
        "Strakes follow the turn of the hull. Broken strokes of scarlet and turquoise interrupt the very dark timbers.",
        27178,
    )
    # The actual volume is bound by two hand-drawn curves.
    block(SHEER + KEEL[-2:0:-1], TAR, 8.1, 0.99, BRIGHT, angle=-0.02, grain=2.1)
    mark(KEEL, 10.4, "0c1020", 1, FILBERT, [0.37, 0.71, 1, 1, 1, 0.71, 0.58], smooth=3)
    # Three successively darker runs of planking, with cool reflected sky.
    for i in range(34):
        t = (i + 0.7) / 35
        c = ramp(
            [
                (0, "392126"),
                (0.21, "181627"),
                (0.4, "181727"),
                (0.6, "102534"),
                (0.79, "071729"),
                (1, "0a0e1c"),
            ],
            t,
        )
        e = tint(c, G(1, 3), G(-3, 3))
        planks(690 + 54 * t, 1293 - 65 * t, t, 7.1, var(c, 2.4, 3), 0.93, BRIGHT, e, 0.8)
    for i in range(202):
        t = random()
        x = U(706 + 43 * t, 1219 - 52 * t)
        length = min(U(13, 141), 1290 - 55 * t - x)
        col = choice(["244259", "17101d", "321925", "083f48", "182234", "172c40", "0a0e1c", "142738"])
        planks(
            x,
            x + length,
            t,
            U(1.1, 8.8),
            var(col, 5, 4),
            U(0.31, 0.85),
            choice([DRY, BRIGHT, HOG, SPLIT, FILBERT]),
            var(col),
            0.66,
            [0.24, 1, 0.33],
        )
    # Broad band of chipped blue-green paint, catching light off the waves.
    for x, X, t, n, c, e in [
        (718, 887, 0.68, 12, "4a3a40", "0b4247"),
        (794, 985, 0.66, 17, "0d424d", "122437"),
        (850, 1072, 0.65, 9, "155356", "063d47"),
        (1008, 1251, 0.62, 12, "123143", "195565"),
        (878, 1202, 0.84, 8, "061021", "0c1a29"),
        (823, 1132, 0.76, 7, "0a1c2b", "1c394d"),
    ]:
        planks(x, X, t, n, c, 0.79, SPLIT, e, 0.63, [0.14, 1, 0.88, 0.41])
    for t, w, c in [
        (0.24, 4, "140f1d"),
        (0.37, 8, "090e1d"),
        (0.51, 3.2, "0a0f1a"),
        (0.72, 3, "091522"),
        (0.86, 2.6, "111121"),
    ]:
        planks(696 + t * 46, 1292 - t * 80, t, w, c, 0.89, BRIGHT, shake=0.43)
    for j in range(82):
        t = choice([0.27, 0.52, 0.735, 0.86]) + G(0, 0.015)
        x = U(728, 1213 - 39 * t)
        col = choice(["45516a", "257379", "194458", "274f57", "965338", "3d3440"])
        planks(
            x,
            x + U(7, 73),
            t,
            U(0.58, 2.45),
            var(col),
            U(0.29, 0.79),
            choice([HOG, KNIFE, DRY]),
            shake=0.27,
            press=[0.12, 1, 0.37],
        )
    # Upper scarlet strake and narrow brass strip.
    planks(675, 1302, 0.176, 15.6, "3d111e", 1, BRIGHT, "331123", 0.53, [0.18, 0.94, 1, 1, 0.42])
    planks(688, 1296, 0.177, 10.4, "b3311b", 0.95, BRIGHT, "6c1820", 0.56, [0.27, 1, 0.89, 1, 0.73])
    planks(692, 1284, 0.128, 3.2, "fb6822", 0.91, HOG, "841826", 0.57)
    for i in range(91):
        x = U(687, 1251)
        t = G(0.181, 0.042)
        l = U(5, 60)
        c = choice(["e64814", "eb651c", "91131a", "3b1525", "b2231d", "6d1b28", "351724"])
        planks(
            x,
            x + l,
            t,
            U(0.84, 4.23),
            var(c),
            U(0.37, 0.93),
            choice([KNIFE, HOG, BRIGHT, DRY]),
            shake=0.4,
            press=[0.21, 1, 0.49],
        )
    planks(684, 1298, 0.048, 7.2, "190f1f", 1, BRIGHT, "0d1122", 0.38)
    planks(707, 1285, 0.29, 2.4, "a45e30", 0.87, BRIGHT, "6d3e32", 0.51)
    for i in range(34):
        x = U(684, 1272)
        planks(
            x,
            x + U(3, 36),
            G(0.264, 0.015),
            U(1, 3.5),
            var(choice(["c1772f", "ff9c31", "f6b555"])),
            U(0.48, 0.93),
            choice([KNIFE, HOG]),
            shake=0.37,
            press=[0.25, 1, 0.34],
        )
    # The deeply coloured curved bow and the stern padding return around the hull.
    for path, d, c in [
        ([(663, 770), (692, 803), (725, 839), (772, 871), (808, 885)], 11, "341a23"),
        ([(663, 769), (680, 792), (716, 826), (750, 854), (780, 872)], 6, "cf4116"),
        ([(670, 773), (698, 805), (738, 841), (757, 857)], 2.9, "ff8522"),
        ([(690, 788), (730, 805), (801, 818)], 7, "7e1d24"),
        ([(706, 790), (720, 807), (748, 823), (790, 851)], 8, "291625"),
        ([(741, 803), (763, 827), (783, 841), (809, 848)], 4, "16414a"),
        ([(755, 861), (805, 876), (898, 890), (967, 892)], 6, "a82917"),
        ([(800, 883), (876, 892), (934, 893)], 2.8, "e04d1c"),
        ([(1034, 889), (1142, 880), (1204, 869), (1269, 825)], 4, "68202a"),
        ([(1237, 836), (1255, 815), (1271, 793), (1278, 757)], 25, "231221"),
        ([(1258, 842), (1290, 790), (1305, 746)], 12, "180f1f"),
        ([(1258, 835), (1288, 781), (1296, 751)], 5, "942627"),
        ([(1268, 819), (1280, 794), (1297, 752)], 1.94, "db6b2c"),
    ]:
        mark(path, d, c, 0.95, BRIGHT, [0.41, 1, 1, 0.6], smooth=3)
    # A small stylised eye. Three separate pulls of the brush, within the wood.
    mark(
        [(711, 803), (733, 817), (751, 831), (777, 834)],
        11,
        "481624",
        0.95,
        FILBERT,
        [0.35, 0.94, 1, 0.09],
        smooth=3,
    )
    mark(
        [(721, 810), (735, 817), (749, 829), (768, 831)],
        4.5,
        "d67b30",
        0.95,
        BRIGHT,
        [0.48, 1, 0.85, 0.19],
        smooth=3,
    )
    daub(744, 826, 13.8, "1a0e1e", 1, LINER)
    ring(744, 826, 7.6, "db772d", 2.14, 0.95, 0.4, 0.98)
    ring(744, 826, 6.7, "ffbf4f", 1.35, 0.89, 0.4, 0.98, (-3.0, -0.16), KNIFE)
    daub(742.2, 824, 3.6, "e89035", 0.98, LINER)
    # Lashings at the joints, dark timbers crossing the strakes.
    for x, width, slope in [
        (784, 6, 15),
        (817, 5, 12),
        (896, 5, 5),
        (970, 6, -2),
        (1031, 6, -7),
        (1156, 5, -11),
        (1219, 7, -17),
    ]:
        p = hull_point(x, -0.1)
        q = hull_point(x + slope, U(0.53, 0.83))
        timber(p, q, width, "291524", "954828", 0.74)
        for i in range(3):
            a = interp(p, q, U(0.27, 0.94))
            daub(*a, 1.96, "b9652e", 0.87, KNIFE)
    # The curved near rail ties the broken colours together.
    rail = SHEER
    mark(rail, 10.1, "120e18", 1, BRIGHT, [0.69, 1, 0.94, 1, 0.7], smooth=3)
    mark([off(p, 0, -2.6) for p in rail], 4.54, "844020", 1, BRIGHT, [0.82, 1, 1, 0.67, 0.92], smooth=3)
    mark(
        [off(p, 0, -4.2) for p in rail],
        2.39,
        "ffb13f",
        0.97,
        KNIFE,
        [0.62, 1, 0.83, 0.41, 0.98, 0.52],
        "cd612a",
        smooth=2,
    )
    for i in range(27):
        x = U(661, 1283)
        planks(
            x,
            x + U(6, 43),
            -0.051,
            U(1.16, 3.32),
            choice(["ffad31", "f88123", "ffe377", "66262b", "af4628"]),
            0.89,
            KNIFE,
            shake=0.47,
            press=[0.29, 1, 0.56],
        )
    for x in [690, 741, 796, 816, 891, 929, 974, 1031, 1089, 1159, 1209, 1235, 1261, 1292]:
        y = piece(SHEER, x)
        post(x, y + 2, U(9, 21), U(4.2, 8.2), -1 if x < 937 else 1)
    # A tapering bowsprit, two lashing timbers, and the glowing upper edge.
    timber((765, 808), (590, 741), 9.1, "281224", "f7842b", 0.42, 4)
    timber((679, 797), (642, 749), 7.6, "2b1320", "c96529", 0.82, 2)
    timber((699, 810), (673, 739), 6.2, "211526", "ea7326", 0.68, 1)
    cord((592, 741), (695, 808), 2.47, "321924", 9, 0.99)
    cord((598, 743), (674, 797), 1.11, "b85428", 7, 0.96)
    cord((665, 369), (595, 744), 1.67, "341726", 7, 0.94)
    mark([(594, 739), (631, 754), (674, 769)], 1.3, "ffda68", 0.92, KNIFE)
    whipping((610, 749), 0.37, 7, 4)


def lantern(x, y, k=1, lit=True):
    # A fluted paper lantern, including the bright spot cast on adjacent paint.
    if lit:
        for w, a, c in [(63, 0.14, "ff5127"), (38, 0.25, "ff7d15"), (22, 0.26, "ff941a")]:
            dash(x, y, 7 * k, 0, w * k, c, a, MOP, wet=0)
    mark(
        [(x, y - 10 * k), (x - 0.34, y - 4 * k), (x + 0.31, y + 3 * k), (x, y + 10 * k)],
        14 * k,
        "6c1420",
        1,
        LINER,
        [0.6, 0.94, 1, 0.51],
        "be2512",
    )
    for j in range(-4, 5):
        v = sqrt(max(0, 1 - (j / 5.6) ** 2))
        w = v * 12.8 * k
        col = (
            ramp([(0, "fff180"), (0.48, "ff9722"), (1, "d72916")], abs(j + 0.3) / 4)
            if lit
            else "bf351b"
        )
        dash(
            x,
            y + j * k * 2.1,
            w,
            0,
            2.5 * k,
            col,
            0.97,
            BRIGHT,
            mix(col, "af1a15", 0.48),
            p=[0.73, 1, 0.93],
            b=0.46 * k,
            wet=0.008,
        )
    dash(
        x - 0.87 * k,
        y,
        1.49 * k,
        14.5 * k,
        4.3 * k,
        "ffe969",
        0.86,
        BRIGHT,
        "ffb022",
        p=[0.15, 1, 0.14],
        wet=0,
    )
    for yy in [y - 11 * k, y + 10 * k]:
        dash(x, yy, 8.56 * k, 0.17, 3.3 * k, "231121", 0.99, BRIGHT)
        dash(x - 1.3 * k, yy - 0.65 * k, 4.2 * k, 0.1, 1.1 * k, "ff8221", 1, KNIFE)
    mark(
        [(x, y + 12 * k), (x - 0.91 * k, y + 16 * k), (x + 2 * k, y + 23 * k)],
        2.8 * k,
        "861720",
        1,
        BRIGHT,
        [0.5, 1, 0.73],
        "d73218",
    )
    if lit:
        glow(x - k, y - 0.66 * k, 6 * k, 0.83)


def cabin():
    stage(
        "Lamplight",
        "The woven roof, shadowed hatch and paper lanterns take shape one small timber at a time.",
        7685,
    )
    # West end, lit by the last of the sun.
    block(
        [(1021, 748), (1047, 725), (1089, 756), (1093, 805), (1023, 816)],
        "9d492c",
        6.2,
        1,
        BRIGHT,
        angle=1.51,
    )
    block([(1028, 752), (1053, 755), (1056, 812), (1029, 814)], "251320", 4.5)
    for i in range(22):
        x = U(1054, 1093)
        top = 734 + 0.62 * (x - 1050)
        y = U(top, 793)
        line(
            x,
            y,
            x + U(0.3, 1.3),
            y + U(4, 17),
            U(1, 4.1),
            choice(["b9622c", "793728", "d5782e", "311a25", "5d2727"]),
            0.79,
            choice([KNIFE, HOG, BRIGHT]),
        )
    for x, y, z in [(1023, 747, 812), (1051, 751, 809), (1085, 754, 803)]:
        timber((x, y), (x + 3, z), 5.3, "311525", "e98636", 0.91)
    # A glimpse through the open hatch.
    for x in [1032, 1036, 1044]:
        line(x, 756, x + 0.84, 782, U(1.1, 3.3), "843328", 0.84, HOG)
    for j in range(6):
        dash(1041, 780 + j * 5.7, 23, -0.5, 2.19, choice(["5d2729", "432025", "a84725"]), 0.82, BRIGHT)
    block([(1059, 757), (1078, 759), (1080, 782), (1061, 783)], "241928", 3)
    for x in [1063, 1069, 1073, 1076]:
        line(x, 760, x + 0.68, 779, 1.65, "f48027" if x < 1072 else "762426", 0.92, HOG)
    dash(1069, 770, 17, -0.16, 1.69, "100f23", 0.99, KNIFE)

    # A raised roof on a row of narrow windows. The bright openings get
    # smaller and colder as they turn away toward the stern.
    def near(x):
        return 758 - 0.188 * (x - 1084)

    bdy = [(1084, 754), (1223, 727), (1228, 778), (1088, 806)]
    block(bdy, "361726", 6.8, 1, BRIGHT, -0.18)
    for i in range(11):
        u = 1089 + i * 11.94
        v = u + U(8.2, 10.92)
        c = choice(["782b21", "5e2528", "571e27", "251722", "bf3e1d", "482025"])
        for j in range(3):
            x = u + j * 3.7
            line(x, near(x) + 1, x + 2.6, near(x) + 34, 5.2, var(c), 0.89, BRIGHT, end="331720")
        if i in (1, 2, 3, 5, 8, 9):
            col = ["f88720", "d7521c", "ff9721", "823524", "d56022", "bb4827"][
                [1, 2, 3, 5, 8, 9].index(i)
            ]
            block(
                [
                    (u, near(u) + 7),
                    (v, near(v) + 7),
                    (v + 1.38, near(v) + 25),
                    (u + 1.33, near(u) + 24),
                ],
                col,
                3.4,
                angle=1.53,
            )
            for k in range(5):
                X = U(u, v)
                yy = near(X) + U(8, 18)
                line(X, yy, X + 0.36, yy + 3.7, 1.66, var("ffab36"), 0.75, HOG)
            glow((u + v) * 0.5, near(u) + 16, 5.4, 0.61)
            x = (u + v) * 0.5
            line(x, near(x) + 7, x + 0.95, near(x) + 26, 1.13, "431521", 0.86, LINER)
        timber((u - 1.3, near(u) + 1.5), (u, near(u) + 36), 2.56, "1d1220", "924128")
    for i in [6.4, 16, 26, 30, 39, 43]:
        a = 1086 + i * 0.05
        timber((a, near(a) + i), (1225, near(1225) + i), 1.2 if i == 16 else 3.03, "140f1d", "8a4229")
    for xx in [1090, 1134, 1180, 1221]:
        timber((xx + 1, near(xx)), (xx + 3, near(xx) + 47), 4.16, "2b1722", "a3502b")
    # The sloping visible face of the roof.
    ridge = [(1042, 722), (1091, 719), (1163, 711), (1199, 701)]
    eave = [(1080, 756), (1121, 752), (1195, 739), (1246, 722)]
    band(
        ridge,
        eave,
        43,
        7.6,
        lambda t: (mix("754233", "292435", t), mix("39474c", "142435", t)),
        BRIGHT,
        1,
        0.078,
        0.14,
        5,
    )
    for j in range(122):
        t = U(0.01, 0.97)
        u = U(0, 0.91)
        a = interp(at(ridge, t), at(eave, t), u)
        b = interp(at(ridge, t), at(eave, t), min(1, u + U(0.18, 0.96)))
        mark(
            [a, off(interp(a, b, 0.46), 0, U(-1.39, 1.9)), b],
            U(0.79, 3.41),
            var(choice(["5c4b42", "1b2130", "6b6254", "363743", "21424d", "152130"])),
            U(0.39, 0.91),
            choice([DRY, HOG, BRIGHT, KNIFE]),
            [U(0.24, 0.96), 1, U(0.09, 0.79)],
        )
    for t in [0.07, 0.41, 0.79, 0.94]:
        a = at(ridge, t)
        b = at(eave, t)
        timber(a, b, 2.85, "271924", "9c5e35")
    mark(ridge, 5.1, "221220", 1, BRIGHT, smooth=2)
    mark([off(p, 0, -2) for p in ridge], 1.7, "9d5c30", 0.96, KNIFE, smooth=2)
    mark(eave, 7, TAR, 0.98, BRIGHT, smooth=3)
    mark([off(p, 0, -2) for p in eave], 2.21, "735039", 0.97, BRIGHT, smooth=3)
    # End of the roof with fat, ragged reed ends.
    block([(1000, 750), (1043, 721), (1094, 760), (1044, 756)], "442125", 5.91, angle=0.13)
    for j in range(19):
        x = U(1011, 1083)
        top = 723 + abs(x - 1044) * 0.62
        line(x, top, x + U(-4, 4), 756, U(1.6, 5.4), var("733223"), 0.77, HOG)
    edge = [(997, 749), (1011, 741), (1030, 728), (1043, 719), (1053, 725), (1073, 740), (1098, 758)]
    mark(edge, 6.3, "1a1220", 1, LINER, [0.51, 1, 1, 1.16, 0.86, 1, 0.46], smooth=2)
    mark(
        [off(p, -0.33, -2) for p in edge],
        2.11,
        "f18a31",
        0.95,
        KNIFE,
        [0.24, 1, 0.47, 1, 0.7, 0.46, 0.19],
        smooth=2,
    )
    mark([(1005, 748), (1041, 752), (1091, 759)], 6.4, TAR, 0.96, BRIGHT, smooth=2)
    mark([(1004, 745), (1029, 749), (1079, 755)], 1.71, "ba5a27", 1, KNIFE, [0.17, 1, 0.19], smooth=2)
    for j in range(27):
        p = at(eave, random())
        xx = G(0, 0.88)
        mark([p, off(p, xx, U(2.9, 8))], U(0.56, 1.9), var("312025"), 0.81, LINER)
    # Rope and the first light under the eaves.
    cord((1010, 749), (1010, 760), 1.57, TAR, 0.5)
    cord((1213, 729), (1215, 743), 1.47, TAR, 0.46)
    lantern(1010, 771, 0.87)
    lantern(1215, 753, 0.8)
    for x, y in [(1083, 763), (1229, 739)]:
        glow(x, y, 3, 0.86)
    for j in range(9):
        x = U(1117, 1206)
        y = near(x) + U(31, 38)
        dash(x, y, U(4, 14), -1.23, 1.9, "bc4824", 0.74, KNIFE)
    # Restore the sections of the handrail in front of the structure.
    planks(997, 1240, 0.011, 8, "120f1f", 0.99, BRIGHT, "27121e", 0.3)
    planks(998, 1234, -0.034, 2.61, "b33e19", 0.94, KNIFE, "d66b22", 0.3)
    planks(1058, 1138, -0.049, 1.55, "ffb639", 0.94, KNIFE, "ed7723", 0.23)
    for x in [1030, 1094, 1149, 1217]:
        post(x, piece(SHEER, x) + 1, 17, 5.6, 1)


def coil(x, y, s, ang=0):
    for i in range(8):
        xi = x + G(0, s * 0.11)
        yi = y + G(0, s * 0.19)
        r = s * U(0.76, 1.31)
        asp = U(0.38, 0.57)
        a = ang + U(-0.23, 0.18)
        ring(xi, yi, r, "1c1220", s * 0.22, asp, a, 0.84)
        ring(xi - 0.65, yi - 0.43, r, "966039", s * 0.103, asp, a, 0.89, br=BRIGHT)
        ring(xi - 1, yi - 1, r, "f0a84e", s * 0.061, asp, a, 0.8, (-3.19, -1.53), HOG)
    timber((x - 0.72 * s, y - 0.15 * s), (x + 0.54 * s, y + 0.11 * s), 0.26 * s, PITCH, "b47539")


def over_side():
    stage(
        "Worn paint and hemp",
        "Loose loops of rope, a net drying over the side, and flecks of broken colour at the waterline.",
        31001,
    )
    # Narrow vertical runs of tar and the grain of split wood.
    for i in range(230):
        x = U(748, 1247)
        t = U(0.16, 0.87)
        p = hull_point(x, t)
        q = off(p, (960 - x) * U(0.001, 0.03), U(3, 17))
        c = choice(["082337", "0d0b16", "3f1b24", "0c1b29", "277a7e", "325670", "72432b"])
        mark(
            [p, q], U(0.6, 3.9), var(c, 5, 4), U(0.22, 0.76), choice([DRY, HOG, BRIGHT]), [0.7, 1, 0.05]
        )
    for i in range(124):
        x = U(733, 1244)
        f = U(0.36, 0.85)
        c = choice(
            ["e14214", "8b4933", "312d33", "0c273b", "476074", "49716e", "075665", "0b111a", "0e0f1c"]
        )
        planks(
            x,
            x + U(3, 36),
            f,
            U(0.74, 4.12),
            var(c),
            U(0.36, 0.83),
            choice([HOG, DRY, KNIFE]),
            shake=0.83,
            press=[0.34, 1, 0.12],
        )
    # Small tied bundles. A soft blue net falling against tarred planking.
    path = [(1109, 800), (1116, 834), (1128, 850), (1149, 853), (1166, 836), (1174, 799)]
    mark(path, 17, "101625", 0.89, SPLIT, [0.71, 1, 1.23, 1.52, 1.21, 0.72], smooth=4)
    for i in range(16):
        t = i / 15
        p = [
            (1102 + t * 16, 801),
            (1117 + t * 9, 831),
            (1128 + t * 19, 853 - t * 21),
            (1152 + t * 12, 847 - t * 14),
            (1175 + t * 8, 792),
        ]
        mark(
            [jitter(q, 2.1) for q in p],
            U(1.98, 6.4),
            choice(["1e414e", "164355", "173143", "3b4f5d", "2c293a"]),
            U(0.48, 0.96),
            choice([BRIGHT, HOG, SPLIT]),
            [0.74, 1, 0.68],
            smooth=3,
        )
    for i in range(21):
        t = i / 20
        p = [
            (1105 + t * 69, 803 - t * 11),
            (1115 + t * 55, 831 - t * 12),
            (1134 + t * 27, 854 - t * 21),
        ]
        mark(
            [jitter(q, 3.2) for q in p],
            U(0.63, 1.91),
            choice(["696050", "325974", "4b8991", "101426", "1d1929"]),
            0.72,
            LINER,
            [0.57, 1, 0.27],
            smooth=3,
        )
    for _ in range(9):
        v = random()
        p = [(1107 + v * 23, 805 + v * 50), (1140, 815 + v * 42), (1175 - v * 14, 800 + v * 36)]
        mark([jitter(q, 2.2) for q in p], U(0.8, 1.52), "abb08b", 0.59, HOG, [0.58, 1, 0.32], smooth=3)
    mark(
        [(1096, 798), (1117, 800), (1131, 801), (1144, 796), (1166, 792), (1180, 789)],
        5.2,
        "574742",
        0.95,
        BRIGHT,
        smooth=2,
    )
    for i in range(15):
        x = 1102 + i * 5.7
        y = piece(SHEER, x)
        dash(x, y - 3, U(2.5, 6), G(0, 2.1), U(1.3, 4.3), var("b58d50"), 0.85, HOG)
    # A fender, plaits, and soft coils hung on the points of the rail.
    for x, s in [(817, 12.9), (973, 14.6), (1196, 10.3)]:
        y = piece(SHEER, x)
        mark([(x + 6, y - 4), (x + 1, y + 26), (x + 5, y + 37)], 2.83, "231219", 0.99, LINER)
        coil(x + 3, y + 22, s, 1.42)
        whipping((x + 3, y + 5), 1.48, 8, 4)
    cord((769, 797), (845, 815), 3.2, "221923", 44)
    cord((769, 796), (845, 814), 1.23, "b1824e", 45)
    cord((845, 814), (972, 809), 2.13, "412936", 24)
    cord((845, 813), (971, 810), 0.85, "d99b4a", 24, 0.79)
    for x, y, r in [
        (864, 854, 5.4),
        (908, 846, 4.5),
        (956, 856, 3.4),
        (1045, 832, 4.3),
        (1081, 827, 3.9),
        (1227, 808, 4.3),
    ]:
        daub(x, y, r * 2 + 2, "432436", 1, LINER)
        daub(x, y, r * 1.7, "080e1a", 1, LINER)
        ring(x, y, r, "c57936", 1.59, 0.94, 0.14, 0.78, (0.54, 3.82), KNIFE)
    # Eroded edges and quick taps from the setting sun.
    for _ in range(149):
        x = U(701, 1267)
        f = U(-0.08, 0.24)
        p = hull_point(x, f)
        if 1101 < x < 1177:
            continue
        c = choice(["0a0e1a", "160e1b", "361428", "97502f", "141423", "4b1b21", "881e13"])
        dash(
            *p,
            U(1, 19),
            U(-5.2, 3.9),
            U(0.9, 4.2),
            var(c, 4, 4),
            U(0.4, 0.88),
            choice([SPLIT, BRIGHT, HOG]),
        )
    for x, y, A, B in [
        (669, 767, 28, 10),
        (689, 810, 24, 23),
        (725, 836, 29, 21),
        (770, 812, 24, 5),
        (789, 820, 18, 4),
        (862, 820, 32, 3),
        (914, 821, 36, -1),
        (1018, 813, 34, -3),
        (1078, 807, 22, -3),
        (1191, 784, 34, -6),
        (1251, 765, 21, -7),
    ]:
        for j in range(4):
            f = G(0, 0.29)
            dash(
                x + f * A,
                y + f * B + G(0, 1.43),
                U(0.22, 0.84) * A,
                B * U(0.24, 0.81),
                U(0.81, 2.9),
                choice(["ffe285", "ff9129", "ffa932", "e64319"]),
                0.91,
                choice([KNIFE, HOG, LINER]),
            )
    for i in range(42):
        x = U(762, 1211)
        y = piece(KEEL, x) - G(0, 4)
        dash(
            x,
            y,
            U(3, 36),
            G(0, 3),
            U(0.92, 5),
            choice(["a42114", "631627", "0a1428", "221523", "152442"]),
            U(0.54, 0.98),
            choice([KNIFE, BRIGHT, HOG]),
        )


def loose_ends():
    # Thumb the paint across the coils. A piece of fraying net breaks the hem.
    for x, y, rx, ry, k in [
        (821, 840, 11, 14, 0.31),
        (972, 846, 13, 16, 0.66),
        (1199, 824, 9, 12, 0.54),
        (1139, 832, 31, 23, 0.27),
        (1121, 829, 12, 17, 0.33),
    ]:
        for i in range(28):
            a, b = G(x, 0.61 * rx), G(y, 0.75 * ry)
            dash(
                a,
                b,
                U(4, rx * 0.91),
                G(1, ry * 0.38),
                U(1.3, 5.7),
                choice(["180f1d", "1b1d2d", "48282f", "0f1323"]),
                U(0.25, 1) * k,
                choice([SPLIT, FILBERT, HOG]),
            )
    for i in range(16):
        t = random()
        p = (1122 + t * 35, 840 + 8 * sin(t * pi))
        x, y = jitter(p, 4)
        mark(
            [(x, y), (x + G(0, 1.1), y + U(3, 7)), (x + G(0, 2.4), y + U(7, 15))],
            U(0.55, 2.3),
            choice(["182334", "226377", "608590", "976548"]),
            U(0.36, 0.81),
            choice([HOG, LINER, DRY]),
            [1, 0.81, 0.14],
        )
    cord((978, 816), (1044, 802), 1.72, "130e1c", 41, 0.97)
    cord((977, 816), (1045, 802), 0.9, "886036", 40, 0.89)
    cord((969, 832), (987, 852), 1.9, "9b5d30", 12, 0.91)
    cord((1162, 791), (1221, 776), 2.8, "291224", 45, 0.94)
    cord((1162, 791), (1221, 776), 1.13, "c26728", 44, 0.93)
    mark(
        [(1203, 803), (1191, 817), (1191, 835), (1196, 842), (1202, 820)],
        1.87,
        "936734",
        0.9,
        LINER,
        [0.27, 1, 1, 1, 0.19],
        smooth=3,
    )
    for i in range(6):
        x = U(821, 865)
        y = U(839, 871)
        dash(
            x,
            y,
            U(19, 52),
            U(-4, 7),
            U(2, 8),
            choice(["1f4762", "253140", "552429", "0d1626"]),
            0.51,
            DRY,
        )
    mark(
        [(807, 815), (819, 816), (838, 815), (845, 822), (860, 848)],
        2.3,
        "ce9149",
        0.76,
        HOG,
        [0.16, 1, 0.83, 0.65, 0.22],
        smooth=2,
    )


def basket(x, y, k):
    for i in range(8):
        w = (19 + i * 1.64) * k
        yy = y - 2.23 * k * i
        shade = mix("40212a", "946142", i / 8)
        dash(x, yy, w, 0, 4 * k, var(shade, 6), 0.96, BRIGHT, mix(shade, "201229", 0.59), b=k * 1.88)
    for i in range(9):
        v = i / 8 - 0.5
        line(x + v * 31 * k, y - 16 * k, x + v * 20 * k, y + 1, 1.34 * k, "392237", 0.93, LINER)
    ring(x, y - 16 * k, 15 * k, "4d2426", 3.3 * k, 0.22)
    ring(x, y - 16.3 * k, 15 * k, "dd9440", 1.47 * k, 0.23, 0, 0.88, (0, 1.32 * pi), KNIFE)
    mark(
        [
            (x - 13 * k, y - 17 * k),
            (x - 6 * k, y - 30 * k),
            (x + 4 * k, y - 32 * k),
            (x + 14 * k, y - 15 * k),
        ],
        1.92 * k,
        "321b29",
        1,
        LINER,
        [1, 0.56, 0.72, 1],
        smooth=3,
    )
    for i in range(7):
        xx = x + U(-10, 9) * k
        dash(
            xx,
            y - 15 * k + G(0, 1.3) * k,
            U(3, 7) * k,
            U(-3, 1) * k,
            k * U(2, 4),
            choice(["d45d29", "768d93", "cc8f45", "063843"]),
            0.84,
            HOG,
        )


def crew():
    stage(
        "Two sailors",
        "On the foredeck a sailor leans back against the halyard. A second hand steadies the sweep at the stern.",
        7124,
    )
    basket(838, 811, 0.78)
    basket(936, 808, 1.26)
    # The halyard above and below the hands.
    cord((791, 695), (844, 750), 2.54, "211326", 0.62)
    cord((789, 696), (844, 750), 0.98, "e29336", 0.61)
    mark(
        [(844, 750), (854, 763), (869, 772), (895, 785), (907, 799), (890, 811)],
        2.43,
        "211427",
        1,
        LINER,
        smooth=3,
    )
    mark(
        [(841, 750), (855, 763), (870, 771), (895, 784), (908, 799)],
        1.14,
        "d88031",
        0.94,
        LINER,
        smooth=2,
    )
    # Shins, knees and the full loose trousers.
    mark(
        [(872, 785), (862, 792), (858, 810), (850, 813)],
        8.2,
        "251520",
        1,
        LINER,
        [1.52, 1.25, 0.68, 0.72],
    )
    mark(
        [(876, 785), (881, 795), (895, 809), (889, 814)],
        8.7,
        "171427",
        1,
        LINER,
        [1.35, 1.19, 0.66, 0.47],
    )
    mark([(873, 780), (866, 789), (861, 796)], 10.3, "30202c", 0.96, BRIGHT, [1.4, 1, 0.64])
    mark([(862, 793), (860, 797), (858, 809)], 2.67, "b75125", 1, HOG, [1, 0.56, 0.2])
    mark([(877, 785), (891, 803), (898, 811)], 3.33, "523239", 0.8, HOG, [1, 0.52, 0.24])
    dash(853, 812, 11, -1.08, 3.78, "100f1e", 0.97, LINER)
    dash(893, 814, 11, 1.1, 3.91, "0e1223", 0.99, LINER)
    # Far arm, wrapped shirt and dark side in the folds of the sleeve.
    mark(
        [(879, 759), (869, 763), (857, 762), (848, 754), (844, 751)],
        5.7,
        "222138",
        1,
        LINER,
        [1.38, 1.36, 1.04, 0.7, 0.62],
    )
    mark([(858, 760), (849, 753), (846, 751)], 2.6, "b8582a", 0.98, BRIGHT)
    mark([(849, 754), (845, 748), (842, 749), (842, 752), (846, 753)], 2.95, "50282c", 1, LINER)
    mark([(845, 748), (843, 747), (842, 749)], 1.53, "ffc053", 0.97, KNIFE)
    block(
        [
            (866, 757),
            (875, 753),
            (883, 755),
            (886, 765),
            (882, 780),
            (884, 790),
            (870, 787),
            (860, 789),
            (864, 777),
            (864, 766),
        ],
        "193147",
        4.2,
        1,
        BRIGHT,
        angle=1.75,
    )
    mark([(875, 757), (880, 765), (878, 779), (881, 786)], 7, "12182e", 1, BRIGHT, [0.4, 1.19, 1, 1.32])
    mark([(866, 757), (864, 769), (867, 779)], 3.6, "b46935", 0.91, KNIFE, [0.49, 1, 0.18])
    mark([(873, 757), (870, 763), (873, 769), (867, 777)], 4.31, "267286", 0.89, HOG)
    mark(
        [(875, 756), (882, 758), (885, 765), (881, 773)],
        2.74,
        "3e6473",
        0.86,
        HOG,
        [0.38, 0.97, 0.71, 0.23],
    )
    for j in range(16):
        x = U(868, 881)
        y = U(757, 782)
        dash(
            x,
            y,
            G(-2, 2),
            U(2.7, 7.2),
            U(0.67, 3.5),
            choice(["1e425a", "1e162a", "11233a", "384864", "39535c"]),
            0.72,
            SPLIT,
        )
    # Scarlet sash, the end pulled out by the wind.
    mark([(863, 777), (872, 780), (883, 779), (887, 778)], 4.03, "af221a", 1, BRIGHT, [0.3, 1, 1, 0.36])
    mark([(863, 776), (872, 778), (880, 777)], 1.45, "fb6927", 0.94, KNIFE)
    mark(
        [(881, 779), (888, 784), (895, 782), (903, 790)],
        3.69,
        "b7201c",
        0.97,
        FILBERT,
        [1, 0.71, 1, 0.12],
        smooth=3,
    )
    # Near arm bunching below the shoulder. The forearm catches the light.
    mark(
        [(877, 760), (873, 766), (875, 772), (868, 774), (859, 768)],
        7.9,
        "101529",
        1,
        LINER,
        [1, 0.97, 0.94, 1, 0.76],
    )
    mark(
        [(876, 759), (870, 768), (873, 772), (869, 773), (861, 769)],
        6.1,
        "325774",
        1,
        BRIGHT,
        [0.81, 1.03, 0.74, 1, 0.71],
    )
    mark([(873, 758), (869, 764), (867, 770)], 1.53, "61a3ad", 0.91, HOG)
    mark([(863, 770), (855, 763), (852, 761)], 4.72, "7a3828", 1, LINER, [0.94, 0.91, 0.63])
    mark([(865, 768), (859, 765), (854, 761)], 1.78, "ed873a", 0.97, KNIFE, [0.51, 1, 0.58])
    mark([(856, 765), (851, 762), (851, 759), (855, 760), (858, 763)], 3.54, "44212b", 0.94, LINER)
    dash(853, 759, 5, 2.6, 1.81, "ed9842", 0.98, KNIFE)
    # Head in profile, mostly in the shadow of a reed hat.
    mark([(876, 746), (873, 755), (872, 758)], 5.62, "4a2226", 0.98, LINER)
    daub(872.3, 747.9, 11.41, "261522", 1, LINER)
    mark(
        [(868, 744), (867, 748), (865, 750), (867, 751), (868, 754), (872, 754)],
        3.16,
        "7b3622",
        1,
        LINER,
        [0.81, 1, 0.51, 0.9, 1, 0.48],
    )
    mark([(866, 748), (864, 750), (866, 751), (867, 754)], 1.46, "f79230", 0.98, KNIFE)
    dash(874.5, 750, 1.3, 2.7, 1.88, "9d5129", 0.92, LINER)
    mark([(873, 754), (870, 757), (867, 760)], 2.37, "db7634", 0.87, KNIFE, [0.19, 1, 0.17])
    # The hat brim tilts upward. Individual fibres catch a hairline of fire.
    block([(856, 746), (871, 735), (887, 745), (874, 747)], "84432b", 2.54, grain=5)
    for x in range(859, 886, 3):
        line(871, 735.8, x, 745, 1.55, choice(["813626", "b05927", "5d3328", "95492b"]), 0.88, HOG)
    mark(
        [(856, 746), (867, 737), (871, 735), (881, 742)],
        1.8,
        "ffb242",
        0.99,
        KNIFE,
        [0.54, 1, 0.84, 0.19],
    )
    mark(
        [(855, 746), (867, 747), (878, 747), (887, 744)],
        2.51,
        "211521",
        1,
        LINER,
        [0.31, 1, 1, 0.16],
        smooth=3,
    )
    mark([(855, 745), (861, 745), (870, 746)], 1.23, "ffd368", 1, KNIFE, [0.28, 1, 0.22])
    # The lower sleeves and feet disappear behind a loop of rope and the rail.
    cord((797, 803), (920, 813), 1.4, "271121", 6, 0.96)
    planks(842, 913, -0.013, 5.8, "211425", 1, BRIGHT, "251323", 0.51)
    planks(840, 901, -0.047, 1.3, "ff9f3d", 0.96, KNIFE)
    # A more distant second figure, turning aft to the long steering sweep.
    # Gentler value behind the profile. Lose the nearest window in the eaves.
    mark([(1242, 710), (1249, 713), (1256, 716)], 8, "4d2933", 0.84, FILBERT, [0.3, 1, 0.91])
    mark([(1246, 714), (1251, 715), (1257, 718)], 4, "5a3535", 0.95, BRIGHT, [0.11, 1, 0.86])
    mark([(1251, 751), (1254, 739), (1257, 724)], 13.4, "1e1422", 1, BRIGHT, [1.8, 1, 1.2])
    block(
        [(1241, 743), (1247, 725), (1258, 715), (1266, 720), (1268, 739), (1271, 745)],
        "6d2722",
        4,
        grain=4,
    )
    mark([(1263, 720), (1261, 730), (1264, 741)], 7.63, "281528", 0.96, BRIGHT)
    mark([(1248, 724), (1250, 729), (1247, 737)], 4.2, "d5772e", 0.98, HOG)
    mark(
        [(1252, 723), (1249, 731), (1256, 734), (1266, 735), (1273, 730)],
        5.62,
        "461c22",
        1,
        LINER,
        [1.15, 0.96, 1, 0.66, 0.48],
    )
    mark([(1250, 721), (1249, 729), (1257, 734)], 2.3, "f78634", 0.91, HOG)
    mark([(1275, 713), (1277, 733), (1274, 763)], 4.82, "1a1425", 0.97, LINER)
    timber((1261, 735), (1338, 737), 4.1, "381421", "ba5430")
    mark([(1264, 724), (1268, 731), (1277, 735)], 4.5, "251527", 0.91, LINER)
    daub(1276, 733, 4.4, "b46631", 1, LINER)
    daub(1259, 712, 10.67, "201624", 1, LINER)
    mark([(1256, 715), (1256, 721)], 5.4, "40202c", 1, LINER)
    mark([(1255, 709), (1254, 715), (1257, 718)], 2.3, "a64425", 0.97, KNIFE)
    mark(
        [(1251, 709), (1255, 705), (1263, 706), (1266, 711)],
        4.3,
        "161225",
        1,
        LINER,
        [0.51, 1, 1, 0.83],
        smooth=2,
    )
    mark([(1250, 709), (1255, 705), (1261, 705)], 1.71, "ea7e35", 0.98, KNIFE, [0.22, 1, 0.29])
    mark([(1261, 705), (1264, 701), (1266, 704)], 3.73, "171223", 0.95, LINER)
    # Amber from the lantern catches the knotted hair and the bend of the arm.
    mark(
        [(1265, 703), (1266, 706), (1265, 710), (1264, 713)],
        1.47,
        "ffb141",
        0.97,
        KNIFE,
        [0.15, 1, 0.7, 0.13],
    )
    mark(
        [(1262, 717), (1267, 720), (1268, 724), (1266, 728)],
        1.67,
        "ff8431",
        0.89,
        HOG,
        [0.26, 1, 0.82, 0.1],
    )
    mark([(1267, 727), (1271, 731), (1276, 732)], 1.37, "ffa242", 0.94, KNIFE, [0.19, 1, 0.16])
    mark(
        [(1255, 708), (1253, 712), (1251, 714), (1254, 714), (1255, 717)],
        1.82,
        "ea8132",
        0.91,
        BRIGHT,
        [0.26, 1, 0.76, 0.89, 0.37],
    )
    mark([(1250, 725), (1254, 720), (1259, 719)], 2.1, "fb7931", 0.93, KNIFE, [0.14, 1, 0.13])
    mark([(1253, 735), (1261, 736), (1269, 735)], 1.21, "ff9c3c", 0.9, KNIFE, [0.31, 1, 0.06])
    mark([(1229, 755), (1269, 742), (1309, 734)], 6.7, TAR, 1, BRIGHT)
    mark([(1227, 752), (1266, 740), (1311, 731)], 1.96, "ef792f", 0.98, KNIFE)
    timber((1290, 756), (1291, 699), 4.86, "241322", "bb5d30", 0.57, 2)
    cord((1291, 700), (1277, 712), 1.24, TAR, 1)
    lantern(1291, 719, 0.66)
