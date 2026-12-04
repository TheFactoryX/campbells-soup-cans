"""
Campbell's Soup Can #5295
Produced: 2026-12-04 09:09:44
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
"""
a small existential crisis, rendered in ANSI.

A candle, a thought, and one deeply neurotic sentence.
Pure stdlib.  Runs for about eight seconds, then leaves the scene on screen.
"""

import os
import random
import shutil
import sys
import time

# --------------------------------------------------------------------- setup

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

if os.name == "nt":
    os.system("")  # wake ANSI up on legacy Windows consoles

RST = "\033[0m"


def w(s):
    sys.stdout.write(s)
    sys.stdout.flush()


def at(row, col):
    w("\033[{};{}H".format(row, col))


def fg(n):
    return "\033[38;5;{}m".format(n)


def hide_cursor():
    w("\033[?25l")


def show_cursor():
    w("\033[?25h")


# -------------------------------------------------------------------- colour

RAMP = [220, 214, 208, 202, 196, 160, 124, 88, 54, 30,
        36, 42, 48, 54, 60, 66]
WARM = [231, 230, 228, 226, 220, 214, 208, 202]


def ramp(i, n):
    if n <= 1:
        return RAMP[0]
    return RAMP[int(i / (n - 1) * (len(RAMP) - 1) + 0.5)]


def warm(i, n):
    if n <= 1:
        return WARM[0]
    return WARM[int(i / (n - 1) * (len(WARM) - 1) + 0.5)]


# --------------------------------------------------------------------- scene

BODY = [
    "     |     ",
    "  _______  ",
    " |_______| ",
    " |_______| ",
    " |_______| ",
    "  -------  ",
]
BODY_COLS = [240, 250, 252, 250, 245, 240]

FLAMES = [
    ["     /\\    ",
     "    /  \\   ",
     "   /    \\  ",
     "  (      ) ",
     "   \\____/  "],
    ["    /\\     ",
     "    /  \\   ",
     "   /    \\  ",
     "  (      ) ",
     "   \\____/  "],
    ["      /\\   ",
     "    /  \\   ",
     "   /    \\  ",
     "  (      ) ",
     "   \\____/  "],
    ["     /\\    ",
     "    /  \\   ",
     "   / .. \\  ",
     "  (      ) ",
     "   \\____/  "],
]
FLAME_COLS = [227, 220, 214, 208, 202]

GLOW = [
    (1, 0, "\u00b7", 130),
    (2, 10, "\u00b7", 130),
    (3, 0, "\u02d9", 94),
    (3, 10, "\u02d9", 94),
    (4, 1, "\u00b7", 94),
    (4, 9, "\u00b7", 94),
]

QUOTE = ("I finally achieved inner peace \u2014 it was hiding in the couch "
         "cushions, next to my car keys and the concept of free will.")

SIGNATURE = "\u2014 overheard in a therapist's waiting room"


def draw_flame(top, left, frame, cols):
    for i, line in enumerate(frame):
        at(top + i, left)
        w("{}{}{}".format(fg(cols[i]), line, RST))


def draw_glow(top, left):
    for dr, dc, ch, col in GLOW:
        at(top + dr, left + dc)
        w("{}{}{}".format(fg(col), ch, RST))


def clear_glow(top, left):
    for dr, dc, ch, col in GLOW:
        at(top + dr, left + dc)
        w(" ")


def draw_body(top, left):
    for i, line in enumerate(BODY):
        at(top + 5 + i, left)
        w("{}{}{}".format(fg(BODY_COLS[i]), line, RST))


def flicker(top, left, n, delay):
    for _ in range(n):
        draw_flame(top, left, random.choice(FLAMES), FLAME_COLS)
        draw_glow(top, left)
        time.sleep(delay)


def gutter(top, left):
    """The flame shrinks, dies, leaves an ember, then smoke."""
    small = ["     /\\    ",
             "    /  \\   ",
             "   /____\\  "]
    for cols in ([130, 94, 58], [94, 58, 52], [58, 52, 52]):
        draw_flame(top, left, small, cols)
        draw_glow(top, left)
        time.sleep(0.22)

    for i in range(5):
        at(top + i, left)
        w(" " * 11)
    clear_glow(top, left)

    at(top + 5, left + 5)
    w("{}\u2022{}".format(fg(88), RST))
    time.sleep(0.35)
    at(top + 5, left + 5)
    w("{}\u2022{}".format(fg(52), RST))
    time.sleep(0.35)
    at(top + 5, left + 5)
    w("{}|{}".format(fg(240), RST))


def smoke(top, left):
    puffs = [
        (-1, 0, "\u00b7", 250),
        (-2, 1, "'", 245),
        (-3, -1, ",", 240),
        (-4, 0, "\u00b7", 238),
        (-5, 1, "'", 236),
        (-6, 0, ".", 236),
    ]
    for dr, dc, ch, col in puffs:
        at(top + 5 + dr, left + 5 + dc)
        w("{}{}{}".format(fg(col), ch, RST))
        time.sleep(0.14)


# ----------------------------------------------------------------- typography

def wrap(text, width):
    words = text.split(" ")
    lines, cur = [], ""
    for word in words:
        if not cur:
            cur = word
        elif len(cur) + 1 + len(word) <= width:
            cur = cur + " " + word
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_box(top, left, inner_w, n_lines):
    total = inner_w + 2

    for i in range(total):
        at(top, left + i)
        ch = "\u256d" if i == 0 else ("\u256e" if i == total - 1 else "\u2500")
        w("{}{}{}".format(fg(ramp(i, total)), ch, RST))

    for j in range(n_lines + 2):
        row = top + 1 + j
        at(row, left)
        w("{}{}{}".format(fg(ramp(0, total)), "\u2502", RST))
        at(row, left + 1)
        w(" " * inner_w)
        at(row, left + total - 1)
        w("{}{}{}".format(fg(ramp(total - 1, total)), "\u2502", RST))

    bottom = top + n_lines + 3
    for i in range(total):
        at(bottom, left + i)
        ch = "\u2570" if i == 0 else ("\u256f" if i == total - 1 else "\u2500")
        w("{}{}{}".format(fg(ramp(i, total)), ch, RST))


def type_lines(top, left, lines, delay):
    for j, line in enumerate(lines):
        row = top + 2 + j
        at(row, left + 3)
        n = len(line)
        for i, ch in enumerate(line):
            w("{}{}".format(fg(warm(i, n)), ch))
            time.sleep(delay * random.uniform(0.5, 1.7))
        w(RST)


def blink_cursor(row, col, times, delay):
    for _ in range(times):
        at(row, col)
        w("{}\u258c{}".format(fg(255), RST))
        time.sleep(delay)
        at(row, col)
        w(" ")
        time.sleep(delay)


# ------------------------------------------------------------------- ambience

def starfield(cols, rows):
    count = max(1, min(110, cols * rows // 60))
    field = []
    for _ in range(count):
        r = random.randint(1, rows)
        c = random.randint(1, cols)
        ch = random.choice("\u00b7\u02d9.*+`'")
        col = random.choice([238, 240, 242, 245, 248, 250, 252])
        field.append((r, c, ch))
        at(r, c)
        w("{}{}{}".format(fg(col), ch, RST))
    return field


def twinkle(field, rounds, delay):
    for _ in range(rounds):
        r, c, ch = random.choice(field)
        at(r, c)
        w("{}{}{}".format(fg(random.randint(233, 255)), ch, RST))
        time.sleep(delay)


# ----------------------------------------------------------------------- main

def main():
    size = shutil.get_terminal_size((80, 24))
    cols, rows = size.columns, size.lines

    hide_cursor()
    w("\033[2J")
    at(1, 1)

    field = starfield(cols, rows)
    twinkle(field, 12, 0.05)

    candle_left = max(1, (cols - 11) // 2 + 1)
    candle_top = 2

    draw_body(candle_top, candle_left)
    flicker(candle_top, candle_left, 14, 0.07)
    gutter(candle_top, candle_left)
    smoke(candle_top, candle_left)
    time.sleep(0.3)

    text_w = max(28, min(54, cols - 12))
    inner_w = text_w + 4
    total = inner_w + 2
    box_left = max(1, (cols - total) // 2 + 1)
    box_top = candle_top + 12

    lines = wrap(QUOTE, text_w)

    draw_box(box_top, box_left, inner_w, len(lines))
    time.sleep(0.12)
    type_lines(box_top, box_left, lines, 0.016)

    last_row = box_top + 2 + len(lines) - 1
    last_col = box_left + 3 + len(lines[-1])
    blink_cursor(last_row, last_col, 3, 0.13)

    at(box_top + len(lines) + 4, max(1, (cols - len(SIGNATURE)) // 2 + 1))
    for ch in SIGNATURE:
        w("{}{}".format(fg(245), ch))
        time.sleep(0.01)
    w(RST)

    twinkle(field, 8, 0.07)
    time.sleep(0.5)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
    finally:
        show_cursor()
        w("\n")