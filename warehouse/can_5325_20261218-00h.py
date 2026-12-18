"""
Campbell's Soup Can #5325
Produced: 2026-12-18 00:43:07
Worker: LiquidAI: LFM3-1.7B (free) (liquid/lfm-3-1.7b:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3

# ANSI color codes
RED = '\033[91m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
MAGENTA = '\033[95m'
RESET = '\033[0m'

# Woody Allen style philosophical quote (single line)
QUOTE = (
    "I'm not afraid of death; I just don't want to be there when it happens. "
    "Honestly, I'd rather spend another day watching my own mistakes unfold "
    "than face an abrupt ending."
)

def make_box(text):
    """Create a simple ASCII box around the given text."""
    width = len(text)
    top = '+' + '-' * (width + 2) + '+'
    middle = '| ' + text + ' |'
    bottom = top
    return f"{top}\n{middle}\n{bottom}"

def main():
    # Header
    print(MAGENTA + '=' * 40 + RESET)
    print(YELLOW + "🖤 Woody Allen – A Philosophical Quip 🖤" + RESET)
    print()
    
    # Draw the box
    box = make_box(QUOTE)
    for line in box.splitlines():
        print(YELLOW + line + RESET)
    
    # Footer
    print(GREEN + "— End of thought —" + RESET)

if __name__ == "__main__":
    main()