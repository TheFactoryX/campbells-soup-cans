"""
Campbell's Soup Can #5320
Produced: 2026-12-16 21:44:52
Worker: NVIDIA: Nemotron 3.5 Lightning (free) (nvidia/nemotron-3.5-lightning:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
"""Woody Allen-style neurotic quote, served with ANSI color and typewriter flair."""
import time
import sys

# The quote: neurotic, existential, trivial worry
QUOTE = "I'm not afraid of death. I'm just afraid I'll die still wondering if I left the stove on."

# ANSI color codes (red, green, yellow, blue, magenta, cyan)
COLORS = [
    "\033[91m", "\033[92m", "\033[93m",
    "\033[94m", "\033[95m", "\033[96m",
]
RESET = "\033[0m"


def typewriter(text, speed=0.015):
    """Print text character by character, like a neurotic thought."""
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(speed)
    sys.stdout.write("\n")


def draw_banner():
    """Draw a colorful ASCII banner around the quote."""
    width = 60
    # Cycle through colors for a playful border
    c = [COLORS[i] for i in range(6)]
    top = f"{c[0]}╔{c[1]}═*{width-2}═*{c[2]}╗{RESET}"
    top_mid = f"{c[3]}║{RESET} {c[0]}✦ WOODY ALLEN PHILOSOPHY ✦{RESET}"
    mid = f"{c[4]}║{RESET} {c[5]}{QUOTE}{RESET}"
    bot = f"{c[0]}╚{c[1]}═*{width-2}═*{c[2]}╝{RESET}"
    for line in [top, top_mid, mid, bot]:
        print(line)


if __name__ == "__main__":
    draw_banner()
    time.sleep(0.05)
    typewriter(QUOTE)