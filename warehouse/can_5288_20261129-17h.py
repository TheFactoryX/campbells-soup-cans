"""
Campbell's Soup Can #5288
Produced: 2026-11-29 17:52:38
Worker: Baidu: ERNIE-5.5-Flash-Preview (free) (baidu/ernie-5.5-flash-preview:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ❌ (missing print)

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One neurotic quote, projected at 24 frames per second of dread."""

import os
import random
import shutil
import sys
import textwrap
import time

# ---------------------------------------------------------------- terminal ---
if os.name == "nt":
    os.system("")                       # wake up the Windows console

ANIM = sys.stdout.isatty()
ENC = getattr(sys.stdout, "encoding", None) or "utf-8"


def nap(t):
    if ANIM:
        time.sleep(t)


def w(s):
    sys.stdout.write(s)
    sys.stdout.flush()


HOME, CLEAR = "\033[H", "\033[2J"
HIDE, SHOW, RST = "\033[?25l", "\033[?25h", "\033[0m"


def col(n):
    return "\033[38;5;%dm" % max(16, min(255, int(n)))


# ------------------------------------------------------------------- words ---
QUOTE = (
    "The universe is indifferent, which I find oddly comforting: if nothing "
    "matters, then my fourth-grade standing ovation doesn't matter either. "
    "Unfortunately my analyst disagrees. She's been unpacking that ovation for "
    "eleven years at two hundred dollars a session, and I'm beginning to think "
    "the meaninglessness of life is the only thing left in Manhattan that isn't "
    "going up in price."
)

FOOTER = "\u2014 overheard on the Upper West Side, probably by me"

# ------------------------------------------------------------ ascii safety ---
_ASCII = {
    "\u256d": "+", "\u256e": "+", "\u2570": "+", "\u256f": "+",
    "\u2500": "-", "\u2502": "|", "\u2588": "#", "\u2590": "|",
    "\u258c": "|", "\u2022": ".", "\u2014": "-", "\u2013": "-",
    "\u00b7": ".",
}


def enc(s):
    try:
        s.encode(ENC)
        return s
    except Exception:
        s = "".join(_ASCII.get(ch, ch) for ch in s)
        return s.encode("ascii", "replace").decode("ascii")


# ------------------------------------------------------------------ palette ---
FRAME, SPRO, QUOTEC, QUOTEB = 94, 100, 222, 229
SKIN, SWEATC, FOOTC, FINC = 252, 80, 245, 240

WIDTH = 60


