"""Headlands observed through several depths of vapour. Local coordinates of
all the rock faces are drawn by hand. Details use the same bristles as the sky."""

from layout import *
from bisect import bisect_right


class Ridge:
    def __init__(self, pts, scale):
        self.pts = []

        def fracture(p, q):
            dx = q[0] - p[0]
            L = dist(p, q)
            if dx < 2.1 * scale or L < 3.1 * scale:
                self.pts.append(p)
                return
            a = interp(p, q, U(0.37, 0.64))
            # Small erosion cuts, subordinate to the actual ridge contour.
            dy = G(0, min(5.8 * scale, 1.65 * scale * (L / (9 * scale)) ** 0.61))
            b = off(a, 0, dy)
            fracture(p, b)
            fracture(b, q)

        for p, q in zip(pts, pts[1:]):
            fracture(p, q)
        self.pts.append(pts[-1])
        self.xs = [x for x, y in self.pts]
        self.l, self.r = self.xs[0], self.xs[-1]

    def __call__(self, x):
        i = min(len(self.pts) - 1, max(1, bisect_right(self.xs, x)))
        return piece(self.pts[i - 1 : i + 1], x)


def crag(ridge, foot, f, w, relief, base):
    """First vertical weight, then short diagonal planes that catch skylight."""
    for pass_id in range(2):
        x = ridge.l
        while x < ridge.r + 1:
            width = U(0.67, 1.18) * w * (1 if pass_id == 0 else 0.62)
            y = ridge(x)
            h = foot - y
            if h > 0:
                x1 = x + G(0, width * 0.67)
                top = var(f(x, y), 0.6 + relief, 0.5 + relief)
                c = var(f(x, foot), 1 + relief, 0.7 + relief)
                if pass_id == 0:
                    mark(
                        [
                            (x, y + U(-0.14, 0.25) * width),
                            (x1, y + h * 0.51),
                            (x, foot + U(-0.1, 0.1) * width),
                        ],
                        width * 1.5,
                        top,
                        0.995,
                        BRIGHT,
                        [U(0.8, 1.09), 1, 0.97],
                        c,
                        wet=0.012,
                    )
                elif h > 2:
                    # Broken strokes with the grain of the cliff.
                    y0 = y + G(0, width * 0.12)
                    d = min(h, U(0.35, 1.26) * h)
                    mark(
                        [(x, y0), (x1, y + 0.45 * d), (x + G(0, 0.43 * width), y + d)],
                        width * 1.45,
                        top,
                        0.9,
                        choice([BRIGHT, FILBERT, WASH]),
                        [U(0.84, 1.18), 1, U(0.37, 1.2)],
                        var(f(x, y + d), 1.2 + relief),
                        wet=0.14,
                    )
            x += width * U(0.51, 0.79)
    # A smaller brush, sometimes on its edge, closes the intervening gaps.
    step = max(2, int(w / 2.73))
    for j in range(0, len(ridge.pts) - 1, step):
        path = ridge.pts[j : j + step + 1]
        x, y = path[0]
        mark(
            path,
            w * U(0.17, 0.39),
            var(f(x, y), 3 + relief),
            0.85,
            choice([HOG, FILBERT, BRIGHT]),
            [0.5, 1, 0.68],
            wet=0.04,
        )
    for i in range(int((ridge.r - ridge.l) / w * 4.7)):
        x = U(ridge.l, ridge.r)
        y = ridge(x)
        if foot < y + 1:
            continue
        y0 = U(y, foot)
        h = min(foot - y0, U(1.3, 6.7) * w)
        xx = x + U(-1.2, 0.95) * h
        if ridge(xx) > y0 + h:
            xx = x - G(0, 0.15 * h)
        v = U(-1, 1)
        c = tint(f(x, y0), v * (5 + 3 * relief), G(0, 2 + 1.33 * relief))
        if h > 1:
            mark(
                [(x, y0), (xx, y0 + h)],
                U(0.29, 2.16) * w,
                c,
                U(0.26, 0.67),
                choice([WASH, SPLIT, DRY, FILBERT]),
                [U(0.42, 1.0), 1, U(0.08, 0.73)],
                mix(c, f(xx, y0 + h), 0.7),
                wet=0.13,
            )
    if relief < 2:
        # Scuff across the upright lay-in while it is still wet.
        for _ in range(int((ridge.r - ridge.l) * 1.41 / w)):
            x = U(ridge.l, ridge.r)
            if ridge(x) > foot - 6:
                continue
            y = U(ridge(x) + 6, foot)
            d = U(3, 9) * w
            ang = U(0.12, 0.62) if x < SX else -U(0.12, 0.62)
            dx, dy = d * cos(ang), d * sin(ang)
            if y - abs(dy) * 0.5 < ridge(x):
                dx *= 0.62
                dy *= 0.68
            if y + abs(dy) * 0.5 > foot:
                dy *= 0.18
            dash(
                x,
                y,
                dx,
                dy,
                U(1.1, 3.1) * w,
                f(x, y),
                U(0.4, 0.75),
                choice([WASH, MOP]),
                b=U(-0.4, 0.4) * w,
                wet=0.14,
            )
    # Mist rising off the water. Drag several horizontal layers into the rock.
    for _ in range(int((ridge.r - ridge.l) / w * 0.93)):
        x = U(ridge.l, ridge.r)
        y = foot - abs(G(0, 1.41 * w))
        if y < ridge(x):
            continue
        c = mix(base, f(x, y), U(0.2, 0.7))
        dash(
            x,
            y,
            U(1.8, 10) * w,
            G(0, 0.18 * w),
            U(0.41, 2.7) * w,
            c,
            U(0.18, 0.65),
            choice([WASH, WASH, FILBERT, DRY]),
            p=[0.1, 1, 0.12],
        )
    x = ridge.l
    while x < ridge.r:
        d = min(ridge.r - x, U(w * 2, w * 12))
        dash(
            x + d * 0.5, foot, d * 1.21, 0, U(0.13, 0.66) * w, mix(base, f(x, foot), 0.6), 0.76, FILBERT
        )
        x += d


