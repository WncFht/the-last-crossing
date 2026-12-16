"""The sound. Strokes get wider with the distance below the horizon. Several
rolling fronts interrupt the vertical paths of reflected sunlight and sail."""

from layout import *


def waterline(x):
    return piece(
        [(0, 707), (325, 709), (414, 705), (456, 700), (573, 699), (663, 705), (830, 706), (1600, 709)],
        x,
    )


def deep(x, y):
    # Lighter sky and cliffs broken into the upper reaches.
    sea = ramp(
        [
            (690, "b38383"),
            (727, "8d6e81"),
            (758, "777489"),
            (801, "4a7482"),
            (854, "276579"),
            (941, "16475f"),
            (1016, "0e4457"),
            (1120, "0d3449"),
            (1220, "0c273f"),
        ],
        y,
    )
    cyan = exp(-(((x - 391) / 506) ** 2) - ((y - 953) / 266) ** 2)
    sea = mix(sea, "026b73", 0.43 * cyan)
    # Cool in the shadow of each headland.
    shade = sm((abs(x - 684) - 337) / 341) * exp(-(((y - 728) / 157) ** 2))
    sea = mix(sea, "192747", shade * 0.94)
    depth = y - 700
    d = abs(x - SX + depth * 0.063)
    warmth = ramp(
        [
            (0, "ffc871"),
            (50, "ff9b51"),
            (115, "f38043"),
            (200, "ca6741"),
            (350, "a64532"),
            (500, "b7412f"),
        ],
        depth,
    )
    amb = exp(-((d / (180 + depth * 0.36)) ** 2))
    sea = mix(sea, "ff9563", exp(-(((x - SX) / 292) ** 2) - ((y - 693) / 64) ** 2) * 0.75)
    sea = mix(sea, warmth, amb * lerp(0.97, 0.21, sm(depth / 294)))
    return sea


def roll(x, y):
    return (
        0.54 * sin(0.012 * x + 0.051 * y)
        + 0.28 * sin(0.034 * x - 0.161 * y)
        + 0.19 * sin(0.09 * x + 0.111 * y)
    )


def sea_ground():
    stage(
        "The sound",
        "Pigment from the sky and cliffs is carried down into the water. The first marks are broad and very wet.",
        2111,
    )
    # Begin at the bottom and cut the horizon in last.
    y = 1247
    while y >= 695:
        w = 6 + 0.070 * (y - 700)
        x = -97
        while x < W + 37:
            d = U(124, 315)
            x0 = x - U(39, 99)
            x1 = x + d + U(32, 80)
            yy = y + waterline((x + x1) * 0.5) - 700
            p = [U(0.79, 1.14), 1, U(0.81, 1.12)]
            wet = U(0.02, 0.13)
            c = var(deep(x0 + 65, yy), 3, 3)
            e = var(deep(x1 - 41, yy), 4, 4)
            dash(
                (x0 + x1) * 0.5,
                yy,
                x1 - x0,
                U(-0.42, 0.42) * w,
                w * 1.47,
                c,
                0.99,
                choice([WASH, FILBERT, FILBERT]),
                e,
                p=p,
                b=U(-0.27, 0.27) * w,
                wet=wet,
            )
            x += d
        y -= w * 0.43
    for i in range(420):
        x = U(-38, 1632)
        y = U(waterline(x) + 3, 1235)
        t = (y - HZ) / 500
        c = var(deep(x, y), 9, 9)
        n = U(54, 282) * (0.52 + t)
        w = U(4, 24) * (0.35 + t)
        dy = G(0, 0.027 * n)
        dash(
            x,
            y,
            n,
            dy,
            w,
            c,
            U(0.28, 0.69),
            choice([BRIGHT, WASH, FILBERT, DRY, SPLIT]),
            var(c, 7, 7),
            b=G(0, 0.18 * w),
            wet=0.17,
        )
    for i in range(470):
        y = U(700, 799)
        x = U(-40, 1640)
        if y < waterline(x):
            continue
        t = y - 690
        w = U(0.72, 4.8) * (0.59 + t * 0.008)
        n = U(8, 86) + 0.4 * t
        c = var(deep(x, y), 16, 9)
        dash(
            x,
            y,
            n,
            G(0, w * 0.35),
            w,
            c,
            U(0.34, 0.82),
            choice([BRIGHT, FILBERT, SPLIT, KNIFE]),
            b=G(0, w * 0.15),
        )
    for j in range(181):
        x = U(104, 981)
        y = U(694, 750)
        d = abs(x - SX)
        c = ramp([(0, "ffdf81"), (96, "ffbd5a"), (180, "ff9b53"), (313, "d17574"), (436, "b29492")], d)
        dash(
            x,
            y,
            U(13, 149),
            G(0, 0.67),
            U(1, 6.4),
            var(c),
            U(0.27, 0.78),
            choice([FILBERT, WASH, BRIGHT, DRY]),
            p=[0.15, 0.97, 0.27],
        )

    # Two slips of land lost in the haze, showing between the lower ropes.
    seed(1837)
    for path, c, w in [
        (
            [
                (885, 699),
                (911, 695),
                (959, 685),
                (998, 681),
                (1017, 677),
                (1040, 679),
                (1081, 667),
                (1175, 657),
                (1241, 621),
            ],
            "86657b",
            8,
        ),
        (
            [
                (1015, 701),
                (1050, 697),
                (1078, 689),
                (1101, 686),
                (1118, 687),
                (1148, 681),
                (1203, 662),
                (1235, 634),
            ],
            "5f5370",
            6,
        ),
    ]:
        for x in range(path[0][0], path[-1][0], 3):
            yy = piece(path, x) + G(0, 1.28)
            h = 703 - yy
            line(
                x,
                yy,
                x - U(-1, 11),
                yy + h,
                U(0.73, 1.25) * w,
                var(c, 6),
                U(0.34, 0.67),
                choice([HOG, FILBERT, BRIGHT]),
                [0.69, 1, 0.57],
                mix(c, "d99386", 0.32),
                bend=G(0, 0.6),
            )
    # Lay vapour sideways across those upright strokes, losing their feet.
    for j in range(56):
        x = U(890, 1260)
        y = G(687 - 12 * sm((x - 981) / 180), 8.6)
        d = U(75, 294)
        c = mix("f1ac8c", "a98f9f", sm((x - 836) / 287))
        dash(
            x,
            y,
            d,
            G(-4.4, 3.2),
            U(9, 37),
            var(c, 5),
            U(0.07, 0.23),
            choice([MOP, WASH, DRY]),
            p=[0.14, 1, 0.16],
            b=G(0, 2.6),
        )
    for j in range(137):
        x = U(860, 1230)
        y = G(701, 4)
        d = U(15, 98)
        c = mix("fac789" if j % 3 == 0 else "a67f88", "534b6b", sm((x - 823) / 390))
        dash(
            x,
            y,
            d,
            G(0, 0.7),
            U(0.93, 4.4),
            var(c, 8),
            U(0.12, 0.48),
            choice([WASH, HOG, SPLIT, BRIGHT]),
            p=[0.2, 1, 0.23],
        )


