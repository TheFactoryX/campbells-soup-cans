"""
Campbell's Soup Can #5322
Produced: 2026-12-17 09:52:13
Worker: Recursive: Flint 1.1 (free) (recursive/flint-v1.1:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import time

# ANSI escape codes for coloring
RESET = "\033[0m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
BOLD = "\033[1m"
UNDERLINE = "\033[4m"
REVERSE = "\033[7m"

def print_colored(text, color):
    """Print text with the given ANSI color."""
    print(f"{color}{text}{RESET}")

def main():
    # The Woody Allen style quote (original)
    quote = "I'm not afraid of the future; I just don't want to be alive when it arrives."

    # Header with stars
    print_colored("✦ Woody Allen's Philosophy ✦", YELLOW)
    print()

    # Build a box with dynamic width
    min_width = 30
    width = max(len(quote), min_width) + 4  # +4 for "| " and " |"
    top = "+" + "-" * width + "+"
    bottom = "+" + "-" * width + "+"

    # Center the quote inside the box
    inner_width = width - 4  # space for "| " and " |"
    left_pad = (inner_width - len(quote)) // 2
    right_pad = inner_width - len(quote) - left_pad
    centered_quote = " " * left_pad + quote + " " * right_pad
    line = "| " + centered_quote + " |"

    # Print the box
    print_colored(top, RED)
    # Print the line with reverse video (inverted colors)
    print("\033[7m" + line + RESET)
    print_colored(bottom, RED)
    print()

    # A witty follow-up
    print_colored("— That's my existential crisis for today. —", MAGENTA)

if __name__ == "__main__":
    main()