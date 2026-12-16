#!/usr/bin/env python3
"""Rebuild The Last Crossing from marks and brush physics. No image inputs."""

import argparse
import hashlib
import json
from pathlib import Path
from shutil import which
import subprocess as sp
import sys
import zipfile

HERE = Path(__file__).resolve().parent


def run(*args):
    print(">", *args, flush=True)
    sp.run([str(a) for a in args], cwd=HERE / "src", check=True)


def archive(directory, target):
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_STORED, allowZip64=True) as z:
        for p in sorted(directory.iterdir()):
            if p.name == "Guide.txt" or (p.suffix == ".png" and p.name[:2].isdigit()):
                z.write(p, "The Last Crossing - Stages/" + p.name)


def chapter_index(doc, plates):
    lines = [
        "THE LAST CROSSING",
        "Painting stages   /   " + format(len(doc["strokes"]), ",") + " strokes",
        "",
        "Each image shows the canvas after the listed strokes.",
        "Times refer to the full film at 60 frames per second.",
        "The last pair of digits gives the frame within the second.",
        "",
    ]
    for i, s in enumerate(doc["stages"]):
        n = s["first"] + 60
        end = doc["stages"][i + 1]["first"] if i + 1 < len(doc["stages"]) else len(doc["strokes"])
        lines.extend(
            [
                f"{i + 1:02}   {s['title']}   /   {n // 3600:02}:{n // 60 % 60:02}:{n % 60:02}   /   Strokes {s['first'] + 1:,}–{end:,}",
                s["note"],
                "",
            ]
        )
    (plates / "Guide.txt").write_text("\n".join(lines), encoding="utf8")


def build():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "target",
        nargs="?",
        choices=["all", "print", "stages", "movies", "short", "proof"],
        default="all",
    )
    parser.add_argument("--out", type=Path, default=HERE / "build")
    parser.add_argument(
        "--journal", type=Path, help="Use an existing ordered journal. Available for stages and movies."
    )
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    task = args.target
    if not which("node"):
        parser.error("Please install Node.js 22 or newer.")
    if task in ("all", "movies", "short") and not which("ffmpeg"):
        parser.error("Install FFmpeg with libx264 to export movies.")
    if args.journal and task in ("print", "all", "proof"):
        parser.error("This build target creates a new journal. Omit --journal.")
    journal = args.journal.resolve() if args.journal else out / "strokes.json"
    plates = out / "Stages"
    if not args.journal:
        motions = out / "motions.json"
        run(sys.executable, "-B", "paint.py", motions)
        if task == "proof":
            run("node", "render.js", motions, out / "Proof.png", 1600)
            return
        run("node", "render.js", motions, out / "The-Last-Crossing.png", 8000, "-", 0, 6, journal)
    data = journal.read_bytes()
    print("Journal SHA256", hashlib.sha256(data).hexdigest())
    doc = json.loads(data)
    if task in ("all", "movies", "short"):
        run("node", "movie.js", journal, out, "short" if task == "short" else "both", plates)
    if task == "stages":
        # Full-resolution painting and the exact same downsampling as the film.
        run("node", "plates.js", journal, plates)
    if task in ("all", "movies", "short", "stages"):
        chapter_index(doc, plates)
        archive(plates, out / "Painting-Stages.zip")


if __name__ == "__main__":
    build()
