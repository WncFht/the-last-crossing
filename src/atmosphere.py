"""The sky, first as large planes of colour, then smaller translated cloud forms."""

from layout import *


def sky_color(x, y):
    u = (x - 740) * 0.001
    # A high turquoise opening surrounded by deep, slightly violet blue.
    t = y - 97 * u * u - 17 * sin(x * 0.007 - 0.56)
    blue = ramp(
        [
            (-110, "0e2d55"),
            (0, "154666"),
            (89, "176285"),
            (169, "318fa5"),
            (242, "66b2bb"),
            (321, "add2c7"),
            (391, "f0d8b0"),
            (484, "ffb277"),
            (594, "ff8846"),
            (680, "f86b34"),
            (735, "e24b35"),
        ],
        t,
    )
    haze = ramp([(40, "f5abb1"), (244, "ffc08c"), (422, "ffe2a2"), (540, "ffdb7a"), (738, "ff7f30")], y)
    amt = exp(-(((x - 503) / 462) ** 2) - ((y - 526) / 251) ** 2)
    c = mix(blue, haze, amt * 0.81)
    return mix(c, "fff5a7", 0.57 * exp(-(((x - SX) / 195) ** 2) - ((y - SY) / 136) ** 2))


def air():
    stage(
        "Blue opening",
        "Long wet passes of blue and green run into the warm ground. A little of the red underneath comes through.",
        271,
    )
    # Prepare the sea beneath the horizon with a lean wash.
    for i in range(18):
        x = U(-270, -25)
        y = 695 + i * 32
        line(x, y, 1800, y - 16, 131, "24485c", 0.79, WASH, [0.91, 1, 0.93], "263351", G(0, 17), 0.08)
    for row in range(25):
        y = 737 - row * 32
        xs = [-140, 169, 542, 799, 1194, 1433, 1780]
        if row % 2:
            xs.reverse()
        for l, r in zip(xs, xs[1:]):
            x = l + copysign(U(64, 113), l - r)
            X = r + copysign(U(57, 148), r - l)
            y1 = y + G(0, 6)
            y2 = y + G(0, 8)
            line(
                x,
                y1,
                X,
                y2,
                U(113, 140),
                var(sky_color(l, y1), 4, 3),
                0.94,
                WASH,
                [1, 0.88, 0.91],
                var(sky_color(r, y2), 4, 3),
                G(0, 12),
                wet=0.12,
            )
    # Smaller scumbles change direction and loosen the edges between passes.
    for i in range(480):
        x, y = U(-100, 1700), U(-35, 713)
        d = U(42, 364)
        slope = (0.09 - (x - 514) * 0.00021) * sat(1 - y / 660)
        tilt = G(slope, 0.057)
        L = var(sky_color(x - d * 0.47, y - d * tilt * 0.5), 8, 7)
        R = var(sky_color(x + d * 0.47, y + d * tilt * 0.5), 8, 8)
        dash(
            x,
            y,
            d,
            d * tilt,
            U(17, 93),
            L,
            U(0.28, 0.68),
            choice([WASH, WASH, FILBERT, DRY, SPLIT]),
            R,
            b=G(0, 6),
            wet=U(0.11, 0.33),
        )
    # The surface planes of clear air are painted in longer, higher arcs.
    for x, y, dx, dy, w, c, e in [
        (512, 8, 461, -76, 80, "355b86", "0e3856"),
        (891, 39, 554, -57, 123, "246386", "2b5174"),
        (225, 31, 423, 69, 85, "13365b", "2f6986"),
        (1464, 14, 717, -114, 122, "317c91", "162f52"),
        (1416, 104, 713, -159, 103, "7fc6bb", "306688"),
        (1165, 109, 537, -120, 86, "53a6b2", "3888a0"),
        (516, 120, 544, 73, 104, "4f91a6", "63a6ac"),
        (620, 178, 573, 36, 96, "5293a6", "75c3c3"),
        (780, 191, 478, -12, 131, "6db7ba", "7bbfc9"),
        (721, 250, 701, 28, 131, "a6cec1", "73bfc0"),
        (769, 310, 741, -38, 113, "e5d6b6", "a7d4c1"),
    ]:
        dash(x, y, dx, dy, w, c, 0.55, WASH, e, [0.23, 1, 0.15], b=18)
        for i in range(16):
            L = U(0.17, 1)
            X = G(x, dx * 0.16)
            Y = y + (X - x) * dy / dx + G(0, w * 0.21)
            t = sat(0.5 + (X - x) / dx)
            dash(
                X,
                Y,
                dx * L,
                L * dy * U(0.62, 1.36) + U(-10, 10),
                w * U(0.09, 0.35),
                var(mix(c, e, t), 8, 7),
                U(0.31, 0.52),
                choice([SPLIT, DRY, FILBERT, HOG]),
                b=U(-4, 9),
            )
    for i in range(164):
        x, y = U(-75, 1680), U(-28, 450)
        d = U(45, 307)
        slope = G((764 - x) * 0.00042, 0.077)
        c = var(sky_color(x, y), 15, 11)
        dash(x, y, d, d * slope, U(2, 20), c, U(0.19, 0.51), choice([BRIGHT, DRY, SPLIT]), b=U(-3, 11))
    for i in range(17):
        x, y = G(SX, 94), G(SY, 59)
        dash(
            x,
            y,
            U(250, 580),
            U(-20, 20),
            U(152, 377),
            choice(["ff9927", "ffb744", "ffd659"]),
            U(0.13, 0.32),
            MOP,
            b=U(-5, 22),
            wet=0,
        )
    for i in range(29):
        x, y = G(SX, 68), G(SY, 45)
        dash(
            x,
            y,
            U(91, 267),
            G(0, 11),
            U(64, 242),
            choice(["ffde55", "ffd274", "ffdc54"]),
            U(0.11, 0.35),
            MOP,
            p=[0.23, 1, 0.25],
            b=U(-12, 11),
            wet=0.026,
        )


