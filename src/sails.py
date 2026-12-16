"""The red canvas. The two fans of spars in layout.py are the only underlying
geometry. Paint is carried in bowed sweeps between pairs of battens."""

from vessel import *


class Sail:
    def __init__(self, main):
        self.main = main
        self.leaves = MAIN if main else FORE
        self.mast = MAST if main else FMAST
        self.k = 1 if main else 0.71
        self.count = len(self.leaves) - 1
        self.bow = [-1, -7, -14, -16, -17, -16, -13, -5, 4] if main else [-1, -4, -6, -8, -9, -5, 2]
        self.inset = (
            [2.5, 5.1, 6.5, 4.1, 8.3, 7.1, 9.1, 6.3] if main else [3.4, 3.1, 3.5, 3.7, 4.7, 4.2]
        )

    def bamboo(self, i, t):
        p, q = self.leaves[i]
        s = 4 * t * (1 - t)
        h = self.bow[i] * s
        # A slightly twisted spar. The small flicks at the ends are deliberate.
        u = t
        r = interp(p, q, u)
        return off(
            r, h * 0.16 + 1.5 * s * sin(t * 4.6 + i * 0.31), h + s * 0.94 * sin(6 * t - i * 1.42)
        )

    def at(self, i, t, v):
        p, q = self.bamboo(i, t), self.bamboo(i + 1, t)
        a = interp(p, q, v)
        # Filled by the wind. A little negative space between the tips makes
        # each panel distinct without pinching the sail into a scalloped edge.
        lobe = 4 * v * (1 - v)
        hem = self.inset[i]
        inward = -hem * pow(t, 6) + (0.71 * hem) * pow(1 - t, 7)
        undulate = 1.29 * sin(11.4 * t + 2 * v + i * 3.5) + 0.91 * cos(21 * t - 0.13 * i + 2 * v)
        dx = lobe * (inward + sin(pi * t) * (-8 if self.main else -4.3))
        dy = lobe * (undulate + sin(pi * t) * (-2.1 + 1.4 * sin(i * 1.6)))
        return off(a, dx, dy)

    def mast_u(self, i, v):
        a, b = self.mast
        lo, hi = 0, 1
        for _ in range(10):
            t = (lo + hi) * 0.5
            x, y = self.at(i, t, v)
            xx = lerp(a[0], b[0], (y - a[1]) / (b[1] - a[1]))
            if x < xx:
                lo = t
            else:
                hi = t
        return (lo + hi) * 0.5

    def size(self, i, t):
        p, q = self.bamboo(i, t), self.bamboo(i + 1, t)
        a = direction(self.bamboo(i, t - 0.02), self.bamboo(i, t + 0.02))
        return max(8, abs((q[1] - p[1]) * cos(a) - (q[0] - p[0]) * sin(a)))

    def across(self, i, t0, t1, v, j=1, drift=0, n=9):
        out = []
        k = G(0, 0.11)
        for m in range(n):
            f = m / (n - 1)
            u = lerp(t0, t1, f)
            z = v + drift * (f - 0.5) + 0.28 * k * j * sin(f * pi)
            out.append(jitter(self.at(i, u, z), j))
        return out

    def palette(self, i, t, v):
        t, v = sat(t), sat(v)
        z = (i + v) / self.count
        # The whole sail is warmest near the light source. The immediate
        # shadow of a spar is followed by a secondary bounce from the panel.
        plane = ramp(
            [
                (0, "34142a"),
                (0.057, "4a0d1c"),
                (0.159, "7a0d1a"),
                (0.277, "a5111c"),
                (0.42, "ca1c12"),
                (0.54, "e52a0f"),
                (0.67, "f8440c"),
                (0.77, "ff6411"),
                (0.881, "ff8119"),
                (1, "ffbd37"),
            ],
            self.value(i, t, v),
        )
        cool = sm((t - 0.71) * 3.32) * sm((z - 0.21) * 1.27)
        return mix(plane, "620e34", cool * 0.21)

    def value(self, i, t, v):
        z = (i + v) / self.count
        ridge = sin(pi * min(1, max(0, v))) ** 0.61
        if self.main:
            # Broad, convex scarlet and cool, folded lower panels.
            value = 0.68 - 0.47 * t**1.8 - 0.31 * z**2.15
            value += 0.054 * sin(4.61 * t + z * 2.43)
            value += 0.06 * exp(-(((z - 0.35) / 0.25) ** 2) - ((t - 0.44) / 0.31) ** 2)
            value += 0.034 * sin(i * 2.34)
        else:
            value = 0.74 - 0.39 * t**1.56 - 0.18 * z * z
            value += 0.11 * exp(-(((z - 0.64) / 0.31) ** 2) - ((t - 0.14) / 0.36) ** 2)
            value += 0.044 * cos(i * 1.73)
        value += 0.201 * ridge - 0.048 - 0.15 * v**2.7 - 0.162 * exp(-v * v / 0.0064)
        value += 0.046 * sin(t * 21 + 4.51 * z + v * 0.77) + 0.057 * sin(43 * t - 9 * z - 0.7 * v)
        value += 0.105 * exp(-(((t - 0.048) / 0.076) ** 2)) - 0.152 * exp(-(((t - 0.94) / 0.061) ** 2))
        return sat(value)

    def cloth(self):
        for i in range(self.count):
            # The first layer runs down individual widths of fabric, so the
            # next, crosswise, pass can leave a sliver of warm weave visible.
            n = int(dist(*self.leaves[i + 1]) / (7.1 * self.k))
            for j in range(n):
                u = (j + 0.5) / n
                path = [self.at(i, u, t) for t in (0, 0.22, 0.49, 0.73, 1)]
                mark(
                    path,
                    14.3 * self.k,
                    self.palette(i, u, 0.27),
                    1,
                    BRIGHT,
                    [0.92, 1, 1, 1, 1],
                    self.palette(i, u, 0.77),
                    wet=0.019,
                    smooth=2,
                )
            # Follow the belly of the sheet with long, loaded brush marks.
            nb = ri(5, 7)
            for j in range(nb):
                v = (j + 0.45) / nb
                stops = [0, 0.16, 0.36, 0.62, 0.87, 1]
                if j % 2:
                    stops = [0, 0.12, 0.24, 0.48, 0.73, 0.93, 1]
                if i % 2:
                    stops = stops[::-1]
                for a, b in zip(stops, stops[1:]):
                    u0 = sat(a - copysign(U(0.022, 0.053), b - a))
                    u1 = sat(b + copysign(U(0.026, 0.06), b - a))
                    path = self.across(i, u0, u1, v, 0.79 * self.k, U(-0.068, 0.068), 7)
                    c = var(self.palette(i, u0, v), 7, 4)
                    e = var(self.palette(i, u1, v), 6, 5)
                    wid = [self.size(i, lerp(a, b, j / 6)) for j in range(7)]
                    # Ease off at the outside hem, especially at the narrow head.
                    for k in range(7):
                        u = lerp(u0, u1, k / 6)
                        wid[k] *= 0.45 + 0.55 * sm(min(u, 1 - u) * 27)
                        if i == 0 and j == 0:
                            wid[k] *= 0.75
                    mark(path, 1.76 / nb, c, 1, choice([BRIGHT, FILBERT, BRIGHT]), wid, e, wet=0.052)
            # Small directional variation of the weave and the shifting folds.
            for j in range(113 if self.main else 67):
                t = U(0.006, 0.98)
                v = U(0.032, 0.97)
                shape = self.size(i, t)
                u = sat(t + U(0.028, 0.43))
                if u > 0.99 and t > 0.93:
                    t = 0.83
                e = U(-0.13, 0.14)
                c = var(self.palette(i, t, v + e * 0.6), 10, 7, 4)
                c2 = var(self.palette(i, u, v - e * 0.56), 9, 5)
                path = self.across(i, t, u, v, U(0.32, 1.26) * self.k, -e, ri(3, 7))
                wid = shape * U(0.043, 0.26) * (0.55 + 0.45 * sm((1 - u) * 28))
                mark(
                    path,
                    wid,
                    c,
                    U(0.39, 0.86),
                    choice([SPLIT, BRIGHT, FILBERT, HOG, DRY]),
                    [U(0.16, 0.92), 1.08, U(0.09, 0.61)],
                    c2,
                    wet=0.13,
                )
            # Late light pools between darker folds. Drag one generous orange
            # across part of the fabric, losing the edge into the middle.
            for j in range(13):
                v = G(0.32, 0.14)
                if v < 0.07 or v > 0.64:
                    continue
                u = U(0, 0.36)
                end_t = u + U(0.12, 0.48)
                c = var(mix(self.palette(i, u, v), "ff9a13", U(0.09, 0.51)), 4)
                e = self.palette(i, end_t, v + 0.13)
                w = U(0.05, 0.16) * self.size(i, (u + end_t) * 0.5)
                mark(
                    self.across(i, u, end_t, v, 0.47, U(-0.11, 0.07)),
                    w,
                    c,
                    U(0.43, 0.85),
                    choice([HOG, DRY, SPLIT, KNIFE]),
                    [0.17, 1, U(0.09, 0.43)],
                    e,
                    wet=0.069,
                )
            # The darkest fold along the lower seam.
            for j in range(12):
                v = U(0.76, 1)
                u = U(0.02, 0.58)
                b = U(0.68, 1)
                c = mix(self.palette(i, u, v), "4b0d23", U(0.16, 0.58))
                e = mix(self.palette(i, b, v), "2b1024", U(0.19, 0.56))
                mark(
                    self.across(i, u, b, v, 0.67, U(-0.073, 0.08)),
                    U(0.044, 0.171) * self.size(i, 0.63),
                    c,
                    U(0.43, 0.87),
                    choice([SPLIT, HOG, DRY, FILBERT]),
                    [U(0.11, 0.81), 1, U(0.05, 0.57)],
                    e,
                    wet=0.14,
                )
            # Backlit mast and its softer shadow under the translucent cloth.
            for j, w, c, a, off0 in [
                (0, 24, "971529", 0.26, 0.02),
                (1, 15, "580918", 0.43, 0.003),
                (2, 8, "451320", 0.69, -0.008),
            ]:
                path = [self.at(i, self.mast_u(i, v) + off0, v) for v in (0.01, 0.33, 0.66, 1)]
                mark(
                    path,
                    w * self.k,
                    c,
                    a,
                    BRIGHT if j == 2 else WASH,
                    [0.86, 1, 0.92, 1.02],
                    tint(c, -5),
                    wet=0.09,
                )

    def underbatten(self):
        # Deep colour behind each spar before the narrower bamboo itself.
        for i in range(self.count + 1):
            p = [self.bamboo(i, j / 12) for j in range(13)]
            mark(p, 5.3 * self.k, "411222", 0.98, BRIGHT, [0.79, 1, 1.2, 0.94], TAR, smooth=2)


