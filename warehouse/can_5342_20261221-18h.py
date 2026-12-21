"""
Campbell's Soup Can #5342
Produced: 2026-12-21 18:58:25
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

# ANSI color codes
RED = '\033[91m'
BLUE = '\033[94m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
MAGENTA = '\033[95m'
CYAN = '\033[96m'
RESET = '\033[0m'

# The quote (Woody Allen style)
quote = "I'm not sure if I'm procrastinating or just having an existential crisis."

# Box dimensions
total_width = len(quote) + 2  # account for the two '|' characters

# Decorative header
print("\n" + "=" * 60)
print(" " * 5 + "✦ Woody Allen's Existential Crisis ✦" + " " * 5)
print("=" * 60)

# Pause for dramatic effect
time.sleep(1)

# Print top border of the box
top = "+" + "-" * total_width + "+"
print(top)

# Start the box line: open pipe
sys.stdout.write("|")

# Animate the quote character by character
for i, ch in enumerate(quote):
    # Alternate colors for a fun effect
    if i % 2 == 0:
        color = RED
    else:
        color = BLUE
    sys.stdout.write(f"{color}{ch}{RESET}")
    time.sleep(0.02)  # typing speed

# Close the box line: two spaces and closing pipe
sys.stdout.write("  |")
sys.stdout.write("\n")

# Print bottom border
print(top)

# Closing message
print("\n" + "=" * 60)
print(" " * 10 + "Maybe it's not procrastination..." + " " * 10)
print("=" * 60)