def comb_sky():
    # Lay this veil before the rigging so that cord and timber stay intact.
    seed(3624)
    # Scuff away a hard junction between two sweeps of air.
    for x, y, L, slope, c, e in [
        (965, 162, 159, -37, "56a1ad", "4296aa"),
        (539, 219, 145, 17, "77b1bc", "86c1bd"),
        (1139, 131, 104, -25, "4a9fa6", "5793a5"),
        (1143, 186, 106, -16, "6bb7b7", "6d9bab"),
    ]:
        for i in range(23):
            n = U(0.09, 0.77)
            t = G(0, 0.22)
            u = x + t * L
            v = y + slope * t + G(0, 6.8)
            if 920 < u < 1049 and v > 178 - (u - 969) * 0.79:
                continue
            if 920 < u < 1049 and abs(v - 154) < 4.9:
                continue
            if 1092 < u < 1201 and v > 154 + (u - 1111) * 0.57:
                continue
            dash(
                u,
                v,
                L * n,
                slope * n,
                U(1.4, 13.7),
                var(c, 7),
                U(0.12, 0.39),
                choice([DRY, FILBERT, SPLIT]),
                var(e),
                b=G(0, 1.61),
            )

    for x, y, n, rise, c in [
        (870, 114, 181, 1, "5297a4"),
        (1140, 23, 257, -43, "174969"),
        (754, 134, 198, 1, "66abac"),
        (949, 207, 172, -14, "80b9b9"),
    ]:
        for i in range(12):
            u = G(0, 0.21)
            l = U(0.23, 0.83)
            dash(
                x + u * n,
                y + u * rise + G(0, 5),
                l * n,
                l * rise + G(0, 4),
                U(5, 24),
                var(c, 5),
                U(0.1, 0.34),
                choice([WASH, DRY, SPLIT]),
                p=[0.11, 1, 0.05],
                b=G(0, 2.6),
            )


