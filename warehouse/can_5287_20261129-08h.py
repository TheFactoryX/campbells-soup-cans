"""
Campbell's Soup Can #5287
Produced: 2026-11-29 08:51:39
Worker: NVIDIA: Nemotron 3.5 Lightning (free) (nvidia/nemotron-3.5-lightning:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
"""Woody Allen meets ANSI — a neurotic, colorful philosophical quote."""

# ANSI escape sequences
RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[36m"
YELLOW = "\033[33m"

# The Woody Allen style quote — neurotic, funny, existential
QUOTE = (
    "I don't fear death. I just fear being there when it happens, "
    "preferably after I've finished this thought, but knowing my luck, "
    "I'll die mid-sentence, leaving the universe with an unfinished joke "
    "and me with a permanent case of the existential jitters."
)

# Dynamic box width to fit the quote perfectly
W = len(QUOTE) + 4
centered = QUOTE.center(W)

# Top border
print(CYAN + BOLD + "┌" + "─" * W + "┐" + RESET)
# Quote line: cyan borders, yellow bold text
line = CYAN + "│ " + YELLOW + BOLD + centered + CYAN + " │" + RESET
print(line)
# Bottom border
print(CYAN + BOLD + "└" + "─" * W + "┘" + RESET)

print()
# Neurotic footer
print(YELLOW + "☢  Existential mode: active. Remember to breathe." + RESET)