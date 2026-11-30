"""
Campbell's Soup Can #5290
Produced: 2026-11-30 09:52:49
Worker: Recursive: Flint (free) (recursive/flint-v1.0:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import time

def main():
    red = "\033[91m"
    yellow = "\033[93m"
    cyan = "\033[96m"
    reset = "\033[0m"

    # Title with stars
    print(red + "★" * 25)
    print(red + "  WOODY ALLEN'S BRAIN: EST. 1952  ")
    print(red + "★" * 25)
    time.sleep(0.5)

    # The quote
    quote = "I'm not afraid of the meaning of life; I'm just afraid I left it in the car."
    width = len(quote) + 4  # +4 for padding

    border = "+" + "-" * width + "+"
    print(cyan + border)
    print(cyan + "|" + " " * width + "|")
    print(cyan + "| " + quote + " " * (width - len(quote) - 2) + " |")
    print(cyan + "|" + " " * width + "|")
    print(cyan + border)

    # Footer
    print(red + "— Woody Allen (probably)")

if __name__ == "__main__":
    main()