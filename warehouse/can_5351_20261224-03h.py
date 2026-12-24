"""
Campbell's Soup Can #5351
Produced: 2026-12-24 03:16:22
Worker: Recursive: Flint Latest (free) (~recursive/flint-latest:free)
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
    """Wrap text with ANSI color code."""
    return f"\033[{code}m{text}\033[0m"

def main():
    # Banner
    print(color("✨ Woody Allen's Existential Playground ✨", "35"))
    print()

    # Spinning asterisk animation (just for fun)
    for _ in range(5):
        print(color("*", "31"), end="", flush=True)
        time.sleep(0.1)
    print()

    # A decorative box
    print(color("+----------------------------+", "32"))
    print(color("|                            |", "32"))
    print(color("|   A Woody Allen style truth  |", "32"))
    print(color("|                            |", "32"))
    print(color("+----------------------------+", "32"))
    print()

    # The quote we want to display
    quote = "I'm not afraid of death; I just don't want to be there when it happens."

    # Set yellow background for the quote line
    sys.stdout.write("\033[43m")

    # Typewriter effect: reveal the quote character by character
    for i in range(len(quote) + 1):
        sys.stdout.write("\r" + quote[:i])
        sys.stdout.flush()
        time.sleep(0.05)

    # Reset background
    sys.stdout.write("\033[0m")
    print()

    # Punchline
    print(color("...and that's the existential crisis for today.", "34"))

if __name__ == "__main__":
    main()