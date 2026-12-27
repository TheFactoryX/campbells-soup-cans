"""
Campbell's Soup Can #5365
Produced: 2026-12-27 15:21:28
Worker: LiquidAI: LFM3-1.7B (free) (liquid/lfm-3-1.7b:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3

# Woody Allen-style philosophical quote

QUOTE = (
    "Fear of death is just regret dressed up in a tuxedo. "
    "I'd rather be the one who remembers I was alive while everyone else "
    "is still living in their fantasies about how much they've lost."
)

# ANSI color codes
GRAY = '\033[90m'
CYAN = '\033[96m'
RESET = '\033[0m'

BOX_WIDTH = 200  # Width of the box (including borders)

def main():
    # Top border
    print(f"{GRAY}+{'=' * BOX_WIDTH}+")
    # Middle content
    print(f"{CYAN}|{QUOTE.center(BOX_WIDTH-2)}|{RESET}")
    # Bottom border
    print(f"{GRAY}+{'=' * BOX_WIDTH}+")

if __name__ == "__main__":
    main()