def state(x, y):
    """A small group of interfering swells. At the back of the bay the
    wave train is compressed by perspective into very short strokes."""
    t = max(0.011, (y - 692) / 510)
    step = 0.149 + t**0.89
    length = 36 + 87 * t
    h = 1.41 + 12.8 * t**1.23
    return t, step, length, h


def pigment(x, y, light):
    distance = abs(x - SX + (y - HZ) * 0.057)
    s = deep(x, y)
    amount = sm((y - 712) / 189)
    near = sat(0.52 * cos(0.020 * x + 0.017 * y) + 0.31 * sin(0.041 * x - 0.033 * y) + 0.4)
    if light:
        c = ramp(
            [
                (707, "fed39e"),
                (739, "e4937f"),
                (801, "b49098"),
                (872, "59999e"),
                (935, "257e8e"),
                (1034, "0f7181"),
                (1200, "185574"),
            ],
            y,
        )
        c = mix(c, "16aa9e", near * 0.73 * amount)
        c = mix(c, "749ac2", (0.27 + 0.26 * roll(x, y)) * amount)
        if x > 1072:
            c = mix(c, "647fb0", 0.39)
        glow = exp(-((distance / (125 + 0.22 * (y - HZ))) ** 2))
        c = mix(c, ramp([(699, "ffde7c"), (777, "ff9c60"), (915, "f47643"), (1200, "c46940")], y), glow)
        return mix(s, c, 0.71)
    else:
        shade = mix("22233f", "04192c", amount)
        shade = mix(shade, "073b49", near * 0.67 * amount)
        return mix(s, shade, 0.35 + amount * 0.46)


def crown(x, y, d, h, tilt, n=5, high=True):
    """Return a sweep with a steep leading shoulder, then a longer descent."""
    sign = choice((-1, 1))
    trough = U(0.23, 0.81)
    if high:
        envelope = choice(
            [
                [0, 0.31, -0.45, -0.55, -0.31, 0.13, 0.11],
                [0.17, -0.12, -0.74, -1.03, -0.57, 0.02, 0.22],
                [0.13, 0.37, 0.11, -0.31, -0.36, -0.04, 0.06],
                [-0.12, -0.25, -0.73, -0.53, -0.38, 0.20, 0.47],
            ]
        )
    else:
        envelope = [0, 0.03, 0.26, 0.24, 0.09, -0.16, 0.02]
    if sign == 1:
        envelope = list(reversed(envelope))
    pts = []
    for i in range(n):
        t = i / (n - 1)
        z = 6 * t
        j = min(5, int(z))
        a = lerp(envelope[j], envelope[j + 1], z - j)
        pts.append((x + d * (t - 0.5), y + tilt * d * (t - 0.5) + h * (a * trough + G(0, 0.076))))
    return pts


