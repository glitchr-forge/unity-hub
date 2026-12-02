"""Forge Hub's logo as clear pixel art, from the 80 px export: one colour per role (the export has four blacks for
the outline, nine dark reds in the medallion and four golds that differ by a few levels), the medallion's inside
one red so the anvil stands on it without streaks, the stray pixels under the side nodes removed.
Usage: clean_hub.py <Forge_HUB_Icon_80px.png> <out.png>"""
import subprocess, sys
src, dst = sys.argv[1:3]
W = H = 80
raw = bytearray(subprocess.run(["magick", src, "-depth", "8", "rgba:-"], capture_output=True, check=True).stdout)
def get(x, y): i = (y * W + x) * 4; return tuple(raw[i:i + 4])
def put(x, y, c): i = (y * W + x) * 4; raw[i:i + 4] = bytes(c)
hexc = lambda h: tuple(bytes.fromhex(h)) + (255,)
OUTLINE, RED = hexc("2d0102"), hexc("6c0208")
GOLD, LIGHT, PALE = hexc("fda829"), hexc("fdbb21"), hexc("fdeca8")
role = {}
for h in ("2d0102", "2d0002", "280102", "330102"): role[hexc(h)] = OUTLINE
for h in ("54040e", "6c030d", "6c0208", "63030d", "4d030c", "5b020f", "56020e", "4f010c", "610412"): role[hexc(h)] = RED
for h in ("fdaf1a", "fda829", "fda221"): role[hexc(h)] = GOLD
for y in range(H):
    for x in range(W):
        c = get(x, y)
        if c[3] and c in role: put(x, y, role[c])
# the medallion's inside: every outline or red pixel reached from its middle without crossing the gold and orange
# rim becomes the one red (the dark specks round the anvil were outline and near-black reds)
dark = {OUTLINE, RED}
seen, stack = set(), [(40, 31)]
assert get(40, 31) == RED
while stack:
    x, y = stack.pop()
    if (x, y) in seen or not (0 <= x < W and 0 <= y < H) or get(x, y) not in dark: continue
    seen.add((x, y)); stack += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
assert len(seen) < 900, len(seen)   # stayed inside the rim
for x, y in seen: put(x, y, RED)
# a red outside the medallion is a near-black red in the export's outline (the right node's corner): outline
loose = [(x, y) for y in range(H) for x in range(W) if get(x, y) == RED and (x, y) not in seen]
for x, y in loose: put(x, y, OUTLINE)
print(len(loose), "loose reds made outline:", loose)
# strays: an opaque pixel with no opaque neighbour on any of its four sides
for y in range(H):
    for x in range(W):
        if get(x, y)[3] and not any(0 <= x + i < W and 0 <= y + j < H and get(x + i, y + j)[3]
                                    for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))):
            put(x, y, (0, 0, 0, 0))
# the row of loose outline pixels under each side node (row 48): the node's foot is row 47
for x in list(range(4, 20)) + list(range(60, 76)):
    put(x, 48, (0, 0, 0, 0))
subprocess.run(["magick", "-size", f"{W}x{H}", "-depth", "8", "rgba:-", f"PNG32:{dst}"], input=bytes(raw), check=True)
print(len(seen), "pixels of the medallion's inside made one red")