def distant():
    stage(
        "Distant headlands",
        "Sunlit vapour swallows the contours of the furthest headlands. Cooler shadows enter at the edges.",
        64531,
    )
    # First ridge. Colours almost merge into the sky directly below the sun.
    high = [
        (-20, 511),
        (105, 476),
        (254, 511),
        (291, 547),
        (326, 568),
        (368, 558),
        (391, 568),
        (422, 595),
        (446, 622),
        (464, 648),
        (482, 652),
        (515, 663),
        (546, 659),
        (574, 637),
        (579, 619),
        (605, 593),
        (617, 555),
        (631, 539),
        (662, 552),
        (683, 534),
        (700, 503),
        (829, 418),
        (932, 473),
        (1014, 503),
        (1124, 491),
        (1184, 418),
        (1250, 402),
        (1288, 337),
        (1320, 331),
        (1380, 362),
        (1448, 229),
        (1609, 303),
    ]

    def pale(x, y):
        c = mix("e78b68", "ffcd66", exp(-(((x - 498) / 211) ** 2)))
        c = mix(c, "ffb965", sat((y - 579) / 121) * 0.57)
        return mix(c, "ad747e", sat((x - 940) / 310) * 0.69)

    crag(Ridge(high, 0.69), 695, pale, 11.3, 0.15, "ffcc6a")

    def far(x, y):
        d = abs(x - SX)
        c = ramp(
            [
                (0, "ffc150"),
                (56, "ffab4c"),
                (162, "f18959"),
                (285, "b86568"),
                (433, "a36170"),
                (740, "a36a84"),
            ],
            d,
        )
        return mix(c, tint(c, 20, -3, 11), sat((y - 568) / 120) * 0.54)

    crag(Ridge(FAR, 0.58), 697, far, 10.8, 0.47, "ffc67b")
    for x, y, L, w, c in [
        (521, 672, 294, 9, "ffd36a"),
        (479, 687, 373, 10, "ffda79"),
        (668, 607, 220, 27, "fbc585"),
        (326, 630, 240, 14, "ffb567"),
        (583, 643, 125, 5, "ffd56d"),
        (421, 661, 190, 21, "ffac66"),
    ]:
        for i in range(5):
            dash(
                G(x, L * 0.21),
                G(y, w * 0.33),
                U(0.45, 1) * L,
                U(-1, 1),
                w * U(0.44, 1.5),
                c,
                0.32,
                choice([WASH, DRY, FILBERT]),
            )

    def rear(x, y):
        d = abs(x - SX)
        a = ramp(
            [
                (0, "ffb54e"),
                (65, "fc9250"),
                (139, "e17652"),
                (246, "a55c70"),
                (389, "836182"),
                (670, "695a78"),
            ],
            d,
        )
        b = ramp(
            [
                (0, "ffcc4b"),
                (119, "ff9d56"),
                (249, "ed986f"),
                (327, "c08380"),
                (589, "a38193"),
                (841, "967594"),
            ],
            d,
        )
        return mix(a, b, sm((y - 512) / 207))

    for i, profile in enumerate((L_FADE, R_FADE)):
        crag(Ridge(profile, 0.82), 699 + i * 1.7, rear, 11.1, 1.33, "ffb076" if not i else "be898c")
    for x, y, dx, dy, w, c in [
        (299, 588, 13, 34, 7, "f38d5f"),
        (325, 524, 15, 49, 11, "ff9c5c"),
        (305, 489, 20, 32, 7, "ffb359"),
        (389, 627, 16, 33, 6, "ffaa49"),
        (711, 619, 31, -54, 10, "ffa45d"),
    ]:
        for i in range(12):
            f = G(0, 0.28)
            dash(
                x + f * dx + G(0, w * 0.66),
                y + f * dy + G(0, w * 0.5),
                dx * U(0.23, 1),
                dy * U(0.27, 0.8),
                w * U(0.21, 1.15),
                var(c, 6),
                U(0.15, 0.44),
                choice([SPLIT, HOG, DRY]),
                b=U(-1, 2),
            )


