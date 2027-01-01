"""
Campbell's Soup Can #5381
Produced: 2027-01-01 08:21:24
Worker: Particle AI: Particle-1 (free) (particle-ai/particle-1:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
"""
A very small, very neurotic program.
It prints exactly ONE philosophical quote in the style of Woody Allen,
surrounded by an unnecessary amount of existential drama.
"""

import os
import sys
import time
import textwrap

# ------------------------------------------------------------------ setup
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

if os.name == "nt":
    os.system("")  # turn on ANSI escapes in Windows terminals

R = "\033[0m"
B = "\033[1m"
D = "\033[2m"
I = "\033[3m"
CY = "\033[96m"
MG = "\033[95m"
YE = "\033[93m"
GR = "\033[92m"
RD = "\033[91m"
BL = "\033[94m"
GY = "\033[90m"
WH = "\033[97m"


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def type_out(text, delay=0.02, colour=WH, end="\n"):
    for ch in text:
        sys.stdout.write(colour + ch + R)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(end)
    sys.stdout.flush()


def progress(label, colour):
    """A completely gratuitous loading bar."""
    width = 32
    for i in range(width + 1):
        fill = "█" * i + "░" * (width - i)
        pct = i * 100 // width
        sys.stdout.write(f"\r  {GY}{label:<34}{R} {colour}{fill}{R} {pct:3d}%")
        sys.stdout.flush()
        time.sleep(0.018)
    print()


# ------------------------------------------------------------------ content
QUOTE = (
    "I don't believe in an afterlife, but I'm packing a change of underwear "
    "just in case eternity turns out to be a very long weekend."
)

FACE = r'''
      .-"""""""-.
    .'           '.
   /   .-.   .-.   \
  |   ( o ) ( o )   |
  |        ^        |
   \    \_____/    /
    '.           .'
      '-.......-'
'''


def boxed(lines, delay=0.024, colour=YE):
    """Type the quote out inside a rounded box, character by character."""
    width = max(len(line) for line in lines) + 4

    print(f"  {colour}{B}╭{'─' * width}╮{R}")

    for line in lines:
        sys.stdout.write(f"  {colour}│ {R}{colour}")
        for ch in line:
            sys.stdout.write(ch)
            sys.stdout.flush()
            time.sleep(delay)
        padding = (width - 2) - len(line)
        sys.stdout.write(" " * padding)
        sys.stdout.write(f" {colour}│{R}\n")
        sys.stdout.flush()

    print(f"  {colour}{B}╰{'─' * width}╯{R}")


def main():
    clear()

    type_out("  ✦  A  S M A L L  E X I S T E N T I A L  B R O A D C A S T  ✦",
             0.010, MG + B)
    print()

    progress("Warming up the void", CY)
    progress("Arguing with my own brain", MG)
    progress("Checking if anyone is up there", YE)
    progress("Rehearsing my own funeral", GR)
    print()

    for line in FACE.splitlines():
        print(f"  {CY}{line}{R}")
        time.sleep(0.05)

    print()
    type_out("  A brief philosophy, delivered by a nervous man:", 0.015, GY + I)
    print()

    wrapped = textwrap.wrap(QUOTE, width=52)
    boxed(wrapped)

    print()
    type_out("  — with apologies to Mr. Allen, and to eternity", 0.015, GY + I)
    print()
    time.sleep(0.4)
    type_out("  (and yes, the underwear is argyle)", 0.015, GY + D)
    print()


if __name__ == "__main__":
    main()