def current():
    stage(
        "Wind on water",
        "The wave faces are laid in with the broad edge. On the turn of the wrist the lighter load describes each crest.",
        8747,
    )
    # Wide shadow beneath the surface on the low right, cool green at the left.
    for x, y, L, w, c, rise in [
        (132, 934, 604, 138, "15495b", -45),
        (44, 1092, 623, 152, "00676e", 52),
        (337, 1190, 489, 71, "0a2841", -74),
        (1477, 885, 502, 145, "234363", -36),
        (1311, 1019, 615, 125, "095464", 47),
        (951, 948, 647, 158, "0d1d35", 17),
        (909, 1201, 809, 175, "131831", -97),
    ]:
        for i in range(10):
            l = U(0.36, 1)
            dash(
                G(x, L * 0.17),
                G(y, w * 0.27),
                L * l,
                rise * l + G(0, w * 0.18),
                U(0.23, 1) * w,
                var(c),
                U(0.19, 0.52),
                choice([WASH, DRY, FILBERT]),
                p=[0.17, 1, 0.08],
                b=G(0, w * 0.22),
            )
    # Arrange the principal swells in families. No two are identical.
    y = 711
    while y < 1278:
        t, step, length, h = state(500, y)
        x = -length
        stride = U(0.67, 1.65)
        while x < 1649:
            x += length * U(0.57, 1.44)
            yy = y + h * (1.86 * roll(x * 0.55, y * 0.59) + G(0, 0.59))
            if yy < 730 and x < 270 or yy < 745 and x > 1173:
                continue
            l = length * U(0.97, 2.74)
            w = h * U(0.67, 1.93)
            tilt = G(0, 0.014 + 0.056 * t) + (0.063 * t) * sin(0.011 * x + 0.029 * y)
            pts = crown(x, yy, l, w, tilt, ri(5, 8))
            shade = var(pigment(x, yy, False), 5.2, 3.3)
            light = var(pigment(x, yy, True), 9, 6)
            if random() < 0.29:
                light = mix(light, shade, U(0.21, 0.62))
            mark(
                [off(p, G(0, w * 0.16), 0.64 * w + G(0, w * 0.21)) for p in pts],
                w * U(1.21, 2.33),
                shade,
                U(0.59, 0.96),
                choice([FILBERT, BRIGHT, SPLIT]),
                [U(0.09, 0.65), 1, U(0.67, 1.32), U(0.04, 0.56)],
                var(mix(shade, deep(x, yy), 0.39)),
                wet=0.11,
                smooth=2,
            )
            brow = U(0.35, 1.09)
            mark(
                pts,
                w * brow,
                light,
                U(0.41, 0.82),
                choice([FILBERT, BRIGHT, DRY, SPLIT]),
                [U(0.08, 0.72), U(0.71, 1.28), U(0.51, 1.26), U(0.07, 0.62)],
                var(light),
                wet=0.15,
                smooth=2,
            )
            for j in range(ri(0, 3)):
                tt = U(0.04, 0.79)
                part = U(0.12, 0.42)
                q = G(0, w * 0.38)
                way = [
                    off(at(pts, tt + part * t), G(0, w * 0.16), q + G(0, w * 0.11)) for t in (0, 0.5, 1)
                ]
                mark(
                    way,
                    w * U(0.1, 0.49),
                    tint(light, G(8, 12), G(0, 8)),
                    U(0.36, 0.87),
                    choice([KNIFE, BRIGHT, SPLIT, DRY]),
                    [U(0.12, 0.86), 1, U(0.09, 0.77)],
                )
        y += h * stride * 1.21
    # Flatten the waves that are further away and lose their hard edges.
    for i in range(860):
        x = U(-29, 1625)
        y = 701 + 215 * random() ** 1.53
        if y < waterline(x) or y < 734 and x < 267 or y < 749 and x > 1111:
            continue
        t, s, l, h = state(x, y)
        w = U(0.24, 1.17) * h
        d = U(0.35, 2.84) * l
        c = var(pigment(x, y, random() < 0.58), 11, 7)
        dash(
            x,
            y,
            d,
            G(0, 0.36 * h),
            w,
            c,
            U(0.27, 0.85),
            choice([DRY, BRIGHT, SPLIT, KNIFE, FILBERT]),
            p=[U(0.22, 0.94), 1, U(0.07, 0.75)],
            b=G(0, w * 0.41),
        )
    # Big interruptions across the foreground create one continuous body of water.
    for path, w, c, e in [
        (
            [(-65, 885), (24, 890), (72, 904), (155, 909), (202, 904), (257, 907)],
            17,
            "18253e",
            "065160",
        ),
        ([(-22, 947), (22, 946), (81, 938), (167, 949), (218, 951)], 24, "09273b", "144e63"),
        (
            [(-61, 991), (61, 990), (102, 1009), (144, 1015), (224, 1026), (319, 1012)],
            23,
            "04505e",
            "096977",
        ),
        ([(-28, 1064), (67, 1045), (161, 1052), (232, 1074), (301, 1065)], 36, "0a1f33", "0b3848"),
        (
            [(25, 1138), (95, 1142), (176, 1157), (237, 1160), (309, 1148), (409, 1163)],
            38,
            "0b2436",
            "0e2339",
        ),
        (
            [(161, 1195), (261, 1178), (333, 1180), (409, 1199), (484, 1206), (584, 1196)],
            37,
            "184152",
            "0c152b",
        ),
        ([(602, 979), (669, 992), (717, 991), (752, 981), (849, 1005)], 23, "086476", "0d253d"),
        (
            [(1041, 1172), (1160, 1176), (1276, 1145), (1354, 1147), (1452, 1151), (1601, 1119)],
            39,
            "0a1732",
            "055562",
        ),
        (
            [(1093, 1104), (1214, 1115), (1366, 1088), (1513, 1083), (1609, 1107)],
            26,
            "0e3147",
            "097078",
        ),
        (
            [(1224, 1000), (1321, 1014), (1362, 1013), (1447, 991), (1553, 978), (1629, 975)],
            27,
            "082238",
            "123b53",
        ),
        ([(1274, 925), (1378, 925), (1489, 903), (1547, 895), (1642, 907)], 16, "091a36", "164461"),
        (
            [(1297, 847), (1355, 852), (1426, 846), (1464, 846), (1523, 836), (1617, 837)],
            12,
            "182943",
            "0d203c",
        ),
    ]:
        mark(path, w, c, 0.87, FILBERT, [0.11, 0.82, 1.21, 0.92, 0.15], e, wet=0.17, smooth=3)
        for _ in range(8):
            t = U(0, 0.85)
            a = at(path, t)
            b = at(path, t + U(0.1, 0.35))
            shift = G(0, w * 0.38)
            cc = var(mix(c, e, t), 6, 7)
            mark(
                [
                    off(a, 0, shift),
                    off(interp(a, b, 0.5), 0, shift + G(0, w * 0.14)),
                    off(b, 0, shift + G(0, w * 0.18)),
                ],
                U(0.14, 0.62) * w,
                cc,
                U(0.46, 0.83),
                choice([BRIGHT, HOG, SPLIT]),
                [0.11, 1, U(0.09, 0.78)],
                var(cc),
            )
    # The broken cool reflection of high sky, in side light.
    for i in range(550):
        x = U(-34, 1646)
        y = U(804, 1231)
        t, z, l, h = state(x, y)
        n = l * U(0.33, 1.1)
        w = h * U(0.17, 0.69)
        c = mix(
            pigment(x, y, True),
            choice(["8c95af", "4bb7af", "4381a3", "447781", "168794"]),
            U(0.05, 0.41),
        )
        path = crown(x, y, n, h * U(0.23, 0.81), G(0, 0.018 + t * 0.067), ri(3, 6), random() < 0.46)
        mark(
            path,
            w,
            var(c),
            U(0.26, 0.75),
            choice([KNIFE, SPLIT, BRIGHT, DRY, FILBERT]),
            [U(0.14, 0.78), 1, U(0.09, 0.46)],
            tint(c, G(0, 9), G(0, 7)),
            wet=0.11,
            smooth=2,
        )


