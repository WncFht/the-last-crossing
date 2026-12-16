"""The motion of the air and the bow wave, followed by the very last accents."""

from layout import *
from water import glitter, crown, pigment
from vessel import cord, timber, whipping, ring, lantern, TAR


def pennant(path, heights, cols):
    """A ribbon of red fabric turns in and out of shadow."""
    hh = lambda t: piece([(j / (len(heights) - 1), v) for j, v in enumerate(heights)], t)
    p = spline(path, 5)
    for i in range(13):
        z = i / 12
        # Run the paint along the cloth through alternate light and shade.
        for j in range(len(path) - 1):
            t = j / (len(path) - 1)
            t1 = (j + 1) / (len(path) - 1)
            pts = []
            wid = []
            for k in range(7):
                u = lerp(t, t1, k / 6)
                x, y = at(p, u)
                h = hh(u)
                pts.append((x + G(0, 0.51), y + (z - 0.5) * h + G(0, 0.4)))
                wid.append(max(0.25, h * 0.179))
            mark(
                pts,
                1,
                var(tint(cols[j], (z - 0.5) * 17), 4),
                0.97,
                BRIGHT,
                wid,
                tint(cols[j + 1], (z - 0.5) * 26),
                wet=0.035,
            )
    for j in range(89):
        t = U(0.01, 0.94)
        end = sat(t + U(0.024, 0.25))
        z = U(-0.46, 0.46)
        pts = [
            off(at(p, u), G(0, 0.45), hh(u) * z + G(0, 0.52))
            for u in (t, lerp(t, end, 0.33), lerp(t, end, 0.68), end)
        ]
        col = ramp([(i / (len(cols) - 1), c) for i, c in enumerate(cols)], t)
        mark(
            pts,
            U(0.069, 0.32) * hh(t),
            var(col, 16, 7),
            U(0.46, 0.92),
            choice([HOG, SPLIT, DRY, KNIFE]),
            [0.18, 1, U(0.19, 0.76)],
        )
    top = [off(x, 0, -0.47 * hh(i / (len(p) - 1))) for i, x in enumerate(p)]
    mark(top, 1.34, "ff8231", 0.94, KNIFE, [0.45, 1, 0.36, 0.74, 0.16], "db3117")
    mark(
        [off(x, 0, 0.46 * hh(i / (len(p) - 1))) for i, x in enumerate(p)],
        1.21,
        "941721",
        0.87,
        BRIGHT,
        [0.88, 0.62, 1, 0.41, 0.16],
        "641327",
    )


def ribbons():
    stage(
        "Wind aloft",
        "The long ribbons at the mastheads turn from deep carmine to bright vermilion and vanish to a hairline.",
        64118,
    )
    pennant(
        [
            (875, 139),
            (894, 116),
            (919, 107),
            (945, 110),
            (976, 102),
            (1005, 82),
            (1044, 80),
            (1082, 88),
            (1118, 81),
            (1146, 67),
        ],
        [13, 21, 25, 21, 17, 11, 10, 7, 3.6, 0.14],
        [
            "5f101c",
            "ee2f12",
            "f94a0e",
            "981023",
            "bd1414",
            "f72410",
            "f24510",
            "b9221c",
            "cf2215",
            "741022",
        ],
    )
    mark(
        [(989, 98), (1014, 86), (1041, 90), (1066, 99), (1088, 101), (1111, 95)],
        3.71,
        "e53810",
        0.97,
        FILBERT,
        [1, 0.71, 0.94, 0.46, 0.04],
        "a2121c",
        smooth=3,
    )
    pennant(
        [(667, 357), (680, 337), (698, 328), (723, 330), (743, 324), (768, 310), (797, 307)],
        [12, 17, 14, 11, 8, 5, 0.15],
        ["731122", "e5320e", "ec5015", "95121d", "e73818", "fc6a18", "9c1621"],
    )
    mark([(737, 325), (767, 319), (785, 319)], 2.5, "ef3b10", 0.89, BRIGHT, [1, 0.77, 0.02], smooth=3)
    for p, q, width in [((874, 121), (876, 161), 5.6), ((664, 342), (669, 376), 4.4)]:
        timber(p, q, width, "2b1524", "ef9031")
        whipping(point(p, direction(p, q), 18), direction(p, q), width * 1.3, 4)
        daub(*p, width * 1.45, "211021", 1, LINER)
        daub(*off(p, -0.9, -1.3), width * 0.79, "dc6829", 0.96, KNIFE)
        daub(*off(p, -1.4, -2.1), width * 0.42, "ffcf6a", 0.96, FILBERT)


