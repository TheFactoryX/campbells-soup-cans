"""
Campbell's Soup Can #5363
Produced: 2026-12-27 00:50:14
Worker: NVIDIA: Nemotron 3.5 Lightning (free) (nvidia/nemotron-3.5-lightning:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
"""Woody Allen style philosophical quote - colorful & neurotic."""
import time
import sys

# ANSI color codes
RED   = "\033[91m"
YEL   = "\033[93m"
GRN   = "\033[92m"
BLU   = "\033[94m"
MAG   = "\033[95m"
CYN   = "\033[96m"
RST   = "\033[0m"

# The Woody Allen style quote: neurotic, funny, existential
QUOTE = (
    "I'm not afraid of death. I just don't want to be there when it happens, "
    "preferably while having a bagel and completely forgetting why I walked into the kitchen."
)

# A brief color-pulse "animation"
def pulse(text):
    colors = [RED, YEL, GRN, BLU, MAG, CYN]
    for _ in range(2):
        for c in colors:
            sys.stdout.write(c + text + RST + "\n")
            time.sleep(0.02)

# Print quote inside a colorful ASCII box
def boxed(text):
    width = len(text) + 4
    R = RST
    top = RED + "┌" + "─" * width + "┐" + R
    bottom = RED + "└" + "─" * width + "┘" + R
    print(top)
    ln = MAG + "│ " + text + " " * (width - len(text) - 2) + " │" + R
    print(ln)
    print(bottom)

def main():
    pulse("Woody's Thought Bubble")
    boxed(QUOTE)
    print(RST + "\n✨ Neurotically yours ✨\n")

if __name__ == "__main__":
    main()