def column(y):
    d = y - 696
    x = SX - 0.107 * d + (4 + d * 0.051) * sin(0.036 * d) + (0.037 * d) * sin(0.117 * d)
    width = 42 + d * 0.21 + 19 * sin(0.047 * d + 0.31) + d * 0.031 * cos(0.081 * d)
    return x, width


def glitter(x, y, d, w, c, e=None, opacity=0.97, b=0.22, tilt=0, mode=KNIFE):
    """Break a thick short reflection by alternately scraping and loading."""
    if e == None:
        e = c
    a = U(0.24, 0.75)
    z = w * G(0, b)
    path = [
        (x - d * 0.5, y - tilt * d * 0.5),
        (x - d * 0.24, y + z * 0.7 - tilt * d * 0.24),
        (x + d * (a - 0.5), y + z + tilt * d * (a - 0.5)),
        (x + d * 0.5, y + tilt * d * 0.5 + G(0, w * b * 0.42)),
    ]
    mark(
        path,
        w,
        c,
        opacity,
        mode,
        [U(0.29, 0.91), U(0.74, 1.28), U(0.73, 1.13), U(0.08, 0.87)],
        e,
        wet=U(0.01, 0.08),
    )


def gold():
    stage(
        "Broken gold",
        "Start with an amber stain, cut into it with blue, then set short strokes of cadmium orange and pale yellow on the ridges.",
        6564,
    )
    # Broad saffron stain. It loses strength as the viewing angle steepens.
    for k in range(172):
        y = U(705, 1239)
        centre, size = column(y)
        x = G(centre, size * 0.6)
        depth = (y - 700) / 497
        d = U(0.79, 2.11) * size
        w = U(18, 49) * (depth + 0.47)
        c = ramp([(0, "ffd959"), (0.29, "ff8c28"), (0.54, "ff7133"), (1, "d23220")], depth)
        dash(
            x,
            y,
            d,
            G(0, 5),
            w,
            var(c),
            U(0.14, 0.37) * (1 - depth * 0.44),
            choice([WASH, MOP, MOP, DRY]),
            p=[0.18, 1, 0.29],
            b=G(0, 0.15 * w),
            wet=0.12,
        )
    # Individual warm faces of the water, painted in distinct tide lines.
    for i in range(574):
        depth = random() ** 1.47
        y = 701 + 523 * depth
        x0, spread = column(y)
        x = G(x0, spread * U(0.53, 1.32))
        t, s, l, h = state(x, y)
        w = h * U(0.43, 1.72)
        flame = ramp(
            [(0, "ffda76"), (0.14, "ffb44b"), (0.5, "ff8129"), (0.81, "f24721"), (1, "be3a28")], depth
        )
        s1 = abs(x - x0) / spread
        flame = mix(flame, "d54938", s1 * 0.29)
        d = l * U(0.24, 1.44)
        hue = var(flame, 14, 10)
        if random() < 0.27:
            hue = mix(hue, "ffbb49", U(0.26, 0.68))
        if random() < 0.28:
            hue = mix(hue, pigment(x, y, True), U(0.28, 0.62))
        pts = crown(x, y, d, w * U(0.46, 1.26), G(0, 0.014 + t * 0.07), ri(3, 6))
        mark(
            pts,
            w,
            hue,
            U(0.36, 0.91) * max(0.28, 1 - 0.25 * s1),
            choice([BRIGHT, SPLIT, HOG, FILBERT]),
            [0.11, 1, U(0.09, 0.71)],
            var(flame),
            wet=U(0.04, 0.17),
            smooth=2,
        )
    # A few larger unbroken streaks near the warm centre.
    for i in range(267):
        t = random() ** 1.66
        y = 699 + t * 536
        center, spread = column(y)
        x = G(center, spread * 0.61)
        w = (3 + 9 * t) * U(0.38, 1.34)
        d = (46 + 83 * t) * U(0.23, 1.25)
        hue = ramp(
            [(0, "ffed8c"), (0.18, "ffcf56"), (0.43, "ff9f2b"), (0.64, "ff8727"), (1, "ec5720")], t
        )
        glitter(
            x,
            y,
            d,
            w,
            var(hue, 11, 8),
            var(mix(hue, "ffee83", U(0.0, 0.5)), 8),
            U(0.54, 0.93),
            0.38 + 0.13 * t,
            G(0, 0.018 + 0.037 * t),
            choice([KNIFE, BRIGHT, FILBERT, HOG]),
        )
    # Cold undersides of waves interrupt the reflection in the foreground.
    for i in range(152):
        t = U(0.05, 1.07) ** 0.72
        y = 698 + t * 528
        x0, size = column(y)
        x = G(x0, size * 0.91)
        wid = (2 + 11 * t) * U(0.21, 1.27)
        n = (36 + 142 * t) * U(0.26, 1.12)
        h = mix(deep(x, y), pigment(x, y, False), 0.73)
        c = mix("a13931", h, sm(0.07 + t * 0.78 + abs(x - x0) * 0.004))
        path = crown(x, y, n, wid * 1.5, U(-0.09, 0.11) * t, ri(4, 6))
        mark(
            path,
            wid,
            c,
            U(0.4, 0.93),
            choice([BRIGHT, FILBERT, SPLIT, HOG]),
            [0.14, 1, 0.3],
            tint(c, 5, 12),
            smooth=2,
        )
    for path, w, c in [
        ([(269, 876), (350, 876), (417, 879), (446, 877)], 5, "24465c"),
        ([(413, 912), (492, 905), (543, 906), (592, 915), (670, 912)], 8, "2b3246"),
        ([(233, 964), (295, 960), (367, 973), (430, 971)], 12, "113448"),
        ([(316, 997), (404, 1002), (436, 1001), (488, 1007), (550, 1003)], 11, "542531"),
        ([(538, 1040), (611, 1035), (678, 1026), (753, 1033)], 16, "103c4d"),
        ([(193, 1055), (241, 1059), (299, 1069), (376, 1060), (438, 1064)], 21, "0c3142"),
        ([(351, 1128), (415, 1122), (461, 1125), (502, 1136), (555, 1141), (610, 1132)], 17, "0c1f37"),
        ([(271, 1167), (364, 1176), (429, 1165), (497, 1174)], 25, "161f36"),
        ([(524, 1204), (604, 1184), (646, 1189), (679, 1188), (751, 1181)], 35, "101d33"),
    ]:
        mark(path, w, c, 0.91, FILBERT, [0.1, 1, 1, 0.14], var(c), smooth=3)
        for i in range(4):
            t = U(0, 0.69)
            a = at(path, t)
            b = at(path, t + U(0.09, 0.37))
            v = G(0.19 * w, 0.42 * w)
            mark(
                [off(a, 1, v), off(b, -1, v + G(0, w * 0.14))],
                w * U(0.09, 0.72),
                var(c),
                U(0.57, 1),
                SPLIT,
                [0.15, 1, 0.19],
            )
    # The shortest, brightest part of the path is painted in families of
    # glints separated by tiny transverse eddies.
    for i in range(130):
        t = random() ** 2.02
        y = 697 + 515 * t
        mid, size = column(y)
        x = G(mid, size * U(0.19, 0.96))
        strength = sat(0.94 - abs(x - mid) * 0.39 / size - t * 0.42 + G(0, 0.13))
        length = (18 + 50 * t) * U(0.41, 1.47)
        height = U(0.93, 2.2) + t * U(2.14, 6.14)
        c = ramp(
            [
                (0, "f86524"),
                (0.26, "ff9520"),
                (0.48, "ffbe2c"),
                (0.66, "ffe15a"),
                (0.81, "fff599"),
                (1, "ffffce"),
            ],
            strength,
        )
        glitter(
            x,
            y,
            length,
            height,
            var(c, 6),
            tint(c, 16, 4),
            U(0.85, 0.99),
            0.39,
            G(0, 0.015 + 0.045 * t),
        )
        for j in range(ri(2, 6)):
            xx = G(x, length * 0.49)
            yy = G(y, height * 1.16)
            if yy < 695:
                continue
            hue = choice([tint(c, 11, 4), mix(c, "ff6e22", 0.22), var(c)])
            glitter(
                xx,
                yy,
                length * U(0.11, 0.75),
                height * U(0.22, 0.93),
                hue,
                opacity=U(0.52, 0.96),
                b=0.39,
                tilt=G(0, 0.018 + t * 0.049),
                mode=choice([BRIGHT, KNIFE, KNIFE, HOG]),
            )
    for i in range(642):
        d = random() ** 1.76
        y = 697 + 506 * d
        mid, size = column(y)
        x = G(mid, size * (0.42 if i % 3 == 0 else 1.06))
        strength = sat(1 - 0.23 * abs(x - mid) / size - d * 0.18 + G(0, 0.16))
        hue = ramp(
            [
                (0, "f9651b"),
                (0.23, "ff9230"),
                (0.5, "ffb62d"),
                (0.7, "ffe24f"),
                (0.85, "fff48b"),
                (1, "ffffd4"),
            ],
            strength,
        )
        w = U(0.66, 2.13) + U(0, 3.76) * d
        length = w * U(0.64, 6.1)
        dash(
            x,
            y,
            length,
            G(0, 0.35 * w),
            w,
            hue,
            U(0.57, 1),
            choice([KNIFE, BRIGHT, LINER]),
            p=[0.48, 1, 0.39],
            wet=0,
        )
    # Large scrapes with bright pigment. The narrower edge takes the light.
    for x, y, d, w, c in [
        (515, 703, 103, 4, "fffbb5"),
        (523, 718, 76, 5, "fff7a1"),
        (497, 729, 34, 4, "ffffda"),
        (477, 744, 48, 2.9, "fffcc2"),
        (531, 755, 59, 3, "fffcb4"),
        (502, 770, 38, 5, "fff790"),
        (470, 792, 65, 4, "ffea76"),
        (561, 801, 46, 4, "fff89c"),
        (445, 824, 43, 4, "fff6a8"),
        (512, 829, 38, 5, "ffe665"),
        (480, 848, 57, 7, "fff367"),
        (466, 868, 28, 6, "fff796"),
        (538, 897, 49, 6, "ffef6d"),
        (578, 884, 39, 4, "ffb92e"),
        (483, 926, 73, 8, "ffbd38"),
        (422, 948, 37, 8, "ffe447"),
        (555, 970, 61, 7, "ffc938"),
        (496, 994, 53, 6, "ffdf4e"),
        (377, 1025, 67, 6, "ff9823"),
        (492, 1046, 56, 9, "ffe345"),
        (473, 1085, 71, 10, "ffaf27"),
        (337, 1102, 64, 6, "ff9526"),
        (526, 1114, 40, 6, "ffb037"),
        (442, 1145, 57, 5, "ff9424"),
        (517, 1177, 47, 9, "ff7519"),
        (388, 1194, 51, 11, "ff9920"),
    ]:
        glitter(x, y, d, w, c, tint(c, -7, -2), 0.98, 0.29)
        for i in range(12):
            xx = G(x, d * 0.46)
            yy = G(y, w * 0.84)
            br = choice([KNIFE, FILBERT, BRIGHT])
            glitter(
                xx,
                yy,
                U(0.04, 0.57) * d,
                U(0.19, 0.83) * w,
                var(c, 8, 9),
                tint(c, 16, 6),
                U(0.51, 0.92),
                0.41,
                G(0, 0.033),
                br,
            )
    # A soft reflection of the glare suspended immediately above the water.
    for _ in range(15):
        x = G(SX, 47)
        y = G(715, 16)
        dash(
            x,
            y,
            U(91, 302),
            G(0, 4),
            U(51, 144),
            "ffd254",
            U(0.055, 0.19),
            MOP,
            p=[0.25, 1, 0.4],
            wet=0.1,
        )


