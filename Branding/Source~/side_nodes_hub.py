"""Forge Hub's mark with two nodes: the top and bottom nodes and their stems taken off the four-node sprite, the rim
closed where they met it, and the left and right nodes drawn larger (20 px square) in the sprite's own shading.
Usage: side_nodes_hub.py <Forge_HUB_Icon_sprite.png> <out.png> [node size] [arm trim]
The arm trim takes that many columns off each arm, so the mark stays 72 px wide (twice that fills the 160 px icon)."""
import subprocess, sys
src, dst = sys.argv[1:3]
N = int(sys.argv[3]) if len(sys.argv) > 3 else 20
T = int(sys.argv[4]) if len(sys.argv) > 4 else 0
W, H = 72, 65
raw = subprocess.run(["magick", src, "-depth", "8", "rgba:-"], capture_output=True, check=True).stdout
px = [[tuple(raw[(y * W + x) * 4:(y * W + x) * 4 + 4]) for x in range(W)] for y in range(H)]
hexc = lambda h: tuple(bytes.fromhex(h)) + (255,)
A, B, C, D, E, F = (hexc(h) for h in ("2d0102", "fdbb21", "fdeca8", "fda829", "f46805", "b13003"))
NONE = (0, 0, 0, 0)
# the stems where they meet the rim: outline above and below, the rim's own colour inside
for y in (17, 18, 47, 48):
    for x in range(32, 40): px[y][x] = A
for y in (19, 20):
    for x in range(30, 41):
        if px[y][x] == B: px[y][x] = D
for y in (45, 46):
    for x in range(30, 41):
        if px[y][x] == D: px[y][x] = E
# the medallion and the two arms: rows 17-48, columns 14-57
top, bottom, left, right = 17, 48, 14 + T, 57 - T
core = [row[left:right + 1] for row in px[top:bottom + 1]]
ch, cw = len(core), len(core[0])
def node():
    """An N x N node: 2 px outline with cut corners, light top and left, shaded right and bottom."""
    g = [[A] * N for _ in range(N)]
    for c in ((0, 0), (0, 1), (1, 0), (0, N - 1), (0, N - 2), (1, N - 1), (N - 1, 0), (N - 2, 0), (N - 1, 1),
              (N - 1, N - 1), (N - 1, N - 2), (N - 2, N - 1)):
        g[c[0]][c[1]] = NONE
    n = N - 4
    for iy in range(n):
        for ix in range(n):
            if (ix, iy) in ((0, 0), (n - 1, 0), (0, n - 1), (n - 1, n - 1)): v = A
            elif iy >= n - 2: v = F if 0 < ix < n - 1 else E
            elif ix >= n - 2: v = E
            elif iy == 0: v = B if ix == n - 3 else C
            elif ix == 0: v = C if iy < n - 3 else D
            elif ix == 1 and iy == 1: v = C
            else: v = D
            g[iy + 2][ix + 2] = v
    return g
nd = node()
OW = N - 2 + cw + N - 2
mid = 33 - top                                  # the arms' middle row in the core
oy = max(0, N // 2 - mid)
OH = max(ch + oy, mid + oy + N - N // 2)
out = [[NONE] * OW for _ in range(OH)]
ny = mid + oy - N // 2 + (1 if N % 2 == 0 else 0) - 1
for y in range(N):
    for x in range(N):
        if nd[y][x][3]:
            out[ny + y][x] = nd[y][x]; out[ny + y][OW - N + x] = nd[y][x]
for y in range(ch):
    for x in range(cw):
        if core[y][x][3]: out[oy + y][N - 2 + x] = core[y][x]
flat = b"".join(bytes(c) for row in out for c in row)
subprocess.run(["magick", "-size", f"{OW}x{OH}", "-depth", "8", "rgba:-", f"PNG32:{dst}"], input=flat, check=True)
print(f"{OW}x{OH}")