def wall_colour(x, y):
    # Low, warm reflected light is restricted to the gap between cliffs.
    haze = sm((y - 440) / 310)
    if x < SX:
        c = ramp(
            [
                (0, "ffc152"),
                (95, "ef7952"),
                (177, "b3535a"),
                (246, "8f5062"),
                (337, "634668"),
                (470, "383964"),
                (570, "2d3761"),
            ],
            abs(x - SX),
        )
        foot = ramp(
            [(0, "ffa73f"), (137, "fd9156"), (280, "b27374"), (448, "70648a"), (558, "4f557a")],
            abs(x - SX),
        )
    else:
        c = ramp(
            [
                (0, "ffb549"),
                (87, "eb8347"),
                (185, "c9595a"),
                (277, "975062"),
                (411, "644867"),
                (730, "454573"),
                (841, "3f466d"),
                (980, "2e3b62"),
                (1120, "334365"),
            ],
            x - SX,
        )
        foot = ramp(
            [
                (0, "ffc063"),
                (130, "ff9e53"),
                (230, "d77d61"),
                (352, "b36d77"),
                (534, "925e76"),
                (690, "786783"),
                (811, "705d77"),
                (985, "495475"),
            ],
            x - SX,
        )
    return mix(c, foot, haze)


def mid_rocks():
    stage(
        "Cliffs in shadow",
        "Ultramarine and violet define the upright rock faces. Warm dry strokes graze the ridges.",
        5310,
    )
    for profile, y in [(L_MID, 709), (R_MID, 712)]:
        crag(Ridge(profile, 1.35), y, wall_colour, 17, 2.2, "cb8279" if y == 709 else "967385")


def cliff_plane(points, w, c, e, n, strength=0.78, grit=6):
    """One articulated slab. Start with the large planar change of value,
    then describe the smaller planes in the same direction of descent."""
    # points is a polyline down the slab.
    count = max(2, int(n * 0.22))
    for i in range(count):
        width = U(0.31, 1.06) * w
        offset = G(0, w * 0.16)
        mark(
            [off(p, offset + G(0, w * 0.1), G(0, w * 0.13)) for p in points],
            width,
            var(c, grit, grit * 0.7),
            strength * U(0.32, 0.74),
            choice([SPLIT, BRIGHT, DRY, FILBERT]),
            [U(0.15, 0.82), 1, U(0.08, 0.67)],
            var(e, grit, grit * 0.55),
            wet=0.12,
        )
    for i in range(n):
        t = U(0.01, 0.91)
        z = U(0.045, 0.37)
        p = at(points, t)
        q = at(points, t + z)
        off0 = G(0, w * 0.29)
        off1 = G(0, w * 0.14)
        p = off(p, off0, off1)
        q = off(q, off0 + G(0, w * 0.16), off1 + G(0, w * 0.15))
        hue = var(mix(c, e, t), grit * 1.43, grit)
        m = U(0.036, 0.33) * w
        mark(
            [p, jitter(interp(p, q, U(0.3, 0.74)), m * 0.59), q],
            m,
            hue,
            strength * U(0.27, 1),
            choice([SPLIT, DRY, KNIFE, HOG, FILBERT, BRIGHT]),
            [U(0.11, 1.12), 1, U(0.07, 0.95)],
            var(mix(c, e, t + z), grit),
            wet=0.14,
        )