def foam_line(path, w, shade, body, tip, amount, heat=0):
    curve = spline(path, 5)
    # A push of turned-up green water, then a plane of reflecting bubbles.
    mark(
        [off(q, 0, w * 0.66) for q in curve],
        w * 2.24,
        shade,
        0.83,
        FILBERT,
        [0.13, 0.83, 1, 0.66, 0.07],
        body,
    )
    mark(curve, w * 1.1, body, 0.92, SPLIT, [0.17, 0.91, 1, 0.64, 0.31], tip)
    for i in range(amount):
        t = random()
        x, y = at(curve, t)
        y += G(0, w * 0.34)
        d = U(0.14, 1.71) * w
        if i % 5 == 0:
            d *= 1.78
        wid = U(0.089, 0.61) * w
        a, b = at(curve, t - 0.03), at(curve, t + 0.03)
        theta = direction(a, b)
        if abs(theta) > pi / 2:
            theta += pi
        theta += G(0, 0.27)
        col = choice([shade, body, body, tip, tip, tint(tip, -12, 11)])
        dash(
            x,
            y,
            d * cos(theta),
            d * sin(theta),
            wid,
            var(col, 13, 9),
            U(0.39, 0.95),
            choice([HOG, BRIGHT, KNIFE, DRY, FILBERT]),
            p=[0.15, 1, U(0.09, 0.69)],
            b=G(0, wid * 0.51),
        )
    for i in range(amount // 2):
        x, y = at(curve, U(0.03, 0.99))
        x += G(0, 0.51 * w)
        y += G(0, 0.46 * w)
        wid = U(0.64, 0.23 * w + 0.63)
        c = tip if random() < 0.67 else mix(body, tip, 0.64)
        if random() < heat:
            c = choice(["ffda68", "ff9623", "ffd88c"])
        dash(
            x,
            y,
            wid * U(0.57, 4),
            G(0, wid * 0.76),
            wid,
            c,
            U(0.52, 0.98),
            choice([LINER, KNIFE, BRIGHT]),
        )


def wake():
    stage(
        "The bow wave",
        "Blue-green planes part around the bow. The broken crest and the softer line trailing aft seat the boat in the water.",
        68312,
    )
    # Light on the far side of the boat, coming around the stem.
    for x, y, n, h, c in [
        (623, 860, 227, 12, "448b9a"),
        (672, 849, 118, 10, "37526d"),
        (699, 863, 117, 20, "174358"),
        (694, 878, 156, 21, "136679"),
        (784, 901, 227, 26, "183e52"),
        (905, 909, 184, 18, "0a273e"),
        (1243, 879, 223, 32, "143b50"),
        (1412, 867, 249, 29, "18445b"),
    ]:
        for j in range(17):
            xx = G(x, n * 0.21)
            yy = G(y, h * 0.41)
            d = n * U(0.19, 0.73)
            col = mix(c, "0e2c49", U(0.11, 0.61))
            dash(
                xx,
                yy,
                d,
                G(0, 0.049 * d),
                U(2, h * 0.61),
                var(col, 9),
                U(0.4, 0.93),
                choice([BRIGHT, DRY, SPLIT, FILBERT]),
                b=G(0, h * 0.2),
            )
    # Foreground ribbons of churn, with gaps between long crests.
    foam_line(
        [(617, 850), (645, 844), (676, 846), (695, 842), (722, 848)],
        5.3,
        "144151",
        "589992",
        "f8c576",
        54,
        0.54,
    )
    foam_line(
        [(617, 887), (657, 877), (701, 886), (742, 880), (776, 884), (824, 895)],
        8.1,
        "0a3e4f",
        "187f87",
        "6dc6bc",
        72,
        0.17,
    )
    foam_line(
        [(678, 871), (715, 869), (739, 853), (751, 855), (778, 874), (809, 877), (855, 890)],
        13.8,
        "15415c",
        "47a6a0",
        "dcdfb4",
        144,
        0.28,
    )
    foam_line(
        [(715, 863), (732, 853), (744, 850), (755, 860), (778, 868), (797, 873)],
        6.3,
        "358088",
        "c4dbae",
        "fff3b8",
        91,
        0.39,
    )
    foam_line(
        [(735, 872), (759, 874), (796, 884), (820, 881), (866, 889), (878, 896), (922, 894)],
        8.6,
        "164459",
        "468f94",
        "a8dbbc",
        104,
        0.15,
    )
    foam_line(
        [(806, 905), (839, 906), (878, 898), (914, 903), (936, 902), (994, 895)],
        6.7,
        "182a47",
        "23586c",
        "7ebbb5",
        73,
        0.03,
    )
    foam_line(
        [(968, 896), (999, 894), (1031, 898), (1067, 893), (1102, 895)],
        5.2,
        "0e2943",
        "174c62",
        "498697",
        48,
        0.11,
    )
    foam_line(
        [(1099, 888), (1146, 885), (1176, 889), (1203, 880), (1236, 868), (1296, 873)],
        7.3,
        "0e2643",
        "266076",
        "79a5af",
        69,
        0.23,
    )
    foam_line(
        [(1199, 881), (1223, 877), (1251, 858), (1276, 861), (1302, 867), (1344, 859)],
        8.2,
        "1b4866",
        "469196",
        "c0d4b1",
        96,
        0.056,
    )
    foam_line(
        [(1243, 893), (1298, 882), (1341, 882), (1389, 869), (1413, 872), (1473, 862), (1564, 858)],
        6.4,
        "15435f",
        "326686",
        "77b6b5",
        116,
        0.13,
    )
    foam_line(
        [(1356, 891), (1402, 886), (1447, 892), (1487, 883), (1567, 879), (1628, 869)],
        5.1,
        "0a2744",
        "226283",
        "53999c",
        62,
        0.06,
    )
    # The few drops that are airborne are smaller and brighter.
    for x, y, d, h, col in [
        (738, 851, 31, 14, "ffebac"),
        (769, 866, 39, 12, "ffe7a3"),
        (800, 881, 38, 9, "a9d5b7"),
        (1243, 870, 27, 11, "a4d1c0"),
        (1329, 861, 22, 8, "92c6b0"),
    ]:
        for i in range(46):
            t = G(0, 0.63)
            xx = x + t * d
            yy = y - abs(G(0, h * 0.61)) * (1.1 + 0.56 * t) + G(0, h * 0.23)
            w = U(0.47, 2.74)
            dash(
                xx,
                yy,
                w * U(0.47, 2.14),
                G(0, w * 1.24),
                w,
                var(col, 8, 7),
                U(0.56, 1),
                choice([LINER, FILBERT, KNIFE]),
            )
    for i in range(114):
        x = G(766, 74)
        y = G(906, 17)
        if x < 577 or y < 889:
            continue
        c = mix("4691a0", "ffcb7c", sat((778 - x) / 119))
        glitter(x, y, U(1, 13), U(0.54, 2.83), var(c), opacity=U(0.31, 0.91), b=0.69)


def bird(x, y, span, bank, phase, c, lit):
    """A gull at a particular instant of a wingbeat, drawn with tapered pulls."""

    def T(q):
        return point(point((x, y), bank, q[0] * span), bank + pi / 2, q[1] * span)

    far = phase * 0.74
    p = [
        (-0.55, -0.03 + far * 0.72),
        (-0.34, -0.066 + far * 0.86),
        (-0.19, -0.103 + far * 0.63),
        (-0.057, -0.038 + far * 0.28),
        (0.02, 0),
    ]
    q = [
        (-0.03, 0),
        (0.078, -0.047 + phase * 0.32),
        (0.236, -0.16 + phase * 0.72),
        (0.389, -0.11 + phase * 0.85),
        (0.57, -0.096 + phase * 0.91),
    ]
    for path, m in [(p, 0.074), (q, 0.086)]:
        ps = [T(v) for v in path]
        mark(
            ps,
            span * m,
            c,
            0.94,
            LINER,
            [0.023, 0.44, 1, 0.73, 0.78] if m < 0.08 else [0.72, 1, 0.83, 0.36, 0.019],
            smooth=3,
        )
        mark(
            [off(u, -0.01 * span, -span * 0.019) for u in ps],
            span * 0.018,
            lit,
            0.83,
            KNIFE,
            [0.02, 0.78, 1, 0.39, 0.18],
            smooth=3,
        )
    mark(
        [T((-0.145, 0.033)), T((-0.028, 0)), T((0.069, 0.018)), T((0.118, 0.022))],
        span * 0.093,
        c,
        0.96,
        LINER,
        [0.13, 1, 0.73, 0.09],
    )
    if span > 24:
        mark(
            [T((-0.085, 0.021)), T((-0.024, 0.002)), T((0.058, 0.026))],
            span * 0.026,
            lit,
            0.89,
            LINER,
            [0.12, 1, 0.23],
        )


def air_notes():
    stage(
        "Gulls and last light",
        "A loose flight crosses the open sky. A few high notes of pale yellow and cool blue finish the bay.",
        3624,
    )
    # The last daylight glances off the left-hand shelves.
    for x, y, n, h, c in [
        (91, 424, 21, 33, "e56d3c"),
        (100, 469, 31, 42, "ff8c3b"),
        (187, 520, 23, 38, "f97746"),
        (242, 562, 16, 41, "fd8c44"),
        (299, 508, 17, 23, "fba74c"),
        (356, 605, 16, 22, "ffaf3b"),
        (1330, 357, -17, 36, "ef8850"),
        (1437, 272, -17, 31, "ff9745"),
    ]:
        for i in range(9):
            t = G(0, 0.41)
            p = U(0.19, 0.63)
            dash(
                x + n * t + G(0, 5),
                y + h * t + G(0, 5),
                n * p + G(0, 4),
                h * p,
                U(1.3, 6.8),
                var(c),
                U(0.14, 0.49),
                choice([KNIFE, HOG, DRY]),
                b=G(0, 2.1),
            )
    for x, y, l, bank, phase, hue, lit in [
        (231, 349, 34, -0.27, 0.021, "3d2740", "ffb15c"),
        (288, 371, 24, 0.25, -0.24, "4f2e3e", "ffbd5b"),
        (309, 366, 13, 0.13, 0.12, "704043", "fca757"),
        (345, 404, 19, -0.12, 0.24, "773743", "ffa94c"),
        (353, 381, 46, -0.32, -0.17, "392537", "ffb741"),
        (400, 411, 34, 0.22, 0.06, "5c2533", "ffb74c"),
        (451, 428, 14, 0.13, 0.23, "91413c", "ffac42"),
        (440, 449, 24, -0.24, -0.12, "7f3a3a", "ffa835"),
        (497, 468, 14, -0.15, 0.097, "a95433", "ffbd57"),
        (512, 453, 11, 0.19, -0.31, "af563e", "ffc65b"),
        (544, 485, 19, -0.41, 0.25, "904131", "ffd568"),
        (522, 505, 8, 0.17, 0.07, "b65837", "ffd87b"),
    ]:
        bird(x, y, l, bank, phase, hue, lit)
    # Small floating notes of sky on the front faces of a few waves.
    for x, y, n, h, c in [
        (74, 885, 151, 7, "91c9b9"),
        (186, 834, 73, 6, "ffbb4c"),
        (274, 892, 113, 6, "90c0ab"),
        (673, 950, 130, 13, "509cb2"),
        (189, 1002, 181, 14, "35a89a"),
        (59, 1094, 164, 8, "357e9d"),
        (188, 1145, 177, 11, "16888b"),
        (203, 1071, 91, 9, "346f8d"),
        (1426, 937, 154, 7, "68afa8"),
        (1308, 992, 142, 13, "418c9c"),
        (1561, 1056, 152, 17, "378b9b"),
        (1356, 1138, 246, 21, "25877f"),
        (912, 1051, 100, 8, "365374"),
        (686, 1175, 164, 12, "1e7686"),
    ]:
        for i in range(25):
            f = G(0, 0.28)
            v = y + h * (0.38 * cos(f * 7 + 0.9) + G(0, 0.29))
            t = -0.071 * sin(f * 7 + 0.9)
            u = x + n * f
            d = n * U(0.013, 0.39)
            wid = U(0.87, h * 0.5)
            hue = mix(c, choice(["dfbe9e", "223654", "177591", "112436"]), U(0.04, 0.61))
            if 244 < u < 694 and random() < 0.33:
                hue = choice(["ff9b45", "fac058", "d37242"])
            glitter(
                u,
                v,
                d,
                wid,
                var(hue),
                opacity=U(0.31, 0.9),
                b=0.42,
                tilt=t + G(0, 0.05),
                mode=choice([HOG, BRIGHT, DRY, KNIFE]),
            )
    # Sinuous little returns to the left edge of the hot reflection.
    for x, y, d, w, c, dy in [
        (496, 739, 128, 3.3, "ffef90", 0.6),
        (510, 763, 85, 2.1, "ffffbc", -2),
        (547, 811, 103, 4.7, "ffffac", 0.9),
        (436, 829, 105, 3, "ffe270", 3),
        (352, 856, 75, 3.1, "ffae51", 0.6),
        (386, 884, 72, 4.2, "ffb733", 3),
        (294, 910, 113, 4, "ff8651", -2),
        (535, 947, 67, 4.1, "ffe772", -6),
        (613, 976, 98, 4, "ec733e", 6),
        (373, 1034, 87, 5.2, "ffaf25", 3),
        (505, 1109, 105, 4.3, "ff9138", -8),
        (562, 1168, 91, 6.4, "ef5720", 7),
    ]:
        for i in range(14):
            t = G(0, 0.43)
            l = U(0.041, 0.56)
            u = x + t * d
            v = y + t * dy + G(0, w * 0.84)
            dash(
                u,
                v,
                l * d,
                dy * l + G(0, w * 0.52),
                U(0.17, 1.06) * w,
                var(c, 9, 6),
                U(0.47, 0.97),
                choice([KNIFE, BRIGHT, HOG]),
                b=G(0, w * 0.19),
            )
    # A little orange paint caught on raised fibres at the bow.
    for x, y, dx, dy, d, c in [
        (647, 506, 6, 15, 2.6, "ffba31"),
        (678, 564, 7, 17, 2.1, "ffbf31"),
        (850, 398, 7, 21, 2.6, "ffba32"),
        (683, 782, 19, 14, 2.2, "ffba36"),
        (703, 818, 9, 12, 2.2, "ff8d29"),
        (748, 856, 11, 2, 2.4, "fff6a9"),
        (821, 883, 20, 4, 2.1, "ffe5ac"),
        (667, 729, 1.3, 6, 3.2, "fffa78"),
        (1010, 769, 0.72, 5.7, 2.9, "fffa95"),
        (1214, 752, 2.1, 5.2, 2.3, "fff090"),
    ]:
        dash(x, y, dx, dy, d, c, 0.95, KNIFE, p=[0.21, 1, 0.16], wet=0.01)