def red_sails():
    stage(
        "A first red",
        "Broad folds of scarlet and orange let the shadows of the masts show through the cloth.",
        7292,
    )
    for is_main in (False, True):
        s = Sail(is_main)
        s.cloth()
        s.underbatten()


def creases(s):
    # Each crease follows a small change in tension. Dark out from a corner,
    # then the rim picked up on the edge of the brush, and a few drag marks.
    for i in range(s.count):
        k = s.k

        def fold(path, w, shade, light, amount=0.8):
            real = [s.at(i, t, v) for t, v in path]
            direction0 = direction(real[0], real[-1])
            # The loaded side catches the light along one edge of a crease.
            normal = direction0 + (pi / 2 if cos(direction0) < 0 else -pi / 2)
            mark(
                real,
                w * 2.16,
                shade,
                0.35 * amount,
                WASH,
                [0.62, 1, 0.09],
                s.palette(i, *path[-1]),
                wet=0.16,
                smooth=3,
            )
            mark(
                real,
                w,
                shade,
                0.83 * amount,
                choice([HOG, BRIGHT, SPLIT]),
                [U(0.19, 1), 1, 0.05],
                mix(shade, s.palette(i, *path[-1]), 0.51),
                wet=0.06,
                smooth=3,
            )
            if light:
                ed = [point(p, normal, U(0.26, 0.8) * w) for p in real]
                mark(
                    ed,
                    w * U(0.19, 0.57),
                    light,
                    U(0.65, 0.93) * amount,
                    choice([KNIFE, HOG, BRIGHT]),
                    [0.14, 1, 0.09],
                    mix(light, s.palette(i, *path[-1]), 0.37),
                    wet=0.09,
                    smooth=3,
                )
            for _ in range(3):
                start = U(0.06, 0.38)
                stop = U(0.6, 1)
                shift = U(-1.5, 1.4) * w
                m = [
                    point(at(real, v), normal, shift * U(0.74, 1.2))
                    for v in (start, (start + stop) / 2, stop)
                ]
                g = shade if shift < 0 else light or shade
                mark(
                    m,
                    w * U(0.09, 0.43),
                    var(g),
                    amount * U(0.31, 0.63),
                    choice([HOG, DRY, LINER]),
                    [0.42, 1, 0.08],
                )

        # The spar casts a slightly variable shadow across the panel below.
        for t in range(4):
            v = U(0.041, 0.14)
            u = U(0.05, 0.63)
            end_t = U(0.71, 0.99)
            path = s.across(i, u, end_t, v, 0.79, 0.04)
            mark(
                path,
                U(0.04, 0.19) * s.size(i, u),
                "761023",
                U(0.26, 0.63),
                choice([BRIGHT, SPLIT, HOG]),
                [0.29, 1, 0.7, 0.17],
                "271025",
                wet=0.1,
            )
        # Tensile wrinkles fan inward from the boundary lashings.
        for j in range(4):
            t0 = U(0.018, 0.05)
            v0 = 0.09 if j % 2 == 0 else 0.86
            t1 = U(0.13, 0.42)
            v1 = U(0.36, 0.69)
            m = (lerp(t0, t1, U(0.28, 0.51)), lerp(v0, v1, U(0.36, 0.75)))
            fold(
                [(t0, v0), m, (t1, v1)],
                U(1.8, 6.7) * k,
                choice(["ac1d12", "b41a15", "e72c0a", "90211a"]),
                "ffa328",
                U(0.37, 0.83),
            )
        for j in range(6):
            v = 0.13 if j % 2 == 0 else 0.93
            end = U(0.43, 0.87)
            c = mix(s.palette(i, 0.838, v), "270c24", U(0.47, 0.96))
            fold(
                [(0.986, v), (U(0.79, 0.94), lerp(v, 0.5, U(0.37, 0.9))), (end, U(0.28, 0.68))],
                U(1.8, 7.4) * k,
                c,
                mix(s.palette(i, 0.73, 0.45), "ff6830", 0.39),
                U(0.41, 0.84),
            )
        # Broken curves forming the belly. Give each its own direction.
        for j in range(5):
            t0 = U(0.13, 0.63)
            v = U(0.12, 0.95)
            end = min(0.95, t0 + U(0.07, 0.37))
            e = U(-0.11, 0.18)
            if v + e > 1 or v + e < 0:
                e = -e
            c = s.palette(i, t0, v)
            fold(
                [(t0, v), (lerp(t0, end, 0.61), v + e * 0.3), (end, v + e)],
                U(1.8, 6) * k,
                mix(c, "680d24", U(0.31, 0.92)),
                mix(c, "ff8722", 0.43),
                U(0.39, 0.73),
            )
        # A line of lighter fabric above the lower batten, with the occasional
        # cool glancing stroke where the sky bounces off the burgundy.
        for j in range(7):
            t0 = U(0.14, 0.89)
            t1 = sat(t0 + U(0.046, 0.26))
            curve = s.across(i, t0, t1, U(0.76, 0.95), 0.53, U(-0.112, 0.05), 5)
            c = mix(s.palette(i, t0, 0.7), choice(["ff6e26", "ff3d11", "c45252"]), U(0.23, 0.57))
            mark(
                curve,
                k * U(1.35, 4.3),
                c,
                U(0.35, 0.76),
                choice([KNIFE, HOG, BRIGHT]),
                [U(0.17, 0.58), 1, 0.07],
                mix(c, "8d1532", U(0.17, 0.47)),
            )
        # Rare vertical scuffs of the broad dry brush.
        for j in range(22):
            t = U(0.019, 0.987)
            v = U(0.13, 0.87)
            end_t = sat(t + U(-0.046, 0.036))
            end_v = sat(v + U(0.11, 0.58))
            path = [
                s.at(i, t, v),
                s.at(i, lerp(t, end_t, 0.52), lerp(v, end_v, 0.5)),
                s.at(i, end_t, end_v),
            ]
            col = var(s.palette(i, t, v), 14, 12, 6)
            mark(
                path,
                U(3.8, 19) * k,
                col,
                U(0.16, 0.45),
                choice([HOG, DRY, SPLIT, BRIGHT]),
                [0.34, 1, 0.23],
            )
        # Hand-sewn vertical panel joints, some twice-repaired patches.
        seams = [0.133, 0.277, 0.424, 0.573, 0.711, 0.851] if s.main else [0.21, 0.418, 0.612, 0.799]
        for t in seams:
            tilt = U(-0.029, 0.021)
            # The bolt of canvas bows away from the mast as the sail fills.
            path = [
                s.at(i, t + tilt * v + 0.009 * sin(v * pi), v) for v in (0, 0.18, 0.37, 0.68, 0.84, 1)
            ]
            c = mix(s.palette(i, t, 0.33), "531022", 0.75)
            mark(
                path,
                U(1.26, 3.7) * k,
                c,
                U(0.29, 0.64),
                choice([SPLIT, HOG, BRIGHT]),
                [0.95, 0.7, 0.45, 1],
                smooth=2,
            )
            mark(
                [off(p, -1.53 * k, 0) for p in path],
                0.97 * k,
                mix(s.palette(i, t, 0.4), "ff9435", 0.69),
                U(0.37, 0.76),
                choice([HOG, LINER]),
                [0.74, 0.41, 0.91, 0.73],
                smooth=2,
            )
            if random() < 0.3:
                for j in range(6):
                    a = at(path, j / 6)
                    b = at(path, min(1, j / 6 + 0.083))
                    mark([jitter(a, 0.44), jitter(b, 0.44)], 0.84 * k, "531027", 0.71, LINER)
        # Patches on a few panels. A change of thread direction gives them away.
        patches = (
            {
                1: [(0.86, 0.62, 0.088, 0.24)],
                2: [(0.411, 0.26, 0.068, 0.42)],
                3: [(0.618, 0.72, 0.143, 0.26), (0.54, 0.65, 0.052, 0.17)],
                5: [(0.091, 0.42, 0.068, 0.38)],
                6: [(0.745, 0.295, 0.103, 0.29)],
                7: [(0.41, 0.41, 0.101, 0.48)],
            }
            if s.main
            else {
                1: [(0.13, 0.37, 0.12, 0.42)],
                2: [(0.69, 0.36, 0.11, 0.51)],
                4: [(0.37, 0.45, 0.16, 0.39)],
            }
        )
        for t, v, w, h in patches.get(i, []):
            p = [
                s.at(i, t + u * w, v + q * h)
                for u, q in [(-0.48, -0.37), (0.41, -0.48), (0.57, 0.42), (-0.36, 0.57)]
            ]
            c = mix(s.palette(i, t, v), choice(["8d1027", "ff4a17", "c63316", "e6873a"]), 0.39)
            band([p[0], p[1]], [p[3], p[2]], 8, 4.21 * k, c, HOG, 0.64, 0.12, 0.08, 7)
            mark(p + [p[0]], 1.03 * k, "631027", 0.62, HOG, [0.86, 0.49, 1, 0.81, 0.41])
            mark([p[0], p[1]], 0.91 * k, "fb8637", 0.6, KNIFE, [0.37, 1, 0.52])


