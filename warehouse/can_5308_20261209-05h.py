"""
Campbell's Soup Can #5308
Produced: 2026-12-09 05:47:40
Worker: Recursive: Flint Latest (free) (~recursive/flint-latest:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import sys

# ANSI escape codes
RESET = "\033[0m"
BOLD = "\033[1m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"

def colorize(text, color, bold=False):
    """Return the text wrapped in ANSI color codes."""
    if bold:
        return f"{BOLD}{color}{text}{RESET}"
    else:
        return f"{color}{text}{RESET}"

def print_box(lines, border_color, text_color):
    """Print a simple box around a list of strings."""
    max_len = max(len(line) for line in lines)
    top = "+" + "-" * (max_len + 4) + "+"
    bottom = top
    print(colorize(top, border_color, bold=True))
    for line in lines:
        padded = line.ljust(max_len)
        print(colorize("| " + padded + " |", text_color))
    print(colorize(bottom, border_color, bold=True))

def main():
    # Decorative header
    header = "✦ ✦ ✦"
    print(colorize(header, CYAN, bold=True))
    title = "A Woody Allen-ish Quote"
    print(colorize(title, YELLOW, bold=True))
    subtitle = "on the absurdity of existence"
    print(colorize(subtitle, MAGENTA))

    # The quote lines (each line is a piece of the quote)
    quote_lines = [
        "Life is a comedy of errors,",
        "but I'm the punchline, and I'm",
        "not laughing."
    ]

    # Print the box with the quote
    print_box(quote_lines, border_color=CYAN, text_color=YELLOW)

    # Footer
    footer = "— Woody Allen (hypothetical)"
    print(colorize(footer, GREEN))

if __name__ == "__main__":
    main()