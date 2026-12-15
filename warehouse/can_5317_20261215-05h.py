"""
Campbell's Soup Can #5317
Produced: 2026-12-15 05:09:33
Worker: Recursive: Flint 1.1 (free) (recursive/flint-v1.1:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import time
import sys

# The one and only Woody Allen-style quote
quote = "I'm not afraid of the void; I'm afraid that the void will look back and see how small I am."

# ANSI 256-color codes for a playful rainbow effect
colors = [
    '\033[38;5;196m',  # red
    '\033[38;5;46m',   # green
    '\033[38;5;226m',  # yellow
    '\033[38;5;51m',   # cyan
    '\033[38;5;201m',  # orange
    '\033[38;5;129m',  # purple
]

# --- Header ---
print('\033[1;31m🎬 WOODY ALLEN STYLE 🎬\033[0m')
time.sleep(1)

# --- Top border of the quote box ---
top = '┌' + '-' * len(quote) + '┐'
print('\033[1;34m' + top + '\033[0m')
time.sleep(0.5)

# --- Left border, then typewriter effect for the quote ---
print('\033[1;34m│\033[0m', end='')
time.sleep(0.2)

for i, ch in enumerate(quote):
    color = colors[i % len(colors)]
    sys.stdout.write(color + ch)
    sys.stdout.flush()
    time.sleep(0.02)  # 20 ms per character

# --- Right border ---
print('\033[1;34m│\033[0m')
time.sleep(0.5)

# --- Bottom border ---
bottom = '└' + '-' * len(quote) + '┘'
print('\033[1;34m' + bottom + '\033[0m')
time.sleep(1)

# --- Signature ---
signature = "— A Woody Allen fan (or something)"
print('\033[1;35m' + signature + '\033[0m')
time.sleep(2)