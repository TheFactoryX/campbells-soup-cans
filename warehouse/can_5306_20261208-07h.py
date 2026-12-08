"""
Campbell's Soup Can #5306
Produced: 2026-12-08 07:43:28
Worker: Recursive: Flint 1.1 (free) (recursive/flint-v1.1:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import sys

# ANSI color codes
RESET = "\033[0m"
COLORS = {
    'red': "\033[31m",
    'green': "\033[32m",
    'yellow': "\033[33m",
    'blue': "\033[34m",
    'magenta': "\033[35m",
    'cyan': "\033[36m",
    'bold': "\033[1m",
}

def color(text, color_name):
    return f"{COLORS[color_name]}{text}{RESET}"

# Define the quote
quote = "I'm not afraid of the void; I just don't want to be alone in it."
words = quote.split()

# Choose a sequence of colors for the words
color_sequence = ['red', 'green', 'yellow', 'blue', 'magenta', 'cyan']

# Build the quote line with each word colored
def build_colored_line(words, color_sequence):
    line = " "
    for i, word in enumerate(words):
        c = color_sequence[i % len(color_sequence)]
        line += color(word, c) + " "
    return line.rstrip()

quote_line = build_colored_line(words, color_sequence)

# ASCII art to add some flavor (a tiny brain)
ascii_art = ["  ___  ", " /   \\ ", "| 0 0 |", " \\___/ "]

# Lines for the box
lines = [
    "✦ Woody Allen's Inner Monologue ✦",
    "Life's a mess, but at least I'm in it.",
]
# Add the ASCII art as separate lines
lines.extend(ascii_art)
lines.append(quote_line)
lines.append("—*—")

# Print the box
def print_box(lines, width=100):
    top = "╔" + "═" * (width-2) + "╗"
    print(color(top, 'cyan'))
    for line in lines:
        # Pad the line to width-4 (since we add "║ " and " ║")
        content = line.ljust(width-4)
        print(color("║ " + content + " ║", 'cyan'))
    bottom = "╚" + "═" * (width-2) + "╝"
    print(color(bottom, 'cyan'))

# Call the function
print_box(lines)