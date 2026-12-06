#!/usr/bin/env python3
"""Sunday 6 December 2026, summed up in one image.

A newspaper front page drawn from scratch with the Python standard library
only: no network, no files read, deterministic output. Writes
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png), 1024x1024 RGB.
"""
import os
import struct
import zlib

W, H = 1024, 1024

PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (163, 22, 33)
BLUE = (31, 78, 121)
GREY = (110, 110, 105)
LIGHT = (232, 226, 212)
ORANGE = (214, 106, 24)
GREEN = (46, 110, 62)
GOLD = (176, 141, 44)

# 5x7 bitmap font: each glyph is 7 rows of 5 pixels, '#' = on.
FONT = {
    'A': ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    'B': ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    'C': ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    'D': ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    'E': ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    'F': ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    'G': ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    'H': ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    'I': ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    'J': ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    'K': ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    'L': ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    'M': ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    'N': ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    'O': ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    'P': ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    'Q': ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    'R': ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    'S': ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    'T': ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    'U': ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    'V': ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    'W': ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    'X': ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    'Y': ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    'Z': ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    '0': ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    '1': ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    '2': ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    '3': ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    '4': ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    '5': ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    '6': ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    '7': ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    '8': ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    '9': ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    ' ': ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    '.': ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ',': ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ':': ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ';': ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '-': ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    '!': ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    '?': ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    '/': ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    '%': ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    '&': ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    '+': ("00000", "00100", "00100", "01110", "00100", "00100", "00000"),
    '=': ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
    '(': ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ')': ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    '$': ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
}


class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(c)

    def rect(self, x, y, w, h, c):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set(xx, yy, c)

    def hline(self, x, y, w, c):
        self.rect(x, y, w, 1, c)

    def vline(self, x, y, h, c):
        self.rect(x, y, 1, h, c)

    def disc(self, cx, cy, r, c):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.set(xx, yy, c)

    def ring(self, cx, cy, r, t, c):
        for yy in range(cy - r - t, cy + r + t + 1):
            for xx in range(cx - r - t, cx + r + t + 1):
                d2 = (xx - cx) ** 2 + (yy - cy) ** 2
                if (r - t) ** 2 <= d2 <= (r + t) ** 2:
                    self.set(xx, yy, c)

    def line(self, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        while True:
            self.set(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def text(self, x, y, s, scale, c):
        s = s.upper()
        cx = x
        for ch in s:
            g = FONT.get(ch, FONT[' '])
            for r, row in enumerate(g):
                for cc, bit in enumerate(row):
                    if bit == '1':
                        self.rect(cx + cc * scale, y + r * scale,
                                  scale, scale, c)
            cx += 6 * scale
        return cx

    def text_w(self, s, scale):
        return len(s) * 6 * scale - scale

    def center(self, y, s, scale, c, x0=0, x1=None):
        x1 = self.w if x1 is None else x1
        w = self.text_w(s, scale)
        self.text(x0 + (x1 - x0 - w) // 2, y, s, scale, c)


def wrap(s, max_chars):
    """Greedy word wrap to lines of at most max_chars characters."""
    lines, cur = [], ""
    for word in s.split(" "):
        if cur and len(cur) + 1 + len(word) > max_chars:
            lines.append(cur)
            cur = word
        else:
            cur = cur + " " + word if cur else word
    if cur:
        lines.append(cur)
    return lines


def para(cv, x, y, s, scale, c, max_chars, lh=None):
    lh = lh or (7 * scale + 3)
    for ln in wrap(s, max_chars):
        cv.text(x, y, ln, scale, c)
        y += lh
    return y


def png_bytes(cv):
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)
        raw += cv.px[y * stride:(y + 1) * stride]

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        out += struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
        return out

    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b""))


# ---------- pictograms (simple geometric motifs) ----------

