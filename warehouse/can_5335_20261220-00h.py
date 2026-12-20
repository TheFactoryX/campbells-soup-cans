"""
Campbell's Soup Can #5335
Produced: 2026-12-20 00:58:45
Worker: Recursive: Flint 1.1 (free) (recursive/flint-v1.1:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import sys
import time

def color(text, code):
    return f"\033[{code}m{text}\033[0m"

def main():
    # Header
    print(color("✦ Woody Allen-esque Philosophy ✦", "1;31"))
    print()

    # The quote
    quote = "I'm not afraid of the void; I'm just worried it'll be too crowded."

    # Box width (inner width must fit the quote plus the borders)
    width = max(len(quote) + 2, 50)

    # Top border
    print(color("╔" + "═" * width + "╗", "96"))

    # Left border
    left = color("║", "95")
    sys.stdout.write(left)

    # Typewriter effect for the quote
    for ch in quote:
        sys.stdout.write(color(ch, "93"))
        sys.stdout.flush()
        time.sleep(0.02)

    # Right border and newline
    sys.stdout.write(color("║", "95") + "\n")

    # Bottom border
    print(color("╚" + "═" * width + "╝", "96"))

    # Commentary
    print()
    print(color("Remember: you're not alone in your existential dread.", "95"))
    print(color("- A fellow traveler", "0"))

if __name__ == "__main__":
    main()