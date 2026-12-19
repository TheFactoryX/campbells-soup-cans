"""
Campbell's Soup Can #5332
Produced: 2026-12-19 14:11:44
Worker: Prime Intellect: INTELLECT-4 (free) (prime-intellect/intellect-4:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ❌ (broken)

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WOODY'S EXISTENTIAL CORNER
--------------------------
One philosophical quote, Woody Allen style.
Delivered theatrically, in color, with anxiety.
Pure Python. No dependencies. Just neurosis.
"""

import os
import random
import sys
import time

# ================= ANSI LIFE SUPPORT =================
R = "\033[0m"        # reset
BOLD = "\033[1m"
DIM = "\033[2m"
BLINK = "\033[5m"
CLEAR = "\033[2J\033[H"
HIDE = "\033[?25l"
SHOW = "\033[?25h"

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"

# Windows: beg the terminal for colors
try:
    if os.name == "nt":
        import ctypes
        _h = ctypes.windll.kernel32.GetStdHandle(-11)
        _m = ctypes.c_uint32()
        ctypes.windll.kernel32.GetConsoleMode(_h, ctypes.byref(_m))
        ctypes.windll.kernel32.SetConsoleMode(_h, _m.value | 4)
except Exception:
    pass

# ================= THE QUOTE (one. singular. trembling.) =================
QUOTE = [
    "I believe the universe is meaningless,",
    "cold, and utterly indifferent — which",
    "explains why my therapist bills by the",
    "hour just to agree with me.",
]
ATTRIBUTION = "-- overheard in therapy, fourth Tuesday of forever"

GLASSES = [
    r"          .-------.",
    r"         /  o   o  \",
    r"        |    ___    |",
    r"         \  \___/  /",
    r"          '-------'",
]


def pause(t):
    time.sleep(max(t, 0))


def typewrite(text, color=WHITE, delay=0.02, hesitate=True):
    """Typewriter effect, Woody Allen style: neurotically hesitant."""
    for ch in text:
        sys.stdout.write(color + ch + R)
        sys.stdout.flush()
        d = delay + random.uniform(-0.006, 0.01)
        if hesitate and ch in ".,!?;:—":
            d += random.uniform(0.08, 0.18)
        pause(d)
    sys.stdout.write("\n")
    sys.stdout.flush()


def spinner(label, steps=12, delay=0.08):
    frames = "|/-\\"
    for i in range(steps):
        f = frames[i % 4]
        sys.stdout.write("\r" + CYAN + BOLD + label + "  " + f + R)
        sys.stdout.flush()
        pause(delay)
    sys.stdout.write("\r" + " " * (len(label) + 4) + "\r")
    sys.stdout.flush()


def load_bar(label, steps=20, delay=0.04):
    sys.stdout.write(YELLOW + BOLD + label + "\n" + R)
    for i in range(steps + 1):
        filled = "\u2588" * i
        empty = "\u2591" * (steps - i)
        sys.stdout.write("\r" + CYAN + "  [" + filled + empty + "] " +
                         str(i * 5).rjust(3) + "%" + R)
        sys.stdout.flush()
        pause(delay)
    sys.stdout.write("\n\n")


def quote_box(lines, delay=0.02):
    inner = max(len(l) for l in lines)
    border = "=" * (inner + 2)
    colors = [RED, YELLOW, GREEN, CYAN, BLUE, MAGENTA]

    sys.stdout.write(MAGENTA + "\u2554" + border + "\u2557" + R + "\n")
    sys.stdout.flush()
    pause(0.3)

    for idx, line in enumerate(lines):
        c = colors[idx % len(colors)]
        sys.stdout.write(MAGENTA + "\u2551 " + R)
        for ch in line:
            sys.stdout.write(c + ch + R)
            sys.stdout.flush()
            d = delay + random.uniform(-0.005, 0.01)
            if ch in ".,!?;:—":
                d += 0.12
            pause(max(d, 0.008))
        pad = inner - len(line)
        sys.stdout.write(" " * pad + MAGENTA + " \u2551" + R + "\n")
        sys.stdout.flush()
        pause(0.25)

    sys.stdout.write(MAGENTA + "\u255a" + border + "\u255d" + R + "\n")
    sys.stdout.flush()


def blink_phrase(text, color, times=6):
    for i in range(times):
        if i % 2 == 0:
            sys.stdout.write("\r" + color + BLINK + text + R)
        else:
            sys.stdout.write("\r" + " " * len(text))
        sys.stdout.flush()
        pause(0.25)
    sys.stdout.write("\n")


def main():
    try:
        sys.stdout.write(CLEAR)
        sys.stdout.write(HIDE)

        # ---------- title ----------
        title = "WOODY ALLEN'S EXISTENTIAL CORNER"
        for ch in title:
            sys.stdout.write(random.choice([RED, YELLOW, GREEN, CYAN, BLUE, MAGENTA]) + BOLD + ch + R)
            sys.stdout.flush()
            pause(0.01)
        sys.stdout.write("\n\n")
        sys.stdout.flush()
        pause(0.3)

        for line in GLASSES:
            print(BLINK + YELLOW + line + R)
            pause(0.05)
        print()
        pause(0.4)

        # ---------- loading ----------
        load_bar("SUMMONING THE QUOTE FROM THE VOID")
        spinner("consulting the abyss")
        pause(0.2)

        typewrite("Tonight's philosophical offering:", CYAN + BOLD, delay=0.03)
        pause(0.3)

        # ---------- the box of dread ----------
        quote_box(QUOTE)
        pause(0.4)

        # ---------- attribution ----------
        sys.stdout.write(" " * 6)
        typewrite(ATTRIBUTION, DIM + WHITE, delay=0.015, hesitate=False)

        # ---------- existential postscript ----------
        pause(0.5)
        blink_phrase("... or is it? ... it is. it always is.", RED + BOLD)

        # ---------- curtain ----------
        stars = "  ".join(random.choice(["\u2726", "\u2727", "*"]) for _ in range(18))
        print(BLUE + BLINK + stars + R)
        print(YELLOW + BOLD + "\nTHE END (probably)" + R)
        print(GREEN + "no refunds on existence" + R)
        pause(1.0)

    except KeyboardInterrupt:
        print("\n" + RED + "Even the void hung up on me." + R)
    finally:
        sys.stdout.write(SHOW)
        sys.stdout.write(R)


if __name__ == "__main__":
    main()