def sun():
    stage(
        "Disc of light",
        "Warm haze, then a thick centre of pale paint, with streaks of sky pulled across its edge.",
        5312,
    )
    # Fan of broken illumination, with a few cool gaps in the high air.
    for i in range(49):
        theta = U(-pi + 0.2, -0.08)
        r = U(88, 331)
        a = point((SX, SY), theta, r)
        b = point((SX, SY), theta, U(32, 137))
        mark(
            [a, b], U(12, 63), "ffec98", U(0.04, 0.14), choice([MOP, WASH, DRY]), [0.86, 0.38], "fffbb8"
        )
    for i in range(113):
        y = U(400, 693)
        x = G(SX, 155)
        if abs(SX - x) > 316:
            continue
        d = U(27, 221)
        c = var(mix("ff9227", "ffed77", 1.01 - hypot(x - SX, (y - SY) * 0.81) / 184), 6, 4)
        dash(
            x,
            y,
            d,
            G(0, 4),
            U(3, 20),
            c,
            U(0.23, 0.5),
            choice([DRY, FILBERT, WASH, SPLIT]),
            p=[0.12, 1, 0.1],
            b=G(0, 2),
            wet=0.13,
        )
    for r, c, a in [
        (188, "ffe678", 0.16),
        (109, "ffb12d", 0.14),
        (85, "ffdf63", 0.32),
        (52, "fff39a", 0.58),
    ]:
        for i in range(4):
            theta = i * 1.71
            dash(
                SX + G(0, 3),
                SY + G(0, 3),
                cos(theta) * r * 0.45,
                sin(theta) * r * 0.32,
                r * 2,
                c,
                a,
                MOP,
                p=[0.97, 1, 0.98],
                wet=0,
            )
    # Vary the pressure to inscribe the round sun with horizontal strokes.
    for w, count, c in [(8.7, 17, "fffabc"), (6.1, 24, "ffffdc"), (4.5, 33, "fffedf")]:
        r = SR - 0.43 * w + U(-0.69, 0.24)
        for j in range(count):
            e = r * (2 * (j + 0.5) / count - 1)
            d = sqrt(max(1, r * r - e * e))
            dash(
                SX + G(0, 0.43),
                SY + e,
                d * 1.98,
                G(0, 0.62),
                w,
                var(c, 1.8, 1.4),
                0.99,
                FILBERT,
                p=[0.84, 1, 0.86],
                wet=0,
            )
    # Turn the brush around the disc. Slip a little sky colour through the foot.
    seed(51034)
    for k in range(58):
        theta = k * pi / 29 + G(0, 0.02)
        arc = [point((SX, SY), theta + t * 0.087, SR - 2.41 + G(0, 0.23)) for t in (-2, -1, 0, 1, 2)]
        mark(arc, U(3.6, 5.2), "ffffdf", U(0.74, 0.94), FILBERT, [0.21, 1, 0.28], wet=0.015)
    seed(5368)
    for k in range(44):
        theta = k * pi / 22 + G(0, 0.034)
        r = SR + U(-1.24, 0.72)
        arc = [point((SX, SY), theta + t * 0.081, r + G(0, 0.28)) for t in (-2, -1, 0, 1, 2)]
        mark(
            arc,
            U(2.2, 4.7),
            choice(["fffac3", "ffffdc", "ffffe3"]),
            U(0.65, 1),
            choice([KNIFE, FILBERT, HOG]),
            [0.12, 1, 0.19],
        )
    for i in range(18):
        y = G(632, 5.3)
        x = G(SX + 13, 20)
        dash(
            x,
            y,
            U(37, 128),
            G(0, 1.3),
            U(0.85, 4.3),
            var("ffcc55", 5),
            U(0.08, 0.29),
            choice([SPLIT, DRY, BRIGHT]),
            "fff3a4",
            p=[0.09, 1, 0.15],
        )
    for x, y, v, w in [
        (494, 621, 113, 5),
        (540, 630, 111, 4),
        (476, 596, 47, 4),
        (521, 639, 160, 2.4),
        (541, 586, 43, 2.2),
    ]:
        dash(x, y, v, 0.8, w, "ffb141", 0.24, SPLIT, "ffed85", p=[0.1, 1, 0.15])