def lantern_path(x, y, span, r, k=1):
    # Irregular, intermittent suggestions of the warmer verticals.
    for i in range(22):
        f = U(0, 1.0) ** 1.61
        xx = G(x, r * (0.34 + f * 1.66))
        yy = y + span * f
        d = U(0.39, 3.23) * (1 + f * 0.92) * r
        w = r * U(0.38, 1.1)
        dash(
            xx,
            yy,
            d,
            G(0, 0.47),
            w,
            choice(["cf3c28", "ff6b25", "d36d37", "b05a45"]),
            U(0.18, 0.42) * k,
            choice([MOP, WASH, DRY, SPLIT]),
            b=G(0, 1.1),
        )
    for i in range(ri(10, 19)):
        f = U(0, 1) ** 1.54
        xx = G(x, r * (0.29 + f * 0.79))
        yy = y + span * f
        w = U(0.51, 0.95) * (0.69 + f * 0.44) * r * 0.61
        n = U(1.2, 6.5) * w
        c = ramp(
            [(0, "ffca67"), (0.28, "fb8b32"), (0.53, "fb8929"), (0.88, "e24920"), (1, "932839")],
            f + G(0, 0.19),
        )
        glitter(
            xx,
            yy,
            n,
            w,
            var(c),
            opacity=U(0.51, 0.96) * k,
            b=0.31,
            tilt=G(0, 0.049),
            mode=choice([KNIFE, BRIGHT, SPLIT]),
        )


