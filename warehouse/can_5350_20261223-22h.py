"""
Campbell's Soup Can #5350
Produced: 2026-12-23 22:57:29
Worker: NVIDIA: Nemotron 3.5 Lightning (free) (nvidia/nemotron-3.5-lightning:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
"""A neurotic, colorful Woody Allen‑style philosophical quote in pure Python."""
import time
import sys

# The quote, split into four lines for visual impact
QUOTE_LINES = [
    "I don't want to achieve immortality through my work.",
    "I just want to live long enough to finish this thought,",
    "forget why I walked into this room, and die wondering,",
    "if the universe has a return policy."
]

# ANSI bright color palette + reset
COLORS = [
    "\033[91m",  # bright red
    "\033[93m",  # bright yellow
    "\033[92m",  # bright green
    "\033[94m",  # bright blue
    "\033[95m",  # magenta
    "\033[96m",  # cyan
]
RESET = "\033[0m"

# Box dimensions: width accommodates the longest line plus borders
MAX_LEN = max(len(line) for line in QUOTE_LINES)
WIDTH = MAX_LEN + 4   # "┃ " (2) + " ┃" (2)


def main():
    # Top border in cyan
    print("\033[96m" + "┏" + "━" * (WIDTH - 2) + "┓" + RESET)

    # Each quote line in its own rotating color, inside the box
    for i, line in enumerate(QUOTE_LINES):
        color = COLORS[i % len(COLORS)]
        # Pad line to MAX_LEN, wrap with color‑styled borders
        padded = color + "┃ " + line.ljust(MAX_LEN) + " ┃" + RESET
        print(padded)

    # Bottom border in cyan
    print("\033[96m" + "┗" + "━" * (WIDTH - 2) + "┛" + RESET)

    # Footer in warm yellow
    print(RESET + "\033[93m" + " (Deep down, we're all just hoping the afterlife has Wi‑Fi.)" + RESET)


if __name__ == "__main__":
    main()