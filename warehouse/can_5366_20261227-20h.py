"""
Campbell's Soup Can #5366
Produced: 2026-12-27 20:40:10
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
import random

# The Woody Allen style quote
quote = "I'm not sure if I'm the problem or just the punchline to a joke I didn't write."

# ANSI color codes for random coloring
def random_color():
    return random.randint(31, 37)  # 31-37 are foreground colors

def print_colored_char(ch):
    color = random_color()
    sys.stdout.write(f"\033[{color}m{ch}\033[0m")
    sys.stdout.flush()

# --- Fancy header ---
print("\n" + "═" * 60)
print("   ✨  A Woody Allen-ian Observation  ✨   ")
print("═" * 60)

# --- Frame setup ---
frame_width = len(quote) + 10  # extra space for padding
top = "+" + "-" * frame_width + "+"
print(top)

# We'll print the middle line as "| " + (inside) + " |"
# inside_width is frame_width - 2 (since "| " is 2, " |" is 2, total extra 4)
inside_width = frame_width - 2

# Print the left part "| "
sys.stdout.write("| ")
sys.stdout.flush()

# Print the opening " " (since we already have "| " and then inside starts)
# Actually we want inside to start after "| ". So we print "| " and then we'll print the quote chars.
# After the quote, we need to print spaces to fill inside_width, then " |"

# We'll compute how many spaces to print after the quote
num_quote = len(quote)
spaces_after = inside_width - num_quote

# --- Animate the quote character by character ---
for i, ch in enumerate(quote):
    # Print the character with a random color
    print_colored_char(ch)
    # Add a small delay for effect
    time.sleep(0.03)
    # Print a space after each char? No, we'll just continue; the next char will be printed directly.
    # But to make it look like typing, we can add a pause.
    if i < len(quote) - 1:
        time.sleep(0.02)

# After the quote, print the remaining spaces to fill the inside width
for _ in range(spaces_after):
    sys.stdout.write(" ")
    sys.stdout.flush()
    time.sleep(0.01)

# Print the closing " |"
sys.stdout.write(" |")
sys.stdout.flush()
print()  # newline

# Print the bottom border
bottom = "+" + "-" * frame_width + "+"
print(bottom)
print("═" * 60)