def reflected_lights():
    # Shadows of buildings, net poles and trees.
    for x, y, w, h, c in [
        (89, 731, 264, 71, "222236"),
        (198, 727, 148, 51, "54253b"),
        (1291, 738, 261, 63, "44223e"),
        (1464, 748, 223, 97, "212034"),
        (1555, 749, 175, 112, "10182d"),
    ]:
        for i in range(85):
            t = random() ** 1.65
            yy = y + t * h
            xx = G(x, w * 0.34)
            n = w * U(0.051, 0.53)
            wid = U(2.1, 9.4)
            dash(
                xx,
                yy,
                n,
                G(0, 2.3),
                wid,
                var(c),
                U(0.23, 0.78) * (1 - 0.68 * t),
                choice([BRIGHT, SPLIT, FILBERT]),
                b=G(0, 0.27 * wid),
            )
    for x, y, h, w, k in [
        (63, 731, 43, 3, 0.68),
        (108, 734, 29, 3, 0.54),
        (148, 736, 48, 2, 0.36),
        (161, 735, 84, 5, 0.85),
        (186, 733, 63, 3, 0.81),
        (202, 737, 28, 4, 0.48),
        (217, 730, 39, 2, 0.89),
        (1189, 741, 34, 3, 0.5),
        (1221, 742, 30, 3.6, 0.74),
        (1265, 741, 62, 5, 0.69),
        (1290, 741, 45, 2, 0.69),
        (1321, 742, 56, 4, 0.68),
        (1347, 748, 40, 5, 0.62),
        (1366, 742, 103, 7, 0.95),
        (1383, 745, 72, 3, 0.72),
        (1415, 747, 61, 3.5, 0.86),
        (1426, 750, 40, 3, 0.61),
        (1444, 746, 56, 3, 0.86),
        (1473, 748, 110, 6, 0.93),
        (1492, 747, 63, 3, 0.73),
        (1528, 751, 49, 3, 0.69),
        (1545, 748, 105, 5, 0.93),
        (1582, 753, 61, 3.7, 0.72),
    ]:
        lantern_path(x, y, h, w, k)
    for x, y, n in [(148, 768, 318), (1397, 791, 477)]:
        for _ in range(135):
            xx = G(x, n * 0.34)
            yy = G(y, 24)
            if yy < 734 or xx > 950 and yy < 751:
                continue
            c = mix(pigment(xx, yy, True), choice(["2385a3", "2a4a65", "493150"]), 0.61)
            dash(
                xx,
                yy,
                U(9, 87),
                G(0, 1.3),
                U(1, 4.1),
                c,
                U(0.36, 0.72),
                choice([BRIGHT, KNIFE, DRY]),
                b=U(-1.3, 1.3),
            )


