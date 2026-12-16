# The Last Crossing

A red-sailed junk crosses a mountain bay just as the lamps come on. The sun and the sails cast two paths of colour across the water. Look closely at the dark hull and you can pick out the net, a coil of rope, and two sailors working the lines.

[![The Last Crossing, a painted junk under vermilion sails at sunset](docs/painting.jpg)](https://github.com/WncFht/the-last-crossing/releases/download/v1.0.0/The-Last-Crossing.png)

**58,861 strokes · 25 stages · 8,000 × 6,000 pixels**

[Watch the short film](https://github.com/WncFht/the-last-crossing/releases/download/v1.0.0/Short-Film.mp4) · [Watch every stroke](https://github.com/WncFht/the-last-crossing/releases/download/v1.0.0/Every-Stroke.mp4) · [Download the stage paintings](https://github.com/WncFht/the-last-crossing/releases/download/v1.0.0/Painting-Stages.zip) · [Read the original prompt](PROMPT.md)

## Paint it yourself

Use Python 3.10+ and Node.js 22+ on a 64-bit machine. There are no pip or npm dependencies. For the movies, put FFmpeg with the libx264 encoder on your PATH.

```sh
git clone https://github.com/WncFht/the-last-crossing.git
cd the-last-crossing
python3 make.py proof
```

Open `build/Proof.png` for a quick 1,600 × 1,200 study. Run `python3 make.py all` to paint the master, save the stroke journal and all 25 stages, and encode both films. A full build uses several gigabytes of memory. Allow about 2 GB of free disk space. Use `--out PATH` to choose an output folder.

| Command | Result |
| --- | --- |
| `python3 make.py print` | Full-size sRGB PNG at 300 ppi and the ordered journal |
| `python3 make.py stages` | A print, 25 individual PNGs, a guide and a ZIP |
| `python3 make.py short` | Print, stages and a 2 min 07 s cut at 30 fps |
| `python3 make.py movies` | Print, stages and both films, including the 16 min 26 s cut at 60 fps |

To reuse the journal from a previous print, run `python3 make.py movies --journal build/strokes.json`. The journal contains brush instructions only. The renderer needs no photographs, textures, fonts, trained models or network connection. The README preview is an output of the painting process. You can delete the entire `docs` directory before running the code.

## From a blank canvas

1. [The painting sequence](src/paint.py) begins with a warm ground and a loose drawing of the masts, shores and solar disc. The composition lives in [layout.py](src/layout.py). Each stage has a fixed random seed so you can change one passage without shifting all the later brushwork.
2. [The brush tools](src/materials.py) turn gestures into paths with a diameter at each knot. A stroke carries a starting colour, an ending colour, opacity, a bristle seed and optional wetness. Even a solid shape is built up with overlapping strokes.
3. [The easel](src/brush.js) simulates nine tools, from a wet mop to a loaded knife. Pressure alters the footprint. Strands of a dry brush skip over the simulated linen. A wet brush picks up colour at the heel and sheds it along the path. A relief buffer catches light along the ridges.
4. Distant headlands lose contrast in [distance.py](src/distance.py). The [water](src/water.py) gets the broken gold and red reflections before the [hull](src/vessel.py) and [sails](src/sails.py) go in. This is why the boat appears in the water first.
5. [The film camera](src/movie.js) repaints the full canvas from the same journal. Each movie pixel averages 16 master pixels. At every stage boundary the camera checks the incremental frame against a fresh exposure of the entire canvas.

During visual review, the waves looked too steep for sheltered water. Lower crests let the two reflections read more clearly. Lifting the mainsail opened a sliver of sky above the cabin. A final pass rounded the sun with short arcs and shifted a rope away from the sailor at the stern.

## Counting the marks

The print run proposed 58,891 brush motions. Thirty left both colour and relief unchanged. The journal records the 58,861 marks that reached the canvas.

The full film has one second of bare linen, one frame per stroke, and four seconds on the final painting. That gives 59,161 frames at 60 fps. Individual hairlines can be hard to see at video resolution. The short film groups successive strokes, keeping the same order. Both silent H.264 files have 25 chapters.

For an exact stopping point, choose a stroke number from [the stage guide](docs/Stages.txt) and run this after the print build.

```sh
node src/render.js build/strokes.json build/Before-the-sails.png 2400 - 49529
```

The release build used Python 3.15.3, Node.js 26.12.1 and FFmpeg 9.1 on macOS. The journal and master reproduced byte for byte on the same machine. Different math libraries and encoders may produce slightly different bytes. The [release](https://github.com/WncFht/the-last-crossing/releases/tag/v1.0.0) includes SHA-256 checksums for the published files.

## License

The source code is available under the [MIT License](LICENSE).