def flag(cv, x, y, w, h):
    """Small US-flag motif: stripes + blue canton with star dots."""
    stripe = max(2, h // 13)
    for i in range(13):
        c = RED if i % 2 == 0 else PAPER
        cv.rect(x, y + i * stripe, w, stripe, c)
    cw, ch = w * 2 // 5, stripe * 7
    cv.rect(x, y, cw, ch, BLUE)
    for r in range(4):
        for cc in range(5):
            cv.disc(x + 8 + cc * (cw - 14) // 4,
                    y + 6 + r * (ch - 10) // 3, 2, PAPER)


def flame(cv, x, y, s):
    """A flame: layered teardrops of orange, gold and red."""
    cv.disc(x, y + 2 * s, 2 * s, ORANGE)
    cv.disc(x, y + s, int(1.4 * s), GOLD)
    cv.disc(x, y + 2 * s, s, RED)
    cv.line(x - 2 * s, y + 3 * s, x, y - 2 * s, ORANGE)
    cv.line(x + 2 * s, y + 3 * s, x, y - 2 * s, ORANGE)


def dunes(cv, x, y, w, h):
    """Desert sun over dunes."""
    cv.disc(x + w // 2, y + h // 3, h // 4, GOLD)
    cv.line(x, y + h - 6, x + w // 3, y + h // 2, GOLD)
    cv.line(x + w // 3, y + h // 2, x + 2 * w // 3, y + h - 8, GOLD)
    cv.line(x + 2 * w // 3, y + h - 8, x + w, y + h // 2 + 6, GOLD)


def mountain(cv, x, y, w, h):
    """A mine mountain with a shaft entrance."""
    cv.line(x, y + h, x + w // 2, y, GREY)
    cv.line(x + w // 2, y, x + w, y + h, GREY)
    cv.line(x + w // 2, y, x + w // 2 + 8, y + 10, PAPER)
    cv.line(x + w // 2, y, x + w // 2 - 8, y + 10, PAPER)
    cv.rect(x + w // 2 - 10, y + h - 18, 20, 18, INK)


def satellite(cv, x, y, w, h):
    """A satellite on its orbit ring."""
    cv.ring(x + w // 2, y + h // 2, w // 2 - 4, 2, GREY)
    cv.rect(x + w // 2 - 16, y + h // 2 - 8, 32, 16, BLUE)
    cv.rect(x + 4, y + h // 2 - 5, 22, 10, GOLD)
    cv.rect(x + w - 26, y + h // 2 - 5, 22, 10, GOLD)
    cv.disc(x + w // 2, y + h // 2, 4, RED)


def chip(cv, x, y, w, h):
    """A processor chip."""
    cv.rect(x + w // 4, y + h // 4, w // 2, h // 2, INK)
    cv.rect(x + w // 4 + 6, y + h // 4 + 6, w // 2 - 12, h // 2 - 12,
            GREEN)
    for i in range(4):
        px = x + w // 4 + 8 + i * (w // 2 - 16) // 3
        cv.rect(px, y + h // 4 - 8, 3, 8, INK)
        cv.rect(px, y + 3 * h // 4, 3, 8, INK)
        py = y + h // 4 + 8 + i * (h // 2 - 16) // 3
        cv.rect(x + w // 4 - 8, py, 8, 3, INK)
        cv.rect(x + 3 * w // 4, py, 8, 3, INK)


def lock(cv, x, y, w, h):
    """A padlock: shackle ring + body."""
    cv.ring(x + w // 2, y + h // 3, w // 4, 3, GOLD)
    cv.rect(x + w // 4, y + h // 2 - 4, w // 2, h // 2, GOLD)
    cv.disc(x + w // 2, y + 2 * h // 3, 4, INK)


def fab(cv, x, y, w, h):
    """A chip fab: buildings + chimney."""
    cv.rect(x, y + h // 2, w // 2, h // 2, BLUE)
    cv.rect(x + w // 2, y + h // 3, w // 2, 2 * h // 3, GREY)
    cv.rect(x + w - 14, y, 8, h // 2, INK)
    for i in range(3):
        cv.rect(x + 6 + i * (w // 2 - 12) // 3, y + h // 2 + 8, 8, 8,
                PAPER)


# ---------- layout helpers ----------

def kicker(cv, x, y, s, c=RED):
    cv.text(x, y, s, 2, c)
    return y + 7 * 2 + 6


def headline(cv, x, y, s, scale, max_chars, c=INK):
    for ln in wrap(s, max_chars):
        cv.text(x, y, ln, scale, c)
        y += 7 * scale + 4
    return y


def rule(cv, y, x0=32, x1=992, c=INK, t=2):
    cv.rect(x0, y, x1 - x0, t, c)
    return y + t


def main():
    cv = Canvas(W, H, PAPER)
    # outer border
    cv.rect(8, 8, W - 16, 3, INK)
    cv.rect(8, H - 11, W - 16, 3, INK)
    cv.rect(8, 8, 3, H - 16, INK)
    cv.rect(W - 11, 8, 3, H - 16, INK)

    # ---------- masthead ----------
    cv.center(28, "THE WORLD TODAY", 7, INK)
    rule(cv, 88)
    cv.text(32, 100, "ONE PAGE", 2, GREY)
    cv.center(98, "SUNDAY, 6 DECEMBER 2026", 3, INK)
    w = cv.text_w("ONE DAY", 2)
    cv.text(992 - w, 100, "ONE DAY", 2, GREY)
    rule(cv, 126, t=3)

    # ---------- lead: Fort Hood execution ----------
    y = kicker(cv, 32, 142, "UNITED STATES - FORT HOOD, TEXAS")
    y = headline(cv, 32, y + 4, "FIRST U.S. MILITARY EXECUTION SINCE 1961",
                 4, 27)
    y = para(cv, 32, y + 8,
             "A firing squad executed former Maj. Nidal Hasan on Saturday, "
             "17 years after he killed 13 people at the base. He was "
             "pronounced dead at 1:17 pm. The Supreme Court twice refused "
             "to halt it.", 2, INK, 55)
    cv.text(32, 318, "14 SOLDIERS - 4 LIVE ROUNDS - 55 FAMILIES WATCHED",
            2, RED)
    # lead panel: flag + first-in-65-years
    cv.rect(716, 140, 276, 212, LIGHT)
    cv.rect(716, 140, 276, 2, INK)
    cv.rect(716, 350, 276, 2, INK)
    cv.rect(716, 140, 2, 212, INK)
    cv.rect(990, 140, 2, 212, INK)
    flag(cv, 736, 160, 236, 91)
    cv.center(262, "FIRST IN", 3, INK, 716, 992)
    cv.center(290, "65 YEARS", 5, RED, 716, 992)
    cv.center(330, "SINCE 1961", 2, INK, 716, 992)
    rule(cv, 364)

    # ---------- row 2: China tunnel fire | Saudi / Houthis ----------
    y = kicker(cv, 32, 378, "CHINA")
    flame(cv, 448, 396, 9)
    y = headline(cv, 32, y + 4, "TUNNEL BLAZE KILLS 26", 3, 25)
    para(cv, 32, y + 6,
         "A truck caught fire in the Jikeng tunnel in Fujian late Friday. "
         "Smoke trapped the cars behind it. 22 died at the scene, 4 more "
         "in hospital. The driver is in custody.", 2, INK, 38)
    cv.vline(512, 378, 178, INK)
    y = kicker(cv, 532, 378, "YEMEN - SAUDI ARABIA")
    dunes(cv, 920, 376, 60, 30)
    y = headline(cv, 532, y + 4,
                 "COALITION HITS BACK, HOUTHIS THREATEN RIYADH", 3, 25)
    para(cv, 532, y + 6,
         "The Saudi-led coalition said it launched a decisive military "
         "response to Houthi attacks. The Iran-aligned group threatened "
         "Riyadh sites in turn.", 2, INK, 38)
    rule(cv, 568)

    # ---------- row 3: Pakistan | Ukraine | China space ----------
    y = kicker(cv, 32, 582, "PAKISTAN")
    y = headline(cv, 32, y + 4, "8 HOSTAGES KILLED AT BARRIK MINE", 3, 17)
    para(cv, 32, y + 6,
         "Militants hit Barrick's Reko Diq mine. An Australian and two "
         "South Africans are among the dead. All 7 gunmen were killed.",
         2, INK, 25)
    cv.vline(348, 582, 178, INK)
    kicker(cv, 360, 582, "UKRAINE")
    cv.center(606, "600,000", 5, RED, 360, 664)
    cv.center(648, "RUSSIAN TROOPS", 3, INK, 360, 664)
    cv.center(674, "KILLED, SAYS", 3, INK, 360, 664)
    cv.center(700, "UK SPY CHIEF", 3, INK, 360, 664)
    cv.center(730, "TOLL SINCE 2022", 2, GREY, 360, 664)
    cv.vline(676, 582, 178, INK)
    y = kicker(cv, 688, 582, "CHINA - SPACE")
    y = headline(cv, 688, y + 4, "SATELLITE SHOT DOWN A MISSILE", 3, 16)
    para(cv, 688, y + 6,
         "Reuters: China used an orbiting satellite to launch a "
         "projectile at a ground-fired missile. A first of its kind.",
         2, INK, 25)
    rule(cv, 772)

    # ---------- row 4: Nvidia | crypto flaw | TSMC ----------
    y = kicker(cv, 32, 786, "UNITED STATES - TECH")
    y = headline(cv, 32, y + 4, "NVIDIA DELAYS 10-Q FILING", 3, 16)
    para(cv, 32, y + 6,
         "Filing late over control lapses. Huang is under investigation.",
         2, INK, 25)
    cv.vline(348, 786, 148, INK)
    y = kicker(cv, 360, 786, "TECH - SECURITY")
    y = headline(cv, 360, y + 4, "CRYPTO FLAW FOUND BY AI LABS", 3, 16)
    para(cv, 360, y + 6,
         "OpenAI and Anthropic warn the maths under web security is weak.",
         2, INK, 25)
    cv.vline(676, 786, 148, INK)
    y = kicker(cv, 688, 786, "UNITED STATES - TRADE")
    y = headline(cv, 688, y + 4, "TSMC'S 5TH ARIZONA FAB", 3, 16)
    para(cv, 688, y + 6,
         "Trump attended and warned of 300% tariffs for firms not "
         "building in the US.", 2, INK, 25)
    rule(cv, 946)

    # ---------- footer ticker ----------
    cv.text(32, 958,
            "ALSO: MANGIONE 'NOT A HERO' * HOUSE DEMS WIN 258 SEATS, "
            "MOST SINCE 1992", 2, INK)
    cv.text(32, 980,
            "ICE SHOOTING: MAN CRITICAL * NIGERIA: 62 KILLED * CHINA "
            "MINE PROBE: 82 DEAD", 2, INK)

    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.png")
    with open(path, "wb") as f:
        f.write(png_bytes(cv))
    print("wrote", path)


if __name__ == "__main__":
    main()
