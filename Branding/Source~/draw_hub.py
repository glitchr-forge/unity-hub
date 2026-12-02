"""Forge Hub's 32x32 mark: a steel monitor, the forge's anvil glowing teal on its screen, on a stand.
The Forge-Ready palette's steel (outline #040615 to highlight #FDFDFD) with a teal screen. Writes hub.rgba (32x32 RGBA)."""
import sys
W = H = 32
P = {'.': None, 'K': '040615', 'D': '1C1F35', 'S': '2D334D', 'M': '4E5675', 'm': '667094', 'L': '7B88A8',
     'l': '949FBF', 'H': 'C4CDE3', 'h': 'E6ECF6', 'W': 'FDFDFD',
     'a': '0A2E36', 'A': '0E3F48',            # screen, dark teal (top a touch lighter)
     'b': '138C8C', 'c': '2FD6C8', 'w': 'B8FFF4',   # anvil glow: shade, body, highlight
     'g': '1D5E66', 'o': 'FD8D26', 'O': 'FDCE0A'}   # glint on the glass, power light
g = [['.'] * W for _ in range(H)]
def put(x, y, ch): g[y][x] = ch
def rect(x0, y0, x1, y1, ch):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): put(x, y, ch)
# monitor: outline x 1..30, y 4..24, corners cut
rect(1, 4, 30, 24, 'K')
for x, y in ((1, 4), (30, 4), (1, 24), (30, 24)): put(x, y, '.')
# bezel: light at the top and left, darker right and bottom
rect(2, 5, 29, 23, 'm')
rect(2, 5, 29, 5, 'h'); rect(2, 6, 29, 6, 'H')
rect(2, 5, 2, 23, 'H'); rect(3, 6, 3, 22, 'l')
rect(29, 6, 29, 23, 'M'); rect(28, 7, 28, 21, 'L')
rect(3, 22, 28, 22, 'L'); rect(2, 23, 29, 23, 'S')
put(2, 5, 'W'); put(3, 5, 'W'); put(2, 6, 'W')
# screen x 5..26, y 8..20, inset with a dark rim
rect(4, 7, 27, 21, 'K')
rect(5, 8, 26, 20, 'a'); rect(5, 8, 26, 10, 'A')
for i in range(4): put(22 + i, 12 - i, 'g')         # a glint across the glass, top right
for i in range(2): put(24 + i, 13 - i, 'g')
# the anvil, 16 x 8, centred on the screen
anvil = ["...wwwwwwwwwwww.",
         "bcccccccccccccc.",
         ".bcccccccccccbb.",
         "...bbcccccccb...",
         "......cccc......",
         "......cccc......",
         "....cccccccc....",
         "...bbbbbbbbbb..."]
ax, ay = 8, 11
for j, row in enumerate(anvil):
    for i, ch in enumerate(row):
        if ch != '.': put(ax + i, ay + j, ch)
# power light on the chin
put(25, 22, 'O'); put(26, 22, 'o')
# stand: a neck and a foot
rect(13, 25, 18, 26, 'K'); rect(14, 25, 17, 26, 'M'); put(14, 25, 'L')
rect(9, 27, 22, 29, 'K'); rect(10, 27, 21, 28, 'l'); rect(10, 27, 21, 27, 'H')
rect(9, 27, 9, 27, '.'); rect(22, 27, 22, 27, '.')   # rounded foot
put(9, 28, 'K'); put(22, 28, 'K'); rect(10, 28, 21, 28, 'L')
out = bytearray()
for row in g:
    for ch in row:
        c = P[ch]
        out += bytes(4) if c is None else bytes.fromhex(c) + b'\xff'
open(sys.argv[1], 'wb').write(out)
