"""
Campbell's Soup Can #5348
Produced: 2026-12-23 10:02:22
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

def typewriter(text, colors, delay=0.03):
    """Print text character by character, each with a cycling color."""
    for i, ch in enumerate(text):
        color = colors[i % len(colors)]
        sys.stdout.write(f"\033[{color}m{ch}\033[0m")
        sys.stdout.flush()
        time.sleep(delay)
    print()  # newline after the quote

def main():
    # ANSI color codes for a vibrant rainbow effect
    colors = ["\033[91m", "\033[92m", "\033[93m", "\033[94m", "\033[95m", "\033[96m"]
    reset = "\033[0m"
    
    # Woody Allen style quote (original)
    quote = "You know, I'm not afraid of the meaninglessness of existence; I'm afraid I'll have to sit through an eternity of bad stand-up comedy."
    
    # Decorative top line
    print("\033[1;34m" + "=" * 70)
    
    # Header with a box
    title = "WOODY ALLEN'S QUOTE"
    border = "\033[1;33m" + "+" + "-" * len(title) + "+"
    print(border)
    print(f"\033[1;33m| {title} |")
    print(border)
    
    # Print the quote with typewriter effect and rainbow colors
    typewriter(quote, colors)
    
    # Decorative bottom line
    print("\033[1;34m" + "=" * 70)

if __name__ == "__main__":
    main()