def vegetation(profile, n, scale, col, shade, light, lit=0.24):
    """Masses of foliage with a windward edge. Keep them in clumps."""
    for _ in range(n):
        x, y = at(profile, U(0, 1))
        x += G(0, scale * 0.43)
        y += G(0, scale * 0.51)
        s = scale * U(0.19, 1.25)
        angle = U(-0.57, 0.48)
        c = var(mix(col, shade, U(0.1, 1)), 6, 5)
        dash(
            x,
            y,
            s * U(0.64, 2.77),
            angle * s,
            s,
            c,
            0.86,
            choice([HOG, BRIGHT, SPLIT]),
            var(col),
            b=G(0, 0.21 * s),
        )
        if s > 0.76 * scale:
            for k in range(ri(3, 7)):
                xx, yy = G(x, s * 0.64), y + U(-0.63, 0.32) * s
                w = s * U(0.08, 0.39)
                u = choice([light if random() < lit else col, c, col])
                dash(
                    xx,
                    yy,
                    U(0.82, 3.63) * w,
                    G(0, 0.6 * w),
                    w,
                    var(u, 6),
                    U(0.41, 0.92),
                    choice([HOG, KNIFE, FILBERT, SPLIT]),
                    b=U(-0.3, 0.1) * w,
                )


def pine(x, y, h, c, light, bend=0):
    """A wind-bent pine in silhouette. Branch tiers thin towards the crown."""
    top = off((x, y), bend * h, -h)
    mark(
        [(x, y), off((x, y), bend * h * 0.23, -h * 0.55), top],
        h * 0.058,
        c,
        0.91,
        LINER,
        [1, 0.63, 0.22],
    )
    for i in range(5):
        t = U(0.62, 1)
        p = interp((x, y), top, t)
        ell = h * (1 - t) * U(0.36, 0.94)
        q = off(p, choice([-1, 1]) * ell, -0.05 * h)
        mark([off(p, 0, h * 0.1), q], 0.032 * h, c, 0.87, LINER)
        width = h * U(0.13, 0.28)
        for j in range(ri(3, 6)):
            xx, yy = jitter(q, width * 0.45)
            wid = width * U(0.28, 0.64)
            dash(
                xx,
                yy,
                U(0.3, 1.4) * width,
                U(-0.07, 0.07) * h,
                wid,
                var(c, 5),
                0.95,
                choice([FILBERT, HOG, BRIGHT]),
            )
            if random() < 0.22:
                dash(xx - 0.14 * wid, yy - 0.47 * wid, wid, 0.1 * wid, wid * 0.29, light, 0.64, KNIFE)