# The centres of the piled vapour are laid out individually. Each tuple gives
# centre, apparent radii and shear. Only the painter's wrist visits the volume
# function below. It places strokes and chooses their loads, never sets pixels.
cloud_crown = [
    (-54, 106, 158, 109, 0.15),
    (38, 121, 120, 76, 0.25),
    (90, 102, 66, 58, 0.17),
    (137, 167, 77, 42, 0.38),
    (196, 185, 93, 60, 0.12),
    (184, 153, 33, 31, 0.32),
    (268, 192, 49, 29, 0.36),
    (283, 205, 86, 57, 0.28),
    (329, 201, 45, 43, 0.22),
    (365, 221, 31, 32, 0.42),
    (359, 255, 113, 27, 0.24),
    (314, 264, 85, 55, 0.22),
    (393, 285, 80, 43, 0.20),
    (455, 312, 77, 26, 0.06),
    (506, 309, 37, 20, 0.32),
    (510, 324, 77, 13, 0.06),
    (559, 339, 64, 10, 0.27),
    (215, 266, 97, 42, 0.21),
    (145, 225, 67, 55, 0.15),
    (33, 218, 135, 68, 0.04),
    (24, 264, 72, 69, -0.23),
    (-50, 323, 127, 44, 0.07),
    (173, 299, 56, 17, 0.08),
    (100, 284, 154, 22, 0.1),
    (313, 299, 47, 25, 0.13),
]
cloud_east = [
    (1640, 64, 126, 107, -0.3),
    (1532, 107, 98, 44, -0.3),
    (1452, 145, 107, 34, -0.24),
    (1360, 201, 120, 53, -0.36),
    (1294, 225, 79, 40, -0.21),
    (1353, 231, 157, 31, -0.21),
    (1301, 253, 124, 27, -0.15),
    (1208, 269, 43, 26, -0.29),
    (1181, 291, 81, 25, -0.03),
    (1095, 297, 88, 21, -0.14),
    (1255, 308, 210, 30, -0.11),
    (1531, 228, 121, 95, -0.4),
    (1590, 181, 123, 84, -0.32),
]
cloud_fingers = [
    (-34, 376, 169, 33, 0.1),
    (123, 375, 144, 29, 0.09),
    (213, 391, 127, 20, 0.06),
    (261, 373, 71, 25, 0.18),
    (335, 393, 69, 21, 0.13),
    (387, 399, 90, 14, -0.07),
    (428, 384, 46, 12, 0.14),
    (506, 394, 85, 15, 0.12),
    (595, 407, 70, 10, 0.01),
    (300, 401, 118, 17, -0.04),
    (277, 419, 42, 10, 0.19),
]
cloud_mid = [
    (748, 441, 209, 25, -0.12),
    (796, 414, 61, 38, -0.26),
    (683, 445, 65, 8, -0.03),
    (744, 429, 69, 22, -0.14),
    (663, 435, 38, 13, 0.12),
    (640, 444, 58, 6, -0.07),
    (906, 428, 68, 65, -0.12),
    (911, 399, 111, 42, -0.14),
]
cloud_high = [
    (169, 26, 94, 16, 0.32),
    (256, 61, 126, 13, 0.34),
    (426, 116, 122, 23, 0.29),
    (348, 88, 46, 19, 0.1),
    (412, 103, 42, 23, 0.4),
    (435, 107, 64, 20, 0.28),
    (471, 121, 41, 14, 0.2),
    (576, 150, 36, 6, 0.03),
    (528, 142, 83, 7, 0.12),
    (625, 153, 26, 5, 0.27),
]
cloud_lace = [
    (682, 286, 58, 12, 0.02),
    (633, 277, 35, 15, 0.01),
    (595, 280, 60, 7, 0.16),
    (634, 261, 16, 9, 0.1),
    (690, 286, 18, 17, 0.11),
    (737, 291, 63, 5, 0.07),
]
cloud_top = [
    (1158, 100, 61, 18, -0.24),
    (1216, 73, 48, 23, -0.18),
    (1288, 59, 96, 24, -0.33),
    (1332, 49, 71, 21, -0.12),
    (1200, 83, 191, 7, -0.31),
]
thunder = [
    (0, "283960"),
    (0.22, "374977"),
    (0.44, "795d83"),
    (0.57, "ac556f"),
    (0.68, "e76863"),
    (0.80, "ff8236"),
    (0.94, "ffbe69"),
    (1, "ffdd95"),
]
coral = [
    (0, "52567c"),
    (0.19, "906887"),
    (0.41, "da7478"),
    (0.57, "fb8662"),
    (0.73, "ff9134"),
    (0.85, "ffc063"),
    (1, "ffe497"),
]
shell = [
    (0, "af7387"),
    (0.3, "dc8183"),
    (0.52, "f8976b"),
    (0.69, "ffaa64"),
    (0.86, "ffbd6c"),
    (1, "ffe3a1"),
]
pale = [(0, "6c7491"), (0.26, "b58797"), (0.57, "e4938a"), (0.77, "ffb586"), (1, "ffdb9b")]