def creased():
    stage(
        "Tension in the cloth",
        "The mast shows dimly through the fabric. A dry knife finds repaired seams, puckers at lashings and the ridges of diagonal folds.",
        5582,
    )
    for main in (False, True):
        creases(Sail(main))


def bind(s):
    k = s.k
    for i in range(s.count):
        # Dark hem along the trailing edge, glancing yellow along the luff.
        tip = [s.at(i, 1, v / 9) for v in range(10)]
        foot = [s.at(i, 0, v / 9) for v in range(10)]
        mark(tip, 6.1 * k, "491125", 0.93, BRIGHT, [0.81, 1.06, 0.77, 1], "221128", wet=0.03)
        mark(
            [off(p, -4.2 * k, -1.21) for p in tip],
            2.67 * k,
            "a32028",
            0.92,
            HOG,
            [1, 0.7, 0.89, 0.42],
            "751024",
        )
        mark([off(p, 1, 0) for p in tip], 1.35 * k, "1f1121", 0.96, LINER, [1, 0.91, 0.83, 1.02])
        mark(foot, 5.8 * k, "902014", 0.92, BRIGHT, [1, 0.92, 1.04, 0.91], "b03417")
        mark(
            [off(p, -2, 0) for p in foot],
            1.74 * k,
            "ffb235",
            0.98,
            KNIFE,
            [0.27, 0.77, 1, 0.67],
            "fd6522",
        )
        mark([off(p, 3, 0) for p in foot], 1.71 * k, "ff771f", 0.96, HOG, [0.57, 1, 0.62, 1], "f0380f")
        for j in range(7):
            u = U(0.09, 0.93)
            p = at(foot, u)
            q = at(foot, u + U(0.017, 0.16))
            a, b = U(-1, 1) * k, U(-0.44, 0.44) * k
            mark(
                [off(p, a, 0), off(q, b, 1)],
                U(0.54, 1.75) * k,
                choice(["ffc749", "ff9c17", "fd8622"]),
                0.99,
                KNIFE,
            )
        # Short bindings on the hem.
        for j in [0, 0.18, 0.98]:
            p = at(tip, j)
            dash(p[0] - 1, p[1], k * U(5, 12), k * G(2, 2), k * U(1.04, 2.6), "251221", 0.95, BRIGHT)
    for i in range(s.count + 1):
        upper = i == 0
        lower = i == s.count
        width = (7.36 if upper or lower else U(4.55, 6.51)) * k
        heeld = -U(7, 17) * k
        endd = U(6.5, 14) * k
        if upper:
            heeld = -21 * k
            endd = 19 * k
        if lower:
            endd = 26 * k
            heeld = -11 * k
        heel = point(s.bamboo(i, 0), direction(s.bamboo(i, 0), s.bamboo(i, 0.07)), heeld)
        tip = point(s.bamboo(i, 1), direction(s.bamboo(i, 0.93), s.bamboo(i, 1)), endd)
        points = [heel] + [s.bamboo(i, t / 17) for t in range(18)] + [tip]
        # Bare dark shaft on the near face of the sail.
        mark(
            points,
            width * 1.23,
            "35101d",
            0.99,
            BRIGHT,
            [1, 0.94, 0.99, 0.82, 0.73],
            TAR,
            wet=0.011,
            smooth=2,
        )
        mark(
            [off(p, 0, -0.29 * width) for p in points],
            width * 0.37,
            "98321b",
            0.96,
            BRIGHT,
            [0.74, 1, 0.84, 1, 0.77],
            "4f1d28",
            wet=0.041,
        )
        mark(
            [off(p, 0, -0.52 * width) for p in points],
            width * 0.183,
            "f0882d",
            0.94,
            KNIFE,
            [0.49, 1, 0.86, 0.46, 0.61],
            "982136",
            wet=0.02,
        )
        mark(
            [off(p, 0, width * 0.27) for p in points],
            width * 0.66,
            "270f1c",
            0.97,
            BRIGHT,
            [0.92, 0.96, 0.8, 0.92, 0.62],
            "0f1021",
            wet=0.031,
        )
        for z in range(17 if s.main else 10):
            t = U(-0.015, 0.96)
            u = t + U(0.03, 0.22)
            p = s.bamboo(i, t)
            q = s.bamboo(i, min(1, u))
            offset = G(-0.23 * width, 0.19 * width)
            col = choice(["c34319", "441019", "171522", "68191a", "130f1c", "983225"])
            mark(
                [off(p, 0, offset), off(q, 0, offset)],
                U(0.71, 2.39) * k,
                col,
                U(0.6, 0.98),
                choice([HOG, KNIFE, BRIGHT]),
                [0.42, 1, 0.19],
                mix(col, "201024", t),
            )
        # Splits of bamboo and the narrowest glints at the projecting tips.
        mark(
            [heel, s.bamboo(i, 0.07), s.bamboo(i, 0.24)],
            1.45 * k,
            "ffaf39",
            0.93,
            KNIFE,
            [0.57, 1, 0.19],
            "cf3a10",
        )
        mark(
            [s.bamboo(i, 0.94), s.bamboo(i, 1), tip],
            width * 0.79,
            "1a0e1e",
            0.99,
            BRIGHT,
            [0.59, 1, 0.71],
            TAR,
        )
        mark(
            [off(s.bamboo(i, 0.96), 0, -2.1 * k), off(tip, 0, -1.37 * k)],
            1.26 * k,
            "b45236",
            0.89,
            KNIFE,
        )
        for pos in [0.007, 0.992]:
            a = s.bamboo(i, pos)
            angle = direction(s.bamboo(i, pos - 0.06), s.bamboo(i, pos + 0.06))
            whipping(a, angle, width * 1.27, 3 if pos < 0.5 else 4)
        for p in [0.17, 0.37, 0.61, 0.73, 0.91]:
            if random() < 0.26:
                continue
            u = p + U(-0.043, 0.051)
            x, y = s.bamboo(i, u)
            n = direction(s.bamboo(i, u - 0.04), s.bamboo(i, u + 0.04)) + pi / 2
            a = point((x, y), n, -width * 0.69)
            b = point((x, y), n, width * 0.63)
            mark([a, b], width * 0.56, "38101c", 0.98, BRIGHT)
            mark([a, interp(a, b, 0.72)], width * 0.19, "b14921", 0.93, LINER, [0.66, 1, 0.16])
            mark([off(a, -0.71, 1), off(b, -0.71, 1)], width * 0.16, "281321", 0.93, LINER)
        # Binding at the mast; short dark wrapped turns with a copper edge.
        u = s.mast_u(min(s.count - 1, i), 1 if lower else 0)
        p = s.bamboo(i, u)
        a = direction(s.bamboo(i, u - 0.01), s.bamboo(i, u + 0.01))
        whipping(p, a, width * 1.66, 5 if lower or upper else 3)
        for j in range(ri(2, 4)):
            x, y = off(p, G(0, 2.8), -1.23 * k)
            mark(
                [(x - 3, y - 2.9 * k), (x + 0.32, y), (x + 3, y + 5.3 * k)],
                1.65 * k,
                "581421",
                0.98,
                LINER,
                [0.53, 1, 0.59],
            )
    # Tie line connecting two spars and a couple of loose ends fluttering.
    for i in range(s.count):
        p = s.bamboo(i, 1)
        q = s.bamboo(i + 1, 1)
        mark(
            [p, off(interp(p, q, 0.49), U(-2.7, 2.2) * k, U(-3.3, 1)), q],
            1.6 * k,
            "1b1020",
            0.91,
            LINER,
        )
        if i in [2, 5, 7]:
            a = s.bamboo(i, 0.98)
            mark(
                [a, off(a, 7, 8), off(a, 6, 18), off(a, 12, 25)],
                1.54 * k,
                "251525",
                0.94,
                LINER,
                [1, 0.73, 0.81, 0.12],
                smooth=3,
            )


