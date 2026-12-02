"""Forge Hub's cross mark with the anvil in steel: the anvil inside the medallion (every pixel between the rim's dark
red, row by row) recoloured shade for shade into Forge Store's steel, the nodes, bars and rim left gold.
Usage: steel_anvil_hub.py [in.png] [out.png]   (default Forge_HUB_Cross.png -> Forge_HUB_Steel.png)"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "Forge_HUB_Cross.png")
dst = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "Forge_HUB_Steel.png")
W, H = (int(v) for v in subprocess.run(["magick", src, "-format", "%w %h", "info:"], capture_output=True, text=True, check=True).stdout.split())
raw = bytearray(subprocess.run(["magick", src, "-depth", "8", "rgba:-"], capture_output=True, check=True).stdout)
hexc = lambda h: bytes.fromhex(h) + b"\xff"
RED = hexc("6c0208")
STEEL = {hexc("fdeca8"): hexc("fdfdfd"), hexc("fdbb21"): hexc("e6ecf6"), hexc("fda829"): hexc("c4cde3"),
         hexc("f46805"): hexc("667094"), hexc("b13003"): hexc("4e5675")}
px = lambda x, y: bytes(raw[(y * W + x) * 4:(y * W + x) * 4 + 4])
n = 0
for y in range(H):
    reds = [x for x in range(W) if px(x, y) == RED]
    if len(reds) < 2: continue
    for x in range(reds[0] + 1, reds[-1]):
        c = px(x, y)
        if c in STEEL:
            i = (y * W + x) * 4; raw[i:i + 4] = STEEL[c]; n += 1
subprocess.run(["magick", "-size", f"{W}x{H}", "-depth", "8", "rgba:-", f"PNG32:{dst}"], input=bytes(raw), check=True)
print(n, "anvil pixels in steel")
