"""
Campbell's Soup Can #5315
Produced: 2026-12-13 17:45:17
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
GREEN = '\033[92m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
MAGENTA = '\033[95m'
CYAN = '\033[96m'
RESET = '\033[0m'

def spinner(seconds=1):
    """Display a simple spinner for a given duration."""
    chars = ['|', '/', '-', '\\']
    end = time.time() + seconds
    i = 0
    while time.time() < end:
        sys.stdout.write('\rLoading existential crisis... ' + chars[i % len(chars)])
        sys.stdout.flush()
        i += 1
        time.sleep(0.1)
    print()  # newline after spinner

def print_box_with_text(text, text_color):
    """Print a box around the given text, with the text in a specified color."""
    len_t = len(text)
    border = '+' + '-' * (len_t + 4) + '+'
    print(border)
    # Line: "| " + text + " |"
    line = '| ' + text + ' |'
    # Insert ANSI color for the text only
    colored = f'{text_color}{text}{RESET}'
    print('| ' + colored + ' |')
    print(border)

def main():
    # Header
    print(f'{RED}✦ WOODY ALLEN STYLE QUOTE ✦{RESET}')
    print(f'{BLUE}Here is my life, condensed into one sentence:{RESET}')
    print('-' * 50)

    # ASCII art (simple brain)
    ascii_art = """
    ____
   /    \\
  |  o  |
   \\____/
    |||
    |||
"""
    print(f'{MAGENTA}{ascii_art}{RESET}')

    # Spinner
    spinner(1.2)

    # The quote
    quote = "I'm not a pessimist; I'm an optimist with a headache."

    # Print the quote in a box, with the quote in yellow
    print_box_with_text(quote, YELLOW)

    # Add a signature
    print(f'{CYAN}- O. N. E -{RESET}')

if __name__ == "__main__":
    main()