def cliffwork():
    seed(6533)
    # The distant west wall. Gold catches only a few of these facets.
    for row in [
        ([(-13, 339), (33, 440), (136, 553), (200, 645)], 94, "2d3258", "755678", 51),
        ([(25, 335), (71, 434), (76, 496), (147, 590)], 45, "794860", "694472", 56),
        ([(35, 373), (54, 482), (116, 564), (226, 681)], 49, "292c4c", "895271", 43),
        ([(72, 400), (94, 502), (101, 552)], 25, "c86058", "7c526a", 30),
        ([(89, 429), (115, 498), (140, 550), (159, 608)], 30, "ad5360", "91506a", 24),
        ([(124, 473), (140, 528), (139, 561)], 21, "e17352", "a15a67", 26),
        ([(171, 503), (193, 522), (224, 622), (247, 664)], 43, "d4695e", "905168", 34),
        ([(190, 518), (186, 595), (219, 654)], 30, "643757", "aa6567", 25),
        ([(225, 523), (250, 568), (266, 628)], 24, "ff7f47", "c06665", 32),
        ([(267, 612), (299, 644), (363, 691)], 31, "e57255", "ef8a5b", 27),
        ([(287, 656), (323, 689), (382, 697)], 27, "a34854", "ee8460", 25),
    ]:
        cliff_plane(*row)
    # The shoulder nearest the sun, dry over wet.
    for path, c in [
        ([(10, 312), (52, 338), (67, 357), (89, 406), (120, 457), (154, 481)], "ff8e50"),
        ([(191, 497), (217, 513), (236, 526), (255, 568)], "ff9c48"),
    ]:
        cliff_plane(path, 10, c, "ea6c40", 33, 0.74)
    vegetation(
        [
            (-20, 301),
            (14, 310),
            (44, 326),
            (65, 349),
            (88, 392),
            (100, 398),
            (113, 431),
            (139, 453),
            (157, 470),
        ],
        88,
        9,
        "3f3354",
        "653449",
        "f27743",
        0.37,
    )
    vegetation(
        [(159, 499), (178, 493), (191, 483), (211, 505), (235, 511), (264, 556)],
        55,
        7,
        "77384e",
        "a34852",
        "fc8c3f",
        0.45,
    )
    vegetation(
        [
            (172, 563),
            (202, 594),
            (241, 610),
            (263, 630),
            (271, 626),
            (280, 639),
            (318, 676),
            (347, 688),
        ],
        66,
        9,
        "673953",
        "8e4052",
        "fa7c39",
        0.42,
    )
    for x, y, h in [
        (38, 331, 16),
        (49, 332, 21),
        (59, 350, 14),
        (120, 451, 14),
        (193, 490, 13),
        (219, 518, 12),
    ]:
        pine(x, y, h, "603952", "f69649", U(0.04, 0.34))
    # Across the sound. Blue reflected light inside the fissures.
    for row in [
        ([(1468, 209), (1453, 303), (1433, 362), (1314, 502)], 43, "744960", "7b6686", 43),
        ([(1478, 216), (1462, 296), (1472, 378), (1423, 479)], 59, "2c3359", "58628c", 68),
        ([(1503, 274), (1517, 357), (1460, 478)], 42, "494265", "495674", 37),
        ([(1473, 249), (1497, 288), (1482, 309), (1450, 416)], 21, "767393", "547398", 23),
        ([(1444, 238), (1430, 298), (1447, 301), (1386, 420)], 32, "a25d67", "515580", 39),
        ([(1438, 219), (1441, 266), (1411, 311), (1406, 370)], 22, "d6755b", "786284", 47),
        ([(1424, 272), (1420, 335), (1364, 417), (1349, 510)], 32, "5f466c", "8e687c", 47),
        ([(1411, 311), (1397, 347), (1388, 414), (1334, 492)], 32, "ae625f", "52658c", 36),
        ([(1362, 325), (1373, 383), (1346, 471), (1285, 569)], 39, "4d4164", "566086", 33),
        ([(1350, 312), (1336, 345), (1324, 411), (1238, 520)], 31, "d47055", "735c7a", 31),
        ([(1338, 351), (1312, 422), (1284, 484)], 18, "f49663", "6a5678", 25),
        ([(1362, 389), (1338, 444), (1310, 450), (1298, 515)], 19, "5c6d91", "477092", 22),
        ([(1391, 414), (1359, 483), (1262, 557), (1208, 682)], 69, "263a65", "6c5a77", 43),
        ([(1568, 323), (1599, 279), (1625, 273)], 32, "af5757", "513356", 20),
    ]:
        cliff_plane(*row)
    for row in [
        ([(1429, 251), (1412, 306), (1395, 326)], 12, "ff9c58", "c86961", 26),
        ([(1442, 229), (1448, 207), (1464, 202)], 13, "fa9454", "d86952", 17),
        ([(1347, 317), (1324, 344), (1312, 387)], 10, "ff8a55", "ae6261", 19),
        ([(1487, 227), (1510, 281), (1513, 313)], 13, "365583", "34718c", 19),
    ]:
        cliff_plane(*row)
    for path, sz, count in [
        (
            [
                (1380, 354),
                (1393, 311),
                (1404, 306),
                (1419, 258),
                (1436, 243),
                (1448, 198),
                (1462, 189),
                (1482, 197),
                (1499, 221),
                (1497, 249),
                (1520, 254),
            ],
            9,
            102,
        ),
        (
            [(1264, 439), (1288, 401), (1306, 357), (1321, 343), (1330, 337), (1355, 304), (1370, 340)],
            8.6,
            75,
        ),
        (
            [(1374, 446), (1398, 393), (1417, 398), (1448, 326), (1471, 308), (1482, 281), (1518, 268)],
            12,
            69,
        ),
    ]:
        vegetation(path, count, sz, "2e3255", "544363", "ec814e", 0.36)
    for x, y, h in [
        (1441, 213, 19),
        (1456, 194, 24),
        (1465, 192, 11),
        (1486, 207, 14),
        (1425, 251, 17),
        (1356, 312, 17),
        (1347, 317, 15),
    ]:
        pine(x, y, h, "393252", "f5975b", -0.21)
    # Open the lower slopes out in milky air.
    for xx, yy, d, w, c in [
        (111, 643, 383, 66, "757da2"),
        (173, 658, 262, 31, "d89289"),
        (717, 634, 310, 38, "ffb973"),
        (775, 667, 427, 26, "efae81"),
        (316, 675, 323, 21, "ffac60"),
        (1332, 523, 404, 62, "a6849e"),
        (1353, 574, 562, 92, "6a8ea7"),
        (1166, 638, 559, 52, "c59596"),
        (1428, 661, 536, 75, "977e9a"),
    ]:
        for i in range(12):
            x, y = G(xx, d * 0.14), G(yy, w * 0.31)
            dash(
                x,
                y,
                U(0.29, 0.83) * d,
                U(-0.39, 0.24) * w,
                w * U(0.24, 1.4),
                var(c, 5),
                U(0.08, 0.31),
                choice([MOP, WASH, DRY]),
                p=[0.09, 1, 0.1],
                b=U(-0.12, 0.17) * w,
            )
    # The last distinct ridge before the shoreline.
    for path, c, e in [
        ([(7, 513), (117, 579), (174, 620), (201, 654), (272, 673), (306, 699)], "373057", "ce6970"),
        ([(1501, 421), (1449, 478), (1358, 551), (1294, 581), (1178, 699)], "233958", "495278"),
    ]:
        cliff_plane(path, 47, c, e, 38, 0.43)
    # Set the trees into the folds, and rub some of the ridges back into the air.
    for path, w, c, e in [
        ([(1479, 210), (1451, 250), (1454, 281), (1432, 289), (1409, 351)], 17, "473452", "9c6767"),
        ([(1480, 213), (1501, 286), (1474, 314), (1460, 367)], 25, "212c4d", "444368"),
        ([(1452, 299), (1439, 393), (1402, 414), (1371, 481)], 37, "373861", "575375"),
        ([(1367, 339), (1360, 364), (1342, 397), (1327, 402), (1307, 458)], 18, "2f385b", "665179"),
        ([(1344, 328), (1325, 377), (1315, 395), (1277, 431)], 10, "ea8665", "9a5564"),
        ([(1530, 282), (1542, 311), (1609, 287), (1570, 432)], 41, "293657", "3b5279"),
        ([(1365, 469), (1334, 500), (1299, 511), (1218, 597)], 29, "6f7191", "87687b"),
        ([(14, 324), (54, 383), (65, 462), (97, 513)], 36, "2b3253", "553451"),
        ([(85, 421), (88, 460), (111, 491), (148, 522)], 16, "a94d51", "bc6360"),
        ([(159, 506), (172, 555), (187, 593), (243, 651)], 34, "502c54", "8b4e61"),
        ([(94, 522), (175, 592), (220, 663), (299, 710)], 32, "39305a", "b55c6d"),
        ([(238, 627), (275, 679), (301, 677), (356, 701)], 24, "884355", "bd6265"),
        ([(259, 625), (320, 657), (354, 685)], 15, "c06458", "d4775d"),
    ]:
        cliff_plane(path, w, c, e, 22, 0.67)
    for x, y, w, h, c in [
        (23, 348, 40, 49, "372747"),
        (83, 428, 28, 45, "412e50"),
        (188, 536, 23, 45, "72384d"),
        (248, 629, 28, 33, "683750"),
        (316, 673, 33, 24, "ad5556"),
        (1470, 236, 16, 43, "212a4a"),
        (1443, 330, 35, 60, "39395b"),
        (1374, 372, 25, 53, "34395a"),
        (1524, 308, 28, 55, "273258"),
    ]:
        for i in range(27):
            xx = G(x, w * 0.58)
            yy = G(y, h * 0.38)
            if yy < piece(R_MID if x > SX else L_MID, xx) - 3:
                continue
            si = U(1.5, w * 0.43)
            dash(
                xx,
                yy,
                U(1, 2.64) * si,
                G(0, si * 0.89),
                si,
                var(c, 6),
                U(0.31, 0.84),
                choice([DRY, HOG, SPLIT, FILBERT]),
            )
    for i in range(64):
        x = U(0, 319) if i % 2 else U(1200, 1640)
        y = U(592, 710) if x < SX else U(425, 670)
        if x > 280 and x < 457 and y < 660:
            continue
        hue = "ffac69" if 186 < x < SX else "a98ca4" if x < 186 else "7d8eb4"
        length = U(57, 238)
        dash(
            x,
            y,
            length,
            G(0, 7),
            U(12, 73),
            var(hue),
            U(0.08, 0.29),
            choice([WASH, DRY, MOP]),
            p=[0.22, 1, 0.09],
            b=G(0, 6),
        )
