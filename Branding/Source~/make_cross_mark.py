#!/usr/bin/env python3
"""Forge Hub's cross mark (Forge_HUB_Cross.png, 72x70) from its pixel mark (Forge_HUB_Mark.png, 72x32).

The octagon with the anvil in the middle, a square on a bar on each of its four sides. The top and bottom arms are
the left and right arms mirrored across the diagonal (x <-> y), so their light stays on the top-left and their shade
on the bottom-right, and their bars cross the octagon's rim as the side ones do.
Usage: make_cross_mark.py   Needs magick.
"""
import os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
MARK = os.path.join(HERE, "Forge_HUB_Mark.png")
OUT = os.path.join(HERE, "Forge_HUB_Cross.png")

txt = subprocess.run(["magick", MARK, "txt:-"], capture_output=True, text=True, check=True).stdout
px = {}
for line in txt.splitlines():
    m = re.match(r"(\d+),(\d+): \((\d+),(\d+),(\d+),(\d+)\)", line)
    if m:
        x, y, r, g, b, a = map(int, m.groups())
        px[x, y] = (r, g, b, a)
MW, MH = 72, 32
ARM = 19                      # the arm's reach beyond the octagon (the octagon spans x 19..52)
W, H = MW, MH + 2 * ARM       # 72 x 70
out = {}


def put(x, y, p):
    if p[3]:
        out[x, y] = p


for (x, y), p in px.items():                  # the original mark, lowered by one arm
    put(x, y + ARM, p)
dx = (19 + 52) // 2 - (7 + 24) // 2           # the arms' rows 7..24 centred on the octagon's columns
for x in range(0, 21):                        # the left arm, x 0..20 (its bar crosses the rim at 19..20)
    for y in range(7, 25):
        put(y + dx, x, px[x, y])              # -> the top arm, rows 0..20
for x in range(51, MW):                       # the right arm, x 51..71
    for y in range(7, 25):
        put(y + dx, x - 51 + ARM + 30, px[x, y])  # -> the bottom arm, from the octagon's bottom rim (row 30)

lines = [f"# ImageMagick pixel enumeration: {W},{H},255,srgba"]
for y in range(H):
    for x in range(W):
        r, g, b, a = out.get((x, y), (0, 0, 0, 0))
        lines.append(f"{x},{y}: ({r},{g},{b},{a})")
subprocess.run(["magick", "txt:-", OUT], input="\n".join(lines) + "\n", text=True, check=True)
print(OUT, W, H)