def cloud(bank, palette, angle, scale=1, alpha=1, turn=1):
    sx = U(0, 65)

    # x,y are directions in this little pocket of atmosphere.
    def volume(x, y):
        dx = x + scale * (
            8 * sin(y * 0.059 / scale + sx)
            + 4 * sin(0.122 * (y - x) / scale + sx)
            + 3 * sin(y * 0.226 / scale)
        )
        dy = y + scale * (
            6 * sin(x * 0.049 / scale + sx)
            + 5 * sin((x - y) * 0.087 / scale + sx)
            + 3 * sin(x * 0.16 / scale)
            + 1.7 * sin(x * 0.326 / scale + sx)
        )
        f = -999
        for X, Y, rx, ry, m in bank:
            if abs(dx - X) > 1.55 * rx:
                continue
            t = (dx - X) / rx
            u = (dy - Y - m * (dx - X)) / ry
            f = max(f, (1 - t * t - u * u) * (min(rx, ry) ** 0.74))
        return f

    l = min(x - a for x, y, a, b, k in bank) - 15
    r = max(x + a for x, y, a, b, k in bank) + 15
    t = min(y - b - abs(k * a) for x, y, a, b, k in bank) - 10
    b = max(y + b + abs(k * a) for x, y, a, b, k in bank) + 12
    for layer, (space, length, width, op) in enumerate(
        [(24, 86, 57, 0.73), (15, 55, 32, 0.83), (10.2, 32, 16, 0.83), (8, 18, 6, 0.9)]
    ):
        s = space * scale
        d = s / scale
        # Disperse brush traffic within each cloud, keeping broad areas quiet.
        count = int((r - l) * (b - t) / (s * s))
        for i in range(count):
            x = U(l, r)
            y = U(t, b)
            if not -36 < x < 1643:
                continue
            f = volume(x, y)
            if f < (-4.4 if layer == 0 else -1.8 if layer == 1 else -1.25) * scale**0.74:
                continue
            if f > 4 * scale**0.74 and layer == 3 and random() < 0.84:
                continue
            if f > 12 * scale**0.74 and layer == 2 and random() < 0.37:
                continue
            # A loaded underside and a few facets turned towards the sun.
            light = volume(x + turn * 19 * scale, y + 22 * scale)
            a = volume(x + turn * 8 * scale, y + 8 * scale)
            pocket = min(1, max(-0.9, (f - a) / (4.8 * scale**0.74)))
            v = (
                0.49
                + (f - light) * 0.010 / scale**0.74
                + 0.17 * pocket
                - 0.011 * f / scale**0.74
                + 0.12 * sin(0.024 * x + sx) * cos(y * 0.042 + sx)
            )
            if palette is thunder:
                v += 0.14 * (y / 180 - 0.94) + 0.00018 * (x - 200)
            if palette is coral:
                v += 0.08
            if layer == 0:
                v += 0.06
            if layer == 3:
                v += U(-0.1, 0.13)
            c = ramp(palette, v)
            e = ramp(palette, v + U(-0.14, 0.14))
            col = var(c, 5 + layer * 1.1, 6)
            angle1 = angle + turn * 0.09 * sin(0.024 * x + 0.057 * y + sx) + G(0, 0.16 + layer * 0.045)
            if layer >= 1 and random() < 0.24:
                angle1 += U(-0.72, 0.82)
            a0 = alpha * op * U(0.6, 1.11)
            n = U(0.45, 1.36) * length * scale
            wid = U(0.5, 1.29) * width * scale
            br = choice(
                [
                    [WASH, FILBERT, WASH],
                    [BRIGHT, FILBERT, SPLIT],
                    [FILBERT, BRIGHT, HOG, DRY],
                    [KNIFE, SPLIT, DRY, BRIGHT],
                ][layer]
            )
            if f < 3.4 * scale**0.74:
                wid *= 0.51 if layer == 0 else 0.64
                n *= 0.8
                a0 *= 0.77 if layer == 0 else 1
                if layer >= 2:
                    br = choice([KNIFE, FILBERT, HOG, BRIGHT])
            if layer <= 1 and f < 0:
                a0 *= 0.59
            if layer >= 2 and f < 2.6:
                a0 *= 1.15
            if turn < 0:
                n *= -1
            dash(
                x,
                y,
                n * cos(angle1),
                n * sin(angle1),
                wid,
                col,
                a0,
                br,
                e,
                [U(0.21, 1), U(0.84, 1.25), U(0.11, 0.94)],
                b=U(-0.59, 0.41) * wid,
                wet=U(0.03, 0.27),
            )


