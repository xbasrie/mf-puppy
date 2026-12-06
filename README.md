# Draw the Cutest Puppy

[![make.fun · u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/xbasrie/mf-puppy/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/xbasrie/mf-puppy/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

An entry for the [Draw the Cutest Puppy](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8) bounty on [make.fun](https://make.fun).

## What it is

A program that draws one cute puppy image entirely with code — no photo,
no copied artwork. A front-facing cartoon pup with oversized glossy eyes,
floppy caramel ears, a pink tongue and a little red collar with a gold
heart tag, sitting on a grassy hill under a soft sky with a sun, clouds,
floating hearts, flowers, a ball, a bone and a butterfly.

## How to run

```sh
python3 main.py
```

It writes a single image to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output/entry.png`): a 900×900 PNG, well under the 1 MiB gate
limit. It uses only the Python standard library and Pillow, needs no
network, and writes no other files.

## How it is drawn

`main.py` builds the picture at double size (1800×1800) from Pillow
shapes — ellipses, polygons, arcs and rounded rectangles — then
downscales it to 900×900 with Lanczos resampling for smooth edges.
The sky is a hand-blended vertical gradient; the ears are rotated
ellipses pasted from their own layer; the eyes get layered highlights
and lashes for the "aww at first glance" look.
