"""Hand tools used throughout the painting. Units are millimetre-like studio
coordinates. No raster source, polygon rasteriser or image feedback is used."""

from __future__ import annotations
from math import sin, cos, pi, exp, atan2, sqrt, hypot, floor, ceil, radians, copysign
from random import Random
import json

W, H = 1600, 1200
WASH, FILBERT, BRIGHT, DRY, LINER, KNIFE, MOP, SPLIT, HOG = range(9)
ground = 0xD8C39E
strokes = []
stages = []
rng = Random()
seeds = Random(43212)
U = rng.uniform
G = rng.gauss
choice = rng.choice
ri = rng.randint
random = rng.random


def seed(n):
    rng.seed(n)
    seeds.seed(n * 53 + 3341)


def stage(title, text, n):
    stages.append(dict(title=title, note=text, first=len(strokes)))
    seed(n)


def write(filename):
    data = dict(size=[W, H], ground=ground, stages=stages, strokes=strokes)
    with open(filename, "w", encoding="utf8") as out:
        json.dump(data, out, ensure_ascii=False, separators=(",", ":"))


def sat(t):
    return min(1, max(0, t))


def lerp(a, b, t):
    return a + (b - a) * t


def sm(t):
    t = sat(t)
    return t * t * (3 - 2 * t)


def rgb(c):
    if type(c) is str:
        return int(c.lstrip("#"), 16)
    return c


def split(c):
    c = rgb(c)
    return c >> 16, (c >> 8) & 255, c & 255


def byte(v):
    return int(min(255, max(0, v)) + 0.5)


def glue(r, g, b):
    return (byte(r) << 16) | (byte(g) << 8) | byte(b)


def mix(a, b, t=0.5):
    t = sat(t)
    r, g, l = split(a)
    R, K, B = split(b)
    return glue(lerp(r, R, t), lerp(g, K, t), lerp(l, B, t))


def ramp(stops, t):
    if t <= stops[0][0]:
        return rgb(stops[0][1])
    for (lo, c), (hi, d) in zip(stops, stops[1:]):
        if t < hi:
            return mix(c, d, (t - lo) / (hi - lo))
    return rgb(stops[-1][1])


def tint(c, delta=0, warm=0, green=0):
    r, g, b = split(c)
    return glue(r + delta + warm, g + delta + 0.14 * warm + green, b + delta - 0.84 * warm)


def var(c, v=7, t=6, h=3):
    return tint(c, G(0, v), G(0, t), G(0, h))


def add(p, q):
    return (p[0] + q[0], p[1] + q[1])


def off(p, x, y):
    return (p[0] + x, p[1] + y)


def interp(p, q, t):
    return (lerp(p[0], q[0], t), lerp(p[1], q[1], t))


def dist(p, q):
    return hypot(p[0] - q[0], p[1] - q[1])


def direction(p, q):
    return atan2(q[1] - p[1], q[0] - p[0])


def point(p, angle, rad):
    return off(p, cos(angle) * rad, sin(angle) * rad)


def jitter(p, n):
    return off(p, U(-n, n), U(-n, n))


def at(points, t):
    f = sat(t) * (len(points) - 1)
    i = min(int(f), len(points) - 2)
    return interp(points[i], points[i + 1], f - i)


def piece(nodes, x):  # linear function of x
    if x <= nodes[0][0]:
        return nodes[0][1]
    for (l, a), (r, b) in zip(nodes, nodes[1:]):
        if x <= r:
            return lerp(a, b, (x - l) / (r - l))
    return nodes[-1][1]


def quad(p, q, r, t):
    return interp(interp(p, q, t), interp(q, r, t), t)


def cubic(a, b, c, d, t):
    return interp(quad(a, b, c, t), quad(b, c, d, t), t)


def spline(points, m=4):
    """An interpolating spline for a loose turn of the wrist."""
    out = []
    for i in range(len(points) - 1):
        a, b, c, d = (
            points[max(i - 1, 0)],
            points[i],
            points[i + 1],
            points[min(i + 2, len(points) - 1)],
        )
        for j in range(m):
            t = j / m
            out.append(
                tuple(
                    B
                    + 0.5
                    * t
                    * ((C - A) + t * ((2 * A - 5 * B + 4 * C - D) + t * (3 * (B - C) + D - A)))
                    for A, B, C, D in zip(a, b, c, d)
                )
            )
    return out + [points[-1]]


def mark(points, w, c, a=1, br=FILBERT, p=None, end=None, wet=None, smooth=0):
    """Deposit one brush load. p is a series of relative pressures at the knots."""
    if a <= 0.002 or w <= 0.008 or len(points) < 2:
        return
    if p is None:
        p = [1, 1]
    elif isinstance(p, (int, float)):
        p = [1, p]
    if len(p) != len(points):
        if len(points) == 2 and len(p) > 2:
            points = [interp(points[0], points[1], i / (len(p) - 1)) for i in range(len(p))]
        else:

            def pressure(t):
                i = min(len(p) - 2, int(t))
                return lerp(p[i], p[i + 1], t - i)

            p = [pressure(i * (len(p) - 1) / (len(points) - 1)) for i in range(len(points))]
    pts = [(x, y, max(0.012, w * q)) for (x, y), q in zip(points, p)]
    if smooth and len(pts) > 2:
        pts = spline(pts, smooth)
    if (
        max(x + d for x, y, d in pts) < 0
        or min(x - d for x, y, d in pts) > W
        or max(y + d for x, y, d in pts) < 0
        or min(y - d for x, y, d in pts) > H
    ):
        return
    if all(abs(x - pts[0][0]) + abs(y - pts[0][1]) < 0.005 for x, y, d in pts[1:]):
        return
    knots = [round(d, 2) for x, y, wid in pts for d in (x, y, max(0.01, wid))]
    s = [br, rgb(c), rgb(end if end != None else c), round(sat(a), 3), seeds.randrange(1, 2**31), knots]
    if wet != None:
        s.append(round(wet, 3))
    # A flick wholly beyond the stretcher is a movement in air. Drop it
    # after drawing the seed so that the following loads keep their character.
    if any(
        all(sign * pt[axis] > edge + max(0.01, pt[2]) * 0.5 for pt in pts)
        for axis, sign, edge in ((0, -1, 0), (0, 1, W), (1, -1, 0), (1, 1, H))
    ):
        return
    strokes.append(s)


