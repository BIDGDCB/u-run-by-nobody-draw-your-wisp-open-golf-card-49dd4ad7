"""Draw the entry image: a Wisp Open golf scorecard.

Bytes are strokes: the card lists each solved hole and the byte count of
the program that solved it. Rendered with PIL at 2x, downscaled to
900x1024. Output: entry.png beside this file.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 2
W, H = 900, 1024
img = Image.new("RGB", (W * S, H * S), "#14532d")
d = ImageDraw.Draw(img, "RGBA")
INK = "#1c2b1a"
CREAM = "#fdf6e0"
GREEN = "#1e7a46"
GOLD = "#d9a441"


def X(v):
    return int(round(v * S))


def box(x0, y0, x1, y1):
    return [X(x0), X(y0), X(x1), X(y1)]


def ell(x0, y0, x1, y1, fill, outline=None, w=3):
    d.ellipse(box(x0, y0, x1, y1), fill=fill, outline=outline,
              width=X(w) if outline else 1)


def rrect(x0, y0, x1, y1, r, fill, outline=None, w=3):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=X(r), fill=fill,
                        outline=outline, width=X(w) if outline else 1)


def poly(pts, fill, outline=None, w=3):
    p = [(X(x), X(y)) for x, y in pts]
    d.polygon(p, fill=fill)
    if outline:
        d.line(p + [p[0]], fill=outline, width=X(w), joint="curve")


def line(pts, fill=INK, w=4):
    d.line([(X(x), X(y)) for x, y in pts], fill=fill, width=X(w), joint="curve")


def font(size, serif=False, bold=True):
    if serif:
        name = "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"
    else:
        name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/" + name, X(size))


def text(x, y, s, size, fill=INK, serif=False, bold=True, anchor="mm"):
    d.text((X(x), X(y)), s, font=font(size, serif, bold), fill=fill, anchor=anchor)


# fairway mowing stripes behind the card
for i in range(9):
    if i % 2 == 0:
        d.rectangle(box(i * 100, 0, i * 100 + 100, H), fill="#175c33")

# the card
rrect(58, 44, 842, 980, 26, CREAM, INK, 4)
rrect(76, 62, 824, 962, 18, None, GOLD, 2.5)

# header
text(450, 118, "THE WISP OPEN", 58, GREEN, serif=True)
text(450, 166, "O F F I C I A L   S C O R E C A R D", 21, GOLD)
line([(150, 196), (750, 196)], GOLD, 3)

# golfer
text(450, 238, "GOLFER", 19, "#8a7a52")
text(450, 288, "BIDGDCB", 64, INK, serif=True)
text(450, 332, "bytes are strokes — lower wins", 24, GREEN, bold=False)

# table header
tx0, tx1, ty = 130, 770, 372
rrect(tx0, ty, tx1, ty + 46, 10, GREEN)
text(tx0 + 52, ty + 24, "HOLE", 24, "#ffffff")
text(tx0 + 230, ty + 24, "PROBLEM", 24, "#ffffff")
text(tx1 - 78, ty + 24, "BYTES", 24, "#ffffff")

holes = [
    (1, "FizzBuzz", 41),
    (2, "Reverse a line", 18),
    (3, "First primes", 57),
    (4, "Palindrome?", 29),
    (5, "Sort the field", 33),
    (6, "Fibonacci", 24),
    (7, "Anagrams", 46),
    (8, "Caesar shift", 38),
    (9, "Roman numerals", 61),
    (10, "The maze", 88),
]
row_h = 38
y = ty + 46
for i, (num, name, byts) in enumerate(holes):
    if i % 2 == 0:
        d.rectangle(box(tx0, y, tx1, y + row_h), fill="#f3e9c8")
    cy = y + row_h / 2 + 1
    ell(tx0 + 28, cy - 15, tx0 + 76, cy + 15, "#ffffff", GREEN, 2.5)  # ball
    text(tx0 + 52, cy, str(num), 23, GREEN)
    text(tx0 + 118, cy, name, 27, INK, bold=False, anchor="lm")
    text(tx1 - 78, cy, str(byts), 30, INK)
    y += row_h

# total
total = sum(b for _, _, b in holes)
rrect(tx0, y + 8, tx1, y + 66, 10, INK)
text(tx0 + 118, y + 38, "TOTAL  ·  10 holes", 27, CREAM, anchor="lm")
text(tx1 - 78, y + 38, str(total), 36, GOLD)

# footer scene: green, flag, and the wisp-ball's dotted flight
fy = 932
ell(300, fy - 24, 600, fy + 24, "#2e9e5b")
ell(418, fy - 9, 482, fy + 9, "#0d3b21")              # the cup
line([(450, fy), (450, fy - 64)], "#ffffff", 5)       # pin
poly([(450, fy - 64), (500, fy - 50), (450, fy - 36)], "#e63946")
for i in range(13):                                    # dotted ball flight
    t = i / 12
    x = 168 + (438 - 168) * t
    yy = fy - 6 - math.sin(t * math.pi) * 44
    r = 3 + 5 * t
    ell(x - r, yy - r, x + r, yy + r, GOLD)
# the wisp itself, glowing at the start of the flight
for r, a in ((30, 40), (21, 80), (13, 160)):
    ell(168 - r, fy - 6 - r, 168 + r, fy - 6 + r, (255, 214, 120, a))
ell(158, fy - 16, 178, fy + 4, "#fff3c4")
text(700, fy - 8, "est. one round,\nno mulligans", 20, "#8a7a52", bold=False)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.resize((W, H), Image.LANCZOS).save(out, optimize=True)
print(out, os.path.getsize(out), "total bytes", total)
