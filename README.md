# Rainbow Whirlpool

A rainbow whirlpool coded in pure Python. Colorful circles stack and spin into a hypnotic spiral.

Part of the **100 Days of Code** series by **Coding with Vishesh** (@codingwithvishesh).

## Tech
turtle + colorsys

## Setup
pip install pillow numpy imageio imageio-ffmpeg

## Run
```bash
python main.py
```

## Video (auto-saved)
When the drawing finishes, a vertical 1080x1920 (9:16) video named **rainbow_whirlpool.mp4** is saved in this same folder, ready to upload as an Instagram Reel.
Recording makes the run take about a minute longer than normal. You can tune it inside `main.py`:
`recorder.start("rainbow_whirlpool", every=2)` where a bigger `every` means a shorter video, and `zoom=` makes the drawing bigger or smaller.

## How it works
Each loop fills a circle with a slowly changing HSV color, then the turtle turns and steps back, stacking the circles into a spinning whirlpool.

## Follow
Instagram: @codingwithvishesh