def streak(x, y, dx, dy, w, c, e=None, n=7, op=0.8, brs=(DRY, BRIGHT, SPLIT)):
    """A low rake of cloud, broken into a family of dragged marks."""
    e = c if e is None else e
    dash(x, y, dx, dy, w * 1.28, c, 0.46 * op, WASH, e, p=[0.14, 1, 0.11], b=U(-w * 0.11, w * 0.16))
    for j in range(n):
        f = G(0.5, 0.235)
        u = x + dx * (f - 0.5)
        v = y + dy * (f - 0.5) + G(0, w * 0.27)
        k = U(0.12, 0.84)
        dash(
            u,
            v,
            dx * k,
            dy * k + G(0, w * 0.16),
            w * U(0.13, 0.62),
            var(mix(c, e, f), 6),
            U(0.34, 1) * op,
            choice(brs),
            var(mix(c, e, f + k * 0.5), 4),
            p=[U(0.14, 0.7), 1.1, U(0.07, 0.71)],
            b=G(0, 0.09 * w),
            wet=U(0.05, 0.22),
        )


def vapor():
    stage(
        "Cloud banks",
        "Violet half-tones settle into the blue. Shorter strokes carry rose and apricot around the light-facing edges.",
        9654,
    )
    for g in [
        (89, 51, 792, 240, 53, "5b577f", "b68c91"),
        (382, 162, 614, 163, 33, "72819d", "f0a995"),
        (700, 181, 353, 40, 12, "e59d8b", "f8c097"),
        (1533, 81, 602, -177, 68, "efaa8a", "966689"),
        (1361, 147, 536, -129, 29, "fcad7e", "ad7c90"),
        (1189, 201, 384, -114, 11, "fcb994", "f99a73"),
        (86, 331, 513, 78, 74, "d47166", "ff9d65"),
        (308, 360, 483, 47, 36, "ef8268", "ffbc7a"),
        (690, 384, 406, -4, 15, "ffbb80", "ffe495"),
        (460, 415, 499, 15, 34, "f99063", "ffc662"),
        (922, 375, 767, -62, 47, "ffcf83", "ed8077"),
        (1344, 282, 568, -69, 74, "ffad66", "ff9d78"),
    ]:
        streak(*g, n=11, op=0.63)
    cloud(cloud_high, pale, 0.24, 0.55, 0.49)
    for g in [
        (904, 40, 455, -119, 37, "4291a0", "183454"),
        (1363, 39, 685, -101, 24, "559c9d", "1b384c"),
        (1404, 75, 296, -80, 11, "f89873", "d28284"),
    ]:
        streak(*g, n=11, op=0.53)
    cloud(cloud_lace, pale, 0.092, 0.47, 0.61)
    cloud(cloud_east, coral, -0.19, 0.96, 0.95, -1)
    cloud(cloud_mid, shell, -0.04, 0.69, 0.73, -1)
    cloud(cloud_fingers, coral, 0.06, 0.72, 0.85)
    cloud(cloud_crown, thunder, 0.20, 1.03, 1)
    # Drag small amounts of the sky colour back into the storm.
    for g in [
        (72, 27, 351, 132, 70, "183658", "364d71"),
        (272, 93, 342, 97, 26, "3a6d90", "486e88"),
        (13, 310, 238, 43, 23, "7389a2", "c0a69d"),
        (265, 338, 272, 33, 26, "7fb6bc", "debfa6"),
        (399, 359, 237, 24, 12, "99bdb5", "f0d0a8"),
        (598, 220, 200, 6, 29, "589bb2", "6ebac0"),
        (602, 307, 216, 14, 17, "a1c3ba", "8fb8c2"),
        (752, 367, 260, -6, 15, "e4cdb0", "a6c9bf"),
        (1389, 133, 297, -73, 18, "5fa6a9", "59a0ae"),
        (1469, 106, 440, -91, 29, "448ba1", "457494"),
    ]:
        streak(*g, n=14, op=0.32)
    # Scattered wind shears and slivers of wet paint on the illuminated folds.
    for g in [
        (317, 191, 282, 90, 13, "a17b8f", "e3968a"),
        (293, 59, 172, 51, 11, "765e83", "f1a483"),
        (580, 200, 243, 21, 12, "ea9a80", "ffdfad"),
        (739, 196, 200, 10, 5, "ffb989", "fbd5aa"),
        (755, 228, 131, 19, 8, "f7c69d", "ffcc91"),
        (717, 244, 71, 7, 7, "e88f86", "ffc48c"),
        (613, 253, 58, 8, 4, "ee8a7a", "ffc795"),
        (379, 211, 173, 68, 14, "f6746c", "ffaf7f"),
        (197, 312, 203, 10, 13, "db6472", "ff9859"),
        (283, 312, 68, 8, 14, "ff8d51", "ffb655"),
        (373, 331, 143, 8, 12, "ff8b54", "ffbd6a"),
        (509, 335, 166, 20, 9, "ff9a4b", "ffce76"),
        (653, 348, 91, 12, 6, "ff9852", "ffd275"),
        (547, 420, 140, -3, 7, "ff9d3a", "ffc362"),
        (348, 428, 167, 6, 12, "ff9834", "ffc767"),
        (133, 417, 262, 10, 16, "f06852", "ffaa52"),
        (1077, 358, 245, -20, 16, "ffde8c", "fea45e"),
        (1236, 323, 210, -28, 16, "ffca74", "ffaa67"),
        (1505, 90, 360, -112, 9, "f9b07c", "dc767b"),
        (1371, 90, 83, -39, 14, "feb77c", "f89666"),
        (1295, 166, 106, -29, 10, "fbba82", "ff8669"),
        (1376, 211, 148, -49, 18, "ffc66d", "ed6863"),
    ]:
        streak(*g, n=8, op=0.56)
    # The lowest, most distant clouds are thin and nearly horizontal.
    for g in [
        (256, 463, 569, 20, 26, "e56350", "ff9542"),
        (381, 488, 270, -4, 14, "fb7839", "ffb331"),
        (189, 518, 307, 18, 19, "ef663d", "ff9842"),
        (396, 516, 196, 6, 10, "ffaf3e", "ffcd5a"),
        (567, 486, 163, -4, 11, "ffcd5f", "fb8c38"),
        (686, 507, 211, -13, 25, "ffb641", "f66d47"),
        (756, 542, 349, -21, 14, "ffb344", "ef6a48"),
        (127, 484, 211, -5, 16, "dd6761", "fe6e47"),
        (337, 558, 207, 8, 8, "ff903b", "ffb92d"),
        (652, 565, 195, -5, 12, "ffc83d", "f88633"),
    ]:
        streak(*g, n=8, op=0.75)


