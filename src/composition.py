from layout import *


def groundcoat():
    stage(
        "Warm ground",
        "A thin preparation of burnt sienna and ochre. The linen stays visible through the first scrapings.",
        313,
    )
    # Fibres, left dry in places, are carried through subsequent coats.
    for i in range(28):
        x = i * 68 - 132
        line(
            x,
            1274,
            x + U(54, 210),
            -40,
            U(122, 188),
            var("a6593f", 6),
            0.75,
            WASH,
            [0.85, 1, 0.9],
            var("b77855"),
            U(-30, 40),
        )
    for _ in range(63):
        x, y = U(-120, 1600), U(-70, 1200)
        dash(
            x,
            y,
            U(239, 730),
            U(-112, 50),
            U(40, 180),
            choice(["d88a50", "652e36", "c55b34", "ebb66d"]),
            U(0.2, 0.5),
            DRY,
        )
    for y, col, width in [(HZ, "583332", 4), (742, "985133", 2.7), (895, "a34e36", 4.5)]:
        line(-25, y, 1630, y + 1, width, col, 0.74, HOG)

    def chalk(path, w=3.5, a=0.78, col="5e3230"):
        mark(rag(path, w * 0.83, 41), w, col, a, HOG)
        mark([jitter(p, 2.2) for p in path], w * 0.54, col, 0.68, LINER)

    for gesture in [
        [(-83, 29), (90, 117), (246, 179), (342, 228), (512, 293), (614, 302)],
        [(-16, 252), (212, 325), (297, 310), (419, 340), (535, 342)],
        [(1177, 283), (1322, 256), (1416, 182), (1620, 116)],
    ]:
        chalk(gesture, 4.6, 0.67)
    for shore in (L_MID, R_MID, L_NEAR, R_NEAR, FAR):
        chalk(shore, 5.1)
    for p in [SHEER, KEEL, MAST, FMAST]:
        chalk(p)
    for rig in [FORE, MAIN]:
        chalk([a for a, b in rig])
        chalk([b for a, b in rig])
        for leaf in rig:
            chalk(leaf, 2.7)
    chalk([(1040, 755), (1250, 722), (1232, 761)], 3.2)
    chalk([(592, 747), (710, 784)], 4)
    for mast in (FMAST, MAST):
        x, y = mast[0]
        chalk([(x, y), (x + 33, y - 18), (x + 87, y - 10), (x + 140, y - 33)], 5.3)
    for _ in range(2):
        ring = [
            (SX + SR * cos(i * pi / 13) + G(0, 1.3), SY + SR * sin(i * pi / 13) + G(0, 1.3))
            for i in range(27)
        ]
        chalk(ring, 4, 0.76, "fecf8a")
    for _ in range(96):
        y = U(670, 1273)
        x = G(SX - 35, (y - 623) * 0.21)
        dash(x, y, U(15, 184), G(0, 6), U(4, 23), "fbc07b", U(0.26, 0.7), SPLIT)