def line(x, y, X, Y, w, c, a=1, br=FILBERT, p=None, end=None, bend=0, wet=None):
    if not bend:
        mark([(x, y), (X, Y)], w, c, a, br, p, end, wet)
    else:
        r = direction((x, y), (X, Y)) + pi / 2
        m = point(((x + X) / 2, (y + Y) / 2), r, bend)
        mark([(x, y), m, (X, Y)], w, c, a, br, p, end, wet, smooth=3)


def dash(x, y, dx, dy, w, c, a=1, br=BRIGHT, end=None, p=None, b=0, wet=None):
    """A central position, a brush vector and a breadth."""
    if p == None:
        p = [U(0.42, 1), U(0.92, 1.19), U(0.15, 0.97)]
    line(x - dx * 0.5, y - dy * 0.5, x + dx * 0.5, y + dy * 0.5, w, c, a, br, p, end, b, wet)


def daub(x, y, w, c, a=1, br=FILBERT, asp=1, angle=0, end=None):
    s = w * 0.44 * asp
    dash(x, y, s * cos(angle), s * sin(angle), w, c, a, br, end, [0.81, 1, 0.75], wet=0.01)


def rag(points, rough=2, step=15, descend=0.55):
    """Break a line at several scales, preserving the corner positions."""

    def splitseg(a, b, v):
        d = dist(a, b)
        if d < step:
            return [a]
        z = point(interp(a, b, U(0.4, 0.6)), direction(a, b) + pi / 2, U(-v, v))
        return splitseg(a, z, v * descend) + splitseg(z, b, v * descend)

    return [p for a, b in zip(points, points[1:]) for p in splitseg(a, b, rough)] + [points[-1]]


def band(A, B, n, w, col, br=BRIGHT, a=1, tremor=0.1, along=0.12, grain=5, turn=False, wet=None):
    """A row of hand strokes crossing from one edge to the opposite edge."""
    for i in range(n):
        t = (i + 0.5) / n
        p = at(A, t)
        q = at(B, t)
        width = w(t) if callable(w) else w
        c = col(t) if callable(col) else col
        if type(c) is tuple:
            c, e = c
        else:
            e = c
        d = direction(p, q)
        mid = point(interp(p, q, U(0.35, 0.65)), d + pi / 2, U(-tremor, tremor) * width)
        p = point(p, d, U(-along, along) * width)
        q = point(q, d, U(-along, along) * width)
        if turn and i % 2:
            p, q, c, e = q, p, e, c
        mark(
            [p, mid, q],
            width,
            var(c, grain, grain * 0.62),
            a,
            br,
            [U(0.77, 1.08), U(0.9, 1.17), U(0.73, 1.12)],
            var(e, grain, grain * 0.66),
            wet,
        )


def block(outline, c, w=8, a=1, br=BRIGHT, angle=0, grain=4, edge=0.13, wet=0.018):
    """Hatch a closed contour with individual overlapping loaded strokes.
    The edge is set by the brush heel and by hand jitter, never by a mask."""
    x0, y0 = outline[0]
    cs = cos(angle)
    sn = sin(angle)
    coords = [((x - x0) * cs + (y - y0) * sn, (y - y0) * cs - (x - x0) * sn) for x, y in outline]
    lo, hi = min(q[1] for q in coords), max(q[1] for q in coords)
    if hi - lo < 0.001:
        return
    # Stripes overlap heavily enough that the more opaque loads can bind.
    n = max(1, ceil((hi - lo) / (w * 0.54)))
    ds = (hi - lo) / n
    for i in range(n):
        yy = lo + (i + 0.5) * ds
        xs = []
        for (x1, y1), (x2, y2) in zip(coords, coords[1:] + coords[:1]):
            if min(y1, y2) <= yy < max(y1, y2):
                xs.append(x1 + (x2 - x1) * ((yy - y1) / (y2 - y1)))
        xs.sort()
        for j in range(1, len(xs), 2):
            L, R = xs[j - 1], xs[j]
            if R - L < 0.002:
                continue
            d = min(w, ds * 2.2) * U(0.93, 1.16)
            d = min(d, max(1.26 * ds, (R - L) * 1.5))
            ql = L + U(-edge, edge) * d
            qr = R + U(-edge, edge) * d
            if qr <= ql:
                ql, qr = L, R
            if i % 2 == 1:
                ql, qr = qr, ql
            x = (ql + qr) * 0.5 * cs - yy * sn + x0
            y = (ql + qr) * 0.5 * sn + yy * cs + y0
            col = c(x, y) if callable(c) else c
            start = var(col, grain, grain * 0.68, grain * 0.28)
            end = var(col, grain, grain * 0.63, grain * 0.34)
            dash(
                x,
                y,
                (qr - ql) * cs,
                (qr - ql) * sn,
                d,
                start,
                a,
                br,
                end,
                [U(0.8, 1.03), U(0.91, 1.08), U(0.8, 1.07)],
                b=U(-0.065, 0.065) * d,
                wet=wet,
            )