def light_edges():
    # A palette knife makes the sharp final turns of these contours.
    seed(12473)
    for path, c, e, w, angle in [
        (
            [(-20, 260), (23, 254), (36, 273), (56, 268), (75, 289), (126, 299)],
            "c4576a",
            "ff732d",
            14,
            0.12,
        ),
        (
            [(29, 285), (77, 284), (95, 298), (122, 298), (159, 305), (185, 302)],
            "f24b31",
            "ff9b29",
            9,
            0.10,
        ),
        (
            [(199, 300), (214, 311), (236, 307), (254, 316), (283, 306), (299, 316), (315, 314)],
            "ff6235",
            "ffb347",
            9,
            0.04,
        ),
        (
            [(309, 316), (341, 310), (357, 320), (367, 331), (404, 329), (426, 333)],
            "ff6042",
            "ffb744",
            13,
            0.21,
        ),
        (
            [(426, 332), (455, 334), (467, 345), (507, 346), (524, 338), (548, 350)],
            "ffae42",
            "ffd36e",
            10,
            0.12,
        ),
        ([(490, 303), (505, 292), (522, 312), (551, 316)], "db5661", "ff9239", 9, 0.24),
        (
            [(271, 147), (331, 167), (360, 184), (362, 205), (397, 231), (412, 230), (447, 261)],
            "8b547d",
            "f77160",
            12,
            0.32,
        ),
        ([(379, 254), (395, 261), (410, 270), (463, 278), (476, 296)], "df6868", "ffb155", 9, 0.21),
        (
            [(42, 180), (80, 200), (133, 221), (155, 207), (183, 226), (194, 222), (223, 245)],
            "573c60",
            "ad5b72",
            23,
            0.44,
        ),
        (
            [(5, 361), (44, 385), (83, 387), (111, 395), (141, 394), (164, 403), (202, 399)],
            "eb6556",
            "ff993c",
            13,
            0.11,
        ),
        (
            [(168, 408), (215, 405), (238, 418), (301, 427), (326, 420), (343, 421)],
            "ff7430",
            "ffb135",
            8,
            0.09,
        ),
        ([(406, 407), (434, 415), (450, 409), (474, 410), (511, 419)], "ff8733", "ffd564", 7, 0.05),
        ([(528, 403), (557, 405), (571, 411), (595, 413), (638, 419)], "f68045", "ffb435", 5, 0.14),
        (
            [(1482, 116), (1436, 139), (1424, 132), (1391, 156), (1374, 182), (1368, 166), (1344, 176)],
            "e76171",
            "ffb86c",
            12,
            -0.21,
        ),
        (
            [(1404, 253), (1362, 262), (1346, 289), (1328, 285), (1287, 300), (1276, 315), (1243, 319)],
            "e5766c",
            "ffd973",
            18,
            -0.27,
        ),
        ([(1188, 235), (1175, 257), (1139, 273), (1091, 278)], "fe956b", "ffe3a1", 8, -0.14),
        (
            [(261, 447), (297, 455), (331, 455), (353, 465), (382, 468), (392, 471), (421, 478)],
            "fe8530",
            "ffaf2a",
            7,
            0.12,
        ),
        ([(354, 540), (389, 551), (411, 550), (442, 558)], "ff8321", "ffb72d", 4, 0.08),
        (
            [(692, 499), (658, 489), (654, 496), (621, 495), (610, 509), (588, 516)],
            "f98630",
            "ffa525",
            6,
            -0.07,
        ),
    ]:
        for k in range(int(sum(dist(p, q) for p, q in zip(path, path[1:])) * 2.7 / w)):
            t = random()
            x, y = at(path, t)
            x += G(0, w * 0.42)
            y += G(0, w * 0.38)
            u = G(angle, 0.35)
            n = U(0.52, 3.17) * w
            wid = U(0.16, 0.87) * w
            b = U(-0.51, 0.38) * wid
            col = var(mix(c, e, t), 8, 6, 6)
            dash(
                x,
                y,
                n * cos(u),
                n * sin(u),
                wid,
                col,
                U(0.29, 0.91),
                choice([FILBERT, KNIFE, HOG, BRIGHT, DRY]),
                mix(col, e, 0.33),
                p=[U(0.2, 0.84), 1.2, U(0.1, 0.8)],
                b=b,
                wet=U(0.02, 0.13),
            )
    # Distant flocks of small cloud scraps and flicks of pale sky.
    for x, y, dx, dy, w, c, n in [
        (387, 73, 124, 43, 14, "8896aa", 14),
        (640, 100, 124, 19, 8, "70a7ad", 16),
        (519, 179, 121, 31, 24, "f59d88", 28),
        (486, 240, 154, 53, 14, "fda889", 22),
        (464, 128, 91, 26, 16, "fac69c", 23),
        (368, 179, 101, 22, 27, "9183a1", 26),
        (588, 297, 95, 18, 15, "ffa768", 34),
        (558, 321, 166, 29, 12, "ff8b52", 21),
        (650, 359, 190, 24, 12, "ffc878", 21),
        (682, 384, 97, 5, 7, "ffe2ad", 18),
        (332, 342, 62, 21, 13, "f5aa7a", 19),
        (1342, 121, 166, -35, 22, "f98673", 27),
        (396, 466, 110, 7, 10, "ff9526", 16),
        (443, 525, 72, 4, 6, "ffba29", 17),
    ]:
        for i in range(n):
            t = G(0, 0.34)
            xx = x + t * dx
            yy = y + t * dy + G(0, w * 0.5)
            u = U(0.026, 0.33)
            dash(
                xx,
                yy,
                dx * u,
                dy * u + G(0, 2),
                U(0.9, w * 0.36),
                var(c, 10, 6),
                U(0.27, 0.75),
                choice([BRIGHT, DRY, HOG, KNIFE]),
                b=G(0, w * 0.1),
            )
