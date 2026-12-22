"""
Campbell's Soup Can #5343
Produced: 2026-12-22 01:27:00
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

def print_colored(text, color, bold=False):
    """Print text with ANSI color, optionally bold."""
    if bold:
        sys.stdout.write(f"\033[1;{color}m{text}\033[0m")
    else:
        sys.stdout.write(f"\033[{color}m{text}\033[0m")

def typewriter(text, color, delay=0.05):
    """Type out text character by character."""
    for char in text:
        sys.stdout.write(f"\033[{color}m{char}\033[0m")
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write("\n")

def main():
    # Clear screen
    sys.stdout.write("\033[2J\033[H")

    # Animated title
    title = "WOODY ALLEN'S PHILOSOPHY"
    for i in range(len(title)):
        print_colored(title[:i+1], 31, bold=True)
        sys.stdout.flush()
        time.sleep(0.1)
    print()

    # Subtitle animation
    subtitle = "A Study in Neuroticism"
    for i in range(len(subtitle)):
        print_colored(subtitle[:i+1], 34)
        sys.stdout.flush()
        time.sleep(0.05)
    print()

    # Processing message with animated dots
    sys.stdout.write("Processing existential query... ")
    for _ in range(3):
        sys.stdout.write(".")
        sys.stdout.flush()
        time.sleep(0.3)
    print("done!")

    # Box top
    box_top = "╔" + "═"*60 + "╗"
    print(box_top)

    # The quote
    quote = "The good news is that I'm not afraid of dying. The bad news is that I'm afraid of living."

    # Print box left side and start typing words
    print("║ ", end="", flush=True)
    # Type each word (including trailing spaces)
    for word in quote.split():
        sys.stdout.write(f"\033[35m{word}\033[0m ")
        sys.stdout.flush()
        time.sleep(0.3)
    print("║")

    # Box bottom
    box_bottom = "╚" + "═"*60 + "╝"
    print(box_bottom)

    # Conclusion with flashing color
    conclusion = "And that's the existential crisis for today."
    for ch in conclusion:
        print_colored(ch, 33, bold=True)
        sys.stdout.flush()
        time.sleep(0.02)
    print()

if __name__ == "__main__":
    main()