"""Forge Hub's logo redrawn on a 32x32 grid for the small app icons (32 px and under, and 64 at 2): the same hub,
four gold nodes on spokes round the dark red medallion with its anvil, in the cleaned logo's 8 colours. The
80 px logo cannot be drawn by whole pixels that small; scaled down, it blurred. Writes the PNG named on the command line (Forge_HUB_Icon_32.png)."""
import subprocess, sys
W = H = 32
C = {'0': '2d0102', '1': 'fdbb21', '2': 'fda829', '3': 'f46805', '4': '6c0208', '5': 'fdeca8', '6': 'b13003'}
g = [['.'] * W for _ in range(H)]
def rect(x0, y0, x1, y1, ch):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): g[y][x] = ch
def node(x0, y0):   # a 6 x 6 node: outline, gold, a pale corner, an orange foot
    rect(x0, y0, x0 + 5, y0 + 5, '0')
    rect(x0 + 1, y0 + 1, x0 + 4, y0 + 4, '2')
    rect(x0 + 1, y0 + 1, x0 + 3, y0 + 1, '1'); g[y0 + 1][x0 + 1] = '5'
    rect(x0 + 1, y0 + 4, x0 + 4, y0 + 4, '3')
    for c in ((x0, y0), (x0 + 5, y0), (x0, y0 + 5), (x0 + 5, y0 + 5)): g[c[1]][c[0]] = '.'   # rounded corners
# spokes: 2 wide, outlined
rect(14, 5, 17, 26, '0'); rect(5, 14, 26, 17, '0')
rect(15, 6, 16, 25, '2'); rect(6, 15, 25, 16, '2')
rect(15, 6, 15, 25, '1'); rect(6, 15, 25, 15, '1')
# the medallion: an octagon, outline, a gold rim (light above, orange below), dark red inside
cx = cy = 15.5
def octa(r, k, ch, only=None):
    for y in range(H):
        for x in range(W):
            dx, dy = abs(x + 0.5 - cx - 0.5), abs(y + 0.5 - cy - 0.5)
            if dx <= r and dy <= r and dx + dy <= k:
                if only is None or only(x, y): g[y][x] = ch
octa(9, 12, '0')                                   # large: the arms to the nodes are 2 pixels
octa(8, 11, '2')
octa(8, 11, '3', lambda x, y: y >= 19)
octa(8, 11, '1', lambda x, y: y <= 9)
octa(6, 8.5, '4')
# the anvil, 10 x 6, centred: face, horn on the left, waist, foot
anvil = ["555555555",
         "122222222",
         ".3322223.",
         "...222...",
         "..22222..",
         ".3333333."]
for j, row in enumerate(anvil):
    for i, ch in enumerate(row):
        if ch != '.': g[13 + j][11 + i] = ch
# nodes last, over the spokes' ends
node(13, 0); node(13, 26); node(0, 13); node(26, 13)
out = bytearray()
for row in g:
    for ch in row: out += bytes(4) if ch == '.' else bytes.fromhex(C[ch]) + b'\xff'
subprocess.run(["magick", "-size", f"{W}x{H}", "-depth", "8", "rgba:-", f"PNG32:{sys.argv[1]}"], input=bytes(out), check=True)