def sail_reflection():
    stage(
        "Reflected vermilion",
        "A shadow under the hull. Pulls of reflected red, orange, and wine are separated by the same blue-green swells.",
        19216,
    )
    # A reversed, rippled impression of the hull, deeper at the keel.
    for y in range(868, 1037, 5):
        f = (y - 864) / 178
        s = 291 - 56 * f + G(0, 15)
        xx = 998 + G(0, 15)
        if y < 888:
            s -= 92
        for i in range(3):
            x = xx + G(0, 26)
            q = y + G(0, 5.2)
            ds = U(0.67, 1) * s
            path = [
                (x - ds, q - 18),
                (x - ds * 0.55, q - 3),
                (x, q + 6),
                (x + ds * 0.58, q - 3),
                (x + ds, q - 18),
            ]
            op = U(0.41, 0.84) * (1 - 0.79 * f)
            mark(
                path,
                U(11, 29),
                var("0b1122", 3.4, 4),
                op,
                choice([WASH, FILBERT, SPLIT]),
                [U(0.07, 0.57), 1, 1, 0.91, 0.22],
                var("11122a", 4),
                smooth=2,
            )
    # The sails show where water opens between the reflected darks.
    for x, y, sx, sy, palette, off0 in [
        (735, 971, 32, 58, ["4c1d2f", "962c26", "fc5721"], 26),
        (792, 1070, 43, 126, ["9c2230", "d42f1e", "fe6216", "e4411e"], 9),
        (839, 1186, 56, 111, ["83202d", "bd2422", "fd4a17", "fa6222"], -17),
        (950, 1105, 29, 168, ["491828", "94242a", "591931"], -19),
        (1002, 1168, 81, 126, ["d33222", "a41324", "ff3b15", "7c1c2e"], -31),
        (1106, 1127, 48, 99, ["932236", "c32127", "691325", "fa3c15"], 19),
        (1185, 1071, 60, 109, ["321328", "802137", "a92527"], 6),
    ]:
        for i in range(82):
            Y = G(y, sy * 0.68)
            if Y < 905 or Y > 1252:
                continue
            X = G(x, sx) + off0 * (Y - y) / sy + 16 * roll(x, Y)
            d = U(0.54, 2.78) * sx
            w = U(7.4, 23.7)
            hue = var(choice(palette), 8, 7)
            path = crown(X, Y, d, w, G(0, 0.079), ri(4, 6))
            mark(
                path,
                w,
                hue,
                U(0.34, 0.73) * (0.26 + 0.74 * sm((Y - 904) / 128)),
                choice([WASH, FILBERT, SPLIT, BRIGHT, HOG]),
                [U(0.12, 0.74), 1.06, U(0.09, 0.69)],
                mix(hue, "141934", U(0.12, 0.65)),
                wet=0.15,
                smooth=2,
            )
    for i in range(239):
        x = U(673, 1326)
        y = U(891, 1243)
        d = U(24, 218)
        c = choice(["0a1e31", "151427", "1b1428", "10253b", "3b1430", "241427", "092238"])
        w = U(4, 23)
        path = crown(x, y, d, w, G(0, 0.069), ri(4, 7))
        mark(
            path,
            w,
            var(c, 4, 3),
            U(0.38, 0.9),
            choice([BRIGHT, SPLIT, DRY, FILBERT]),
            [U(0.02, 0.64), 1.02, U(0.06, 0.48)],
            mix(c, "103d4c", U(0, 0.76)),
            wet=0.21,
            smooth=2,
        )
    for x, y, n, dy, w, c in [
        (842, 946, 278, 17, 27, "101020"),
        (971, 976, 313, -10, 19, "14142b"),
        (789, 999, 146, 6, 11, "8f192a"),
        (859, 1074, 192, -9, 18, "d8321e"),
        (799, 1123, 237, 26, 15, "fb5219"),
        (851, 1179, 184, 2, 12, "9e1d20"),
        (970, 1145, 146, -12, 11, "9a1a23"),
        (1024, 1170, 173, 14, 18, "c71f22"),
        (1152, 1094, 176, 18, 14, "801634"),
        (922, 1194, 298, 13, 17, "0d1633"),
        (1162, 1142, 231, -15, 12, "251229"),
    ]:
        dash(x, y, n, dy, w, c, 0.79, SPLIT, p=[0.09, 1, 0.17], b=G(0, 0.28 * w))
        for j in range(6):
            X = G(x, n * 0.22)
            Y = G(y, w * 0.71) + (X - x) * dy / n
            glitter(
                X,
                Y,
                U(0.11, 0.68) * n,
                U(0.21, 0.91) * w,
                var(c),
                tint(c, 1, 9),
                U(0.31, 0.8),
                0.45,
                dy / n + G(0, 0.056),
                choice([HOG, KNIFE, BRIGHT]),
            )
    for i in range(268):
        x = U(647, 1360)
        y = U(872, 1225)
        t = (y - 865) / 360
        c = mix(
            "14334c",
            choice(["67b2bd", "17a497", "1b5d89", "285171", "173954", "144764"]),
            U(0.29, 0.71),
        )
        n = U(28, 152) * (0.45 + t)
        w = U(1.7, 10) * (0.52 + t * 0.64)
        path = crown(x, y, n, w * 1.6, G(0, 0.09), ri(4, 6))
        mark(
            path,
            w,
            var(c),
            U(0.39, 0.92),
            choice([KNIFE, FILBERT, BRIGHT, SPLIT]),
            [0.2, 1, 0.08],
            mix(c, "0e1f36", U(0.08, 0.63)),
            smooth=2,
        )
    # Sparkles underneath the oiled timbers, to be picked up again on the hull.
    for x, y, L, r, k in [
        (735, 895, 166, 4, 0.76),
        (843, 918, 161, 3, 0.54),
        (935, 926, 63, 4, 0.5),
        (1083, 904, 114, 5, 0.87),
        (1125, 906, 81, 3, 0.62),
        (1170, 889, 91, 3, 0.82),
        (1230, 893, 134, 4.8, 0.76),
    ]:
        lantern_path(x, y, L, r, k)
