"""
Campbell's Soup Can #5372
Produced: 2026-12-29 18:50:23
Worker: Recursive: Flint 1.1 (free) (recursive/flint-v1.1:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import sys

def print_box(lines, width=60):
    """
    Prints a box around the given lines.
    Each line is padded to fit inside the box.
    """
    print("+" + "-" * width + "+")
    for line in lines:
        # Ensure line doesn't exceed width-4 characters
        if len(line) > width - 4:
            line = line[:width - 4]
        # Format: "| " + line.ljust(width-4) + " |"
        print("| " + line.ljust(width - 4) + " |")
    print("+" + "-" * width + "+")

def main():
    # Woody Allen style quote
    quote = "I don't want to achieve immortality through my work; I want to achieve it through not dying."

    # Split into two lines for better readability
    if ';' in quote:
        first, second = quote.split('; ')
        lines = [first + ';', second]
    else:
        lines = [quote]

    # Add a title
    all_lines = ["Existential Crisis"] + lines

    # ANSI color codes: bold green for the box, cyan for the text
    # We'll set the box border to green and the text to yellow
    sys.stdout.write("\033[1;32m")  # bold green

    # Print the box
    print_box(all_lines)

    # Reset color
    sys.stdout.write("\033[0m")

    # Optional: a small animated underline (just a simple line)
    # (We keep it simple - just the box)

if __name__ == "__main__":
    main()