def sprocket(width, dim):
    unit = "\u2590\u2588\u258c "
    s = (" " + unit * (width // 4 + 2))[:width]
    return col(SPRO - dim) + s + RST


def face(phase, dim):
    blink = (phase % 61) in (57, 58, 59)
    eye = "(-)" if blink else "(_)"
    rows = [
        "   .--------.   ",
        "  /  _    _  \\  ",
        " |  " + eye + "  " + eye + "  | ",
        " |     __     | ",
        "  \\   '--'   /  ",
        "   '--------'   ",
    ]
    cyc = phase % 70
    drops = ((1, 12), (2, 12), (3, 13), (4, 11), (4, 12))
    if 25 <= cyc < 50:
        r, c = drops[(cyc - 25) // 5]
        chars = list(rows[r])
        chars[c] = "\u2022"
        rows[r] = "".join(chars)
    skin = col(SKIN - dim)
    out = []
    for r in rows:
        out.append(skin + r.replace("\u2022", col(SWEATC - dim) + "\u2022" + skin) + RST)
    return out


def speck(width, dim, n=2):
    chars = [" "] * width
    for _ in range(n):
        chars[random.randrange(width)] = "\u00b7"
    return col(238 - dim) + "".join(chars) + RST


# -------------------------------------------------------------------- frame ---
def build(qlines, shown, cur, cur_on, phase, dim, face_on, spro, footer, fin):
    W = WIDTH
    qc = QUOTEB if (phase // 4) % 9 == 0 else QUOTEC
    L = []
    if spro:
        L.append(sprocket(W + 4, dim))
    L.append(col(FRAME - dim) + "\u256d" + "\u2500" * (W + 2) + "\u256e" + RST)
    if face_on:
        pad = max(0, (W + 2 - 16) // 2)
        tail = " " * max(0, W + 2 - pad - 16)
        for fl in face(phase, dim):
            L.append(col(FRAME - dim) + "\u2502" + RST + " " * pad + fl + tail
                     + col(FRAME - dim) + "\u2502" + RST)
    L.append(col(FRAME - dim) + "\u2502" + RST + speck(W + 2, dim)
             + col(FRAME - dim) + "\u2502" + RST)
    for i, line in enumerate(qlines):
        t = shown[i] if i < len(shown) else ""
        if i == cur:
            t += "\u258c" if cur_on else " "
        t = t[:W]
        L.append(col(FRAME - dim) + "\u2502 " + RST + col(qc - dim) + t + RST
                 + " " * max(0, W - len(t)) + col(FRAME - dim) + " \u2502" + RST)
    L.append(col(FRAME - dim) + "\u2502" + RST + speck(W + 2, dim)
             + col(FRAME - dim) + "\u2502" + RST)
    L.append(col(FRAME - dim) + "\u2570" + "\u2500" * (W + 2) + "\u256f" + RST)
    if spro:
        L.append(sprocket(W + 4, dim))
    L.append("")
    if footer:
        pad = max(0, (W + 4 - len(footer)) // 2)
        L.append(" " * pad + col(FOOTC - dim) + footer + RST)
    else:
        L.append("")
    L.append("")
    if fin:
        pad = max(0, (W + 4 - len(fin)) // 2)
        L.append(" " * pad + col(FINC - dim) + fin + RST)
    else:
        L.append("")
    return L


def render(lines):
    w(HOME + "\n".join(enc(x) + "\033[K" for x in lines))


# --------------------------------------------------------------------- main ---
def main():
    global WIDTH
    cols, rows = shutil.get_terminal_size((80, 24))
    WIDTH = max(30, min(64, cols - 12))
    qlines = textwrap.wrap(QUOTE, WIDTH, break_long_words=False,
                           break_on_hyphens=False) or [""]

    face_on, spro = True, True
    if len(qlines) + 16 > rows:
        face_on = False
    if len(qlines) + 10 > rows:
        spro = False

    if not ANIM:                      # piped output: one clean still frame
        render(build(qlines, list(qlines), None, False, 0, 0,
                     face_on, spro, FOOTER, ""))
        w(SHOW + "\n")
        return

    total = sum(len(x) for x in qlines)
    blank = [""] * len(qlines)
    phase = 0

    w(HIDE)
    try:
        # the projector warms up
        for d in (72, 24, 58, 6, 40, 12, 0):
            render(build(qlines, blank, None, False, phase, d,
                         face_on, spro, "", ""))
            phase += 1
            nap(0.075)

        # the quote is typed out, one neurotic character at a time
        k, cur_on = 0, True
        while k < total:
            shown, full, rem = [], 0, k
            for line in qlines:
                if rem >= len(line):
                    shown.append(line)
                    rem -= len(line)
                    full += 1
                elif rem > 0:
                    shown.append(line[:rem])
                    rem = 0
                else:
                    shown.append("")
            cur = full if (k < total and full < len(qlines)) else None
            render(build(qlines, shown, cur, cur_on, phase, 0,
                         face_on, spro, "", ""))
            phase += 1
            cur_on = (phase // 2) % 2 == 0
            k += 3
            nap(0.014)

        # a little idle dread while the credit fades in
        shown = list(qlines)
        for i in range(26):
            f = FOOTER[:max(0, min(len(FOOTER), (i - 4) * 3))]
            render(build(qlines, shown, None, False, phase, 0,
                         face_on, spro, f, ""))
            phase += 1
            nap(0.045)

        # fade to black
        for d in range(0, 80, 8):
            render(build(qlines, shown, None, False, phase, d,
                         face_on, spro, FOOTER, ""))
            phase += 1
            nap(0.05)

        # FIN, blinking, because of course it does
        w(CLEAR + HOME)
        for i in range(6):
            fin = "F  I  N" if i % 2 == 0 else ""
            pad = max(0, (cols - len(fin)) // 2)
            w(HOME + "\n" * max(0, rows // 2 - 1) + " " * pad
              + col(FINC) + fin + RST + "\033[K")
            nap(0.30)
        w("\n")
    except KeyboardInterrupt:
        w("\n")
    finally:
        w(SHOW)


if __name__ == "__main__":
    main()