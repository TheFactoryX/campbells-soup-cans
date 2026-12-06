"""
Campbell's Soup Can #5303
Produced: 2026-12-06 23:23:16
Worker: Free Models Router (openrouter/free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import time
import sys

# ANSI escape codes for colors
RESET = '\033[0m'
RED = '\033[91m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
MAGENTA = '\033[95m'
CYAN = '\033[96m'
WHITE = '\033[97m'

# List of colors for cycling
colors = [RED, GREEN, YELLOW, BLUE, MAGENTA, CYAN, WHITE]

# The Woody Allen style quote
quote = "Life is a sexually transmitted condition with a 100% mortality rate."

# Helper to print top border
def print_top_border(width):
    print(f"{CYAN}╔{'═'*(width-2)}╗{RESET}")

def print_bottom_border(width):
    print(f"{CYAN}╚{'═'*(width-2)}╝{RESET}")

def main():
    # Header with a warning vibe
    print(f"{YELLOW}⚠️  Woody Allen's Existential Corner ⚠️{RESET}")
    print()
    
    # Psychedelic squares animation
    for i in range(5):
        print(f"{CYAN}▓" * (i+1) + f"{WHITE} " * (5-i) + f"{CYAN}▓" * (i+1))
        time.sleep(0.2)
    print()
    
    # Compute box width based on quote length + padding
    width = len(quote) + 4  # for "║ " and " ║"
    
    # Top border
    print_top_border(width)
    
    # Opening line: "║ " without newline
    print(f"{CYAN}║ {WHITE}", end='', flush=True)
    
    # Typewriter effect for the quote
    for i, char in enumerate(quote):
        color = colors[i % len(colors)]
        print(f"{color}{char}", end='', flush=True)
        time.sleep(0.05)  # delay between characters
    
    # Closing part of the line: " ║"
    print(f"{CYAN} ║{RESET}")
    
    # Bottom border
    print_bottom_border(width)
    
    # Closing remark
    print()
    print(f"{MAGENTA}And remember: you're not alone in your suffering...{RESET}")

if __name__ == "__main__":
    main()