def bamboo():
    stage(
        "Bamboo",
        "A thin warm line and a dark underside give each of the bent spars a round section. The projecting ends are wrapped in cord.",
        27831,
    )
    for main in (False, True):
        bind(Sail(main))


def pulley(p, k, ang):
    a = point(p, ang, -3.3 * k)
    b = point(p, ang, 3.6 * k)
    mark([a, b], 6.1 * k, "1a1020", 0.99, LINER, [0.61, 1, 0.72])
    mark([off(a, -k, 0), off(b, -k, 0)], 1.86 * k, "9f5629", 0.96, KNIFE, [0.36, 1, 0.51])
    ring(*p, 3.89 * k, "321c28", 1.12 * k, 0.71, ang)
    daub(*p, k * 1.6, "dc8d39", 0.96, FILBERT)


def stays():
    stage(
        "Running rigging",
        "Fine lines transmit the pull of the crew to the cloth. The loosened sheets make deeper arcs than the stays.",
        9162,
    )
    # Both sails are hung from the masthead by halyards going to the yard.
    for s, head in [(Sail(True), (876, 152)), (Sail(False), (668, 368))]:
        k = s.k
        for t, w, sag in [
            (0.006, 2.11, 1.56),
            (0.22, 1.04, 5.1),
            (0.43, 1.4, 4.1),
            (0.72, 1.43, 6.1),
            (0.918, 2.49, 1.6),
        ]:
            end = s.bamboo(0, t)
            cord(head, end, w * k, "2a1420", sag, 0.97, "1b1726", 0.14)
            if w > 2:
                pulley(interp(head, end, 0.81), k * 0.94, direction(head, end))
                cord(
                    off(head, -1, -2),
                    off(end, -2, -2),
                    0.81 * k,
                    "f98831",
                    sag * 1.1,
                    0.93,
                    "5a2927",
                    0.16,
                )
        # The narrow lengths of dark wood seen through, then actual near-side
        # rigging in selected places. A soft, interrupted reflected edge.
        for i in range(s.count):
            u0 = s.mast_u(i, 0)
            u1 = s.mast_u(i, 1)
            p = s.bamboo(i, u0)
            q = s.bamboo(i + 1, u1)
            cable = 3.11 * s.k
            start = off(p, -2.54 * k, 0)
            end = off(q, -2.54 * k, 0)
            cord(start, end, cable, "311321", U(0, 1.4), 0.89, "401321", 0.37)
            cord(
                off(start, -1.92 * k, 0),
                off(end, -1.92 * k, 0),
                0.85 * k,
                "ff7d20",
                U(0, 0.82),
                0.69,
                "d53b1b",
                0.32,
            )
            if i % 2 == 0:
                a = s.bamboo(i, s.mast_u(i, 0) + 0.02)
                b = s.bamboo(i + 1, u1 + 0.021)
                cord(a, b, 1.32 * k, "4b1726", 2.6, 0.7)
        # Tension along the luff and a short downward tug at each knot.
        for i in range(s.count):
            p = s.bamboo(i, 0)
            q = s.bamboo(i + 1, 0)
            a = off(p, -U(2, 9) * k, 0)
            b = off(q, -U(2, 5) * k, 0)
            cord(a, b, 1.41 * k, "311829", 1.85, 0.97)
            if i % 2 == 1:
                cord(off(p, -5 * k, 0), s.bamboo(i + 1, U(0.046, 0.12)), 1.41 * k, "6d201b", 1.1, 0.96)
                ring(*off(p, -4 * k, 2 * k), 4.83 * k, "2e1626", 1.24 * k, 0.39, 1.42)
    # Against the sky, the more distant upper stays are fine and softly lit.
    for a, b, w, t, g in [
        ((876, 155), (667, 369), 0.91, 32, 1),
        ((878, 145), (659, 371), 1.22, 12, 0.82),
        ((879, 165), (908, 797), 0.72, 21, 0.29),
        ((877, 155), (746, 807), 1.16, 17, 0.55),
        ((665, 381), (650, 765), 1.04, 4, 0.83),
        ((665, 362), (674, 767), 0.88, 8, 0.58),
        ((668, 368), (712, 784), 0.86, 5, 0.44),
    ]:
        cord(a, b, w, "251325", t, g, "1a1624")
    # Halyard tails. The sheet on the right is made up of a fan of bridles.
    fair = (1260, 666)
    s = Sail(True)
    for i, run in [(1, 24), (2, 32), (3, 42), (4, 27), (5, 19), (6, 8), (7, 2)]:
        a = off(s.bamboo(i, 1), 8, 0)
        b = off(fair, (i - 4) * 0.67, (i - 4) * 0.48)
        bulge = 14 * sin(0.61 * i) * 1.05 + run * 0.65
        c = interp(a, b, 0.5)
        q = off(c, bulge, run * 0.37)
        mark(
            [a, off(interp(a, q, 0.51), 2, 3), q, off(interp(q, b, 0.46), 1, 3), b],
            1.02 if i % 2 else 1.45,
            "221427",
            0.94,
            LINER,
            [0.91, 1, 0.83, 1, 0.91],
            smooth=4,
        )
        if i in [2, 5]:
            pulley(off(a, 3, 8), 0.72, 1.35)
    cord(fair, (1224, 769), 2.94, "25111e", 4, 0.99)
    cord(fair, (1231, 773), 1.36, "76372a", 6, 0.99)
    pulley(fair, 1.34, 1.57)
    cord((1168, 666), (1261, 664), 2.03, "1a1223", 14, 0.98)
    cord((1170, 664), (1204, 759), 2.39, "271323", 12, 0.99)
    cord((1172, 667), (1201, 753), 1.14, "873f27", 12, 0.81)
    cord((1161, 665), (1061, 731), 1.43, "291326", 5, 0.98)
    # Lines under the boom, avoiding the silhouette at work.
    for a, b, w, sag in [
        ((934, 637), (891, 793), 1.72, 4),
        ((929, 639), (926, 778), 0.86, 5),
        ((949, 645), (954, 805), 1.58, 6),
        ((1008, 655), (980, 803), 1.62, 7),
        ((1010, 652), (985, 797), 0.93, 9),
        ((886, 676), (904, 803), 1.28, 11),
        ((753, 709), (739, 806), 2.18, 5),
        ((755, 709), (745, 795), 1.16, 7),
        ((758, 706), (689, 779), 1.34, 3),
        ((808, 697), (783, 801), 1.42, 5),
        ((885, 677), (947, 794), 1.03, 6),
    ]:
        cord(a, b, w, "211727", sag, 0.97, "121321")
        if w > 1.6:
            pulley(interp(a, b, 0.79), 0.82, direction(a, b))
    # The foresail sheets converge across a sliver of negative space.
    s = Sail(False)
    for i in range(1, s.count + 1):
        p = off(s.bamboo(i, 1), 4, 0)
        q = (897, 688)
        r = off(interp(p, q, 0.46), 11 + 4 * sin(i), 12)
        mark([p, r, q], 0.97, "2c1422", 0.94, LINER, [0.88, 1, 0.72], smooth=4)
    pulley((897, 688), 0.88, 1.32)
    cord((897, 688), (912, 790), 2.22, "1e1626", 12, 0.99)
    # The busy end of the bowsprit, two ratlines and the bow-line back to the rail.
    for a, b, w, sag in [
        ((639, 498), (594, 743), 1.26, 3),
        ((663, 532), (643, 758), 1.12, 3),
        ((738, 687), (675, 748), 1.67, 13),
        ((751, 702), (640, 759), 1.44, 11),
        ((640, 751), (733, 790), 1.03, 28),
        ((673, 744), (795, 811), 1.24, 18),
        ((818, 696), (810, 811), 1.01, 7),
    ]:
        cord(a, b, w, "241325", sag, 0.89, "422332")
    for p, k, a in [
        ((603, 705), 1.01, 1.71),
        ((602, 712), 0.69, 1.71),
        ((624, 704), 0.84, 1.77),
        ((659, 690), 0.76, 1.63),
        ((748, 762), 0.87, 1.61),
        ((909, 761), 0.84, 1.35),
        ((994, 748), 0.78, 1.81),
    ]:
        pulley(p, k, a)
    # Lantern suspended from the short stay in front of the foremast.
    cord((658, 712), (706, 712), 1.37, "1c1726", 4.1)
    cord((667, 715), (667, 720), 1.56, TAR, 1)
    lantern(667, 731, 0.82)
