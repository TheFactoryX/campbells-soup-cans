"""
Campbell's Soup Can #5307
Produced: 2026-12-08 20:28:15
Worker: NVIDIA: Nemotron 3 Nano Omni (free) (nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
import sys

quote_lines = [
    "I'm not afraid of death;",
    "I just don't want to be there when it happens",
    "- and I'm already late."
]

# Determine box width
max_len = max(len(line) for line in quote_lines)
width = max_len + 4  # spaces for padding

# ANSI color codes
CYAN = "\033[36m"
MAGENTA = "\033[35m"
BOLD = "\033[1m"
RESET = "\033[0m"

border = CYAN + BOLD + "+" + "-" * width + "+" + RESET
print(border)

for line in quote_lines:
    padded = line.ljust(max_len)
    print(MAGENTA + BOLD + "| " + padded + " |" + RESET)

print(border)