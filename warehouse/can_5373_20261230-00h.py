"""
Campbell's Soup Can #5373
Produced: 2026-12-30 00:38:43
Worker: Recursive: Flint 1.1 (free) (recursive/flint-v1.1:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ❌ (broken)

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import sys
import time

# ANSI color codes
RESET = '\033[0m'
YELLOW = '\033[93m'
CYAN = '\033[96m'
GREEN = '\033[92m'
MAGENTA = '\033[95m'
RED = '\033[91m'

def print_quote_animation(quote, author):
    """Print a Woody Allen style quote with a typewriter effect inside a box."""
    # Compute box dimensions
    inner_width = len(quote) + 2  # for the two double quotes
    box_width = inner_width + 4

    # Print top border
    print(f'{YELLOW}+{"-" * box_width}+{RESET}')

    # Print label line
    label = "The quote:"
    label_content = label.ljust(inner_width)
    label_line = f'| {label_content} |'
    print(f'{CYAN}{label_line}{RESET}')

    # Function to output a line with the current quote content
    def output_line(current):
        current = current.ljust(inner_width)
        line = f'| {current} |'
        sys.stdout.write(f'{GREEN}{line}{RESET}')
        sys.stdout.flush()

    # Initial state: only the opening double quote
    current = '"'
    output_line(current)

    # Animate each character of the quote
    for ch in quote:
        current += ch
        # Move cursor to the beginning of the line and reprint
        sys.stdout.write('\r')
        output_line(current)
        time.sleep(0.03)  # typewriter speed

    # Add the closing double quote
    current += '"'
    sys.stdout.write('\r')
    output_line(current)

    # Newline after the quote line
    print()

    # Print bottom border
    print(f'{YELLOW}+{"-" * box_width}+{RESET}')

def main():
    # A Woody Allen–style quote (self-deprecating, existential, funny)
    quote = "I'm not afraid of oblivion; I just don't want to be aware when it happens."
    author = "— Woody Allen (sort of)"

    # Fancy intro
    print(f'{MAGENTA}✨{'*5}{RESET}')
    print(f'{YELLOW}Woody Allen\'s Existential Comedy{RESET}')
    print(f'{CYAN}— A philosophical quote for the terminally anxious{RESET}')
    print()

    # Print the animated quote in a box
    print_quote_animation(quote, author)

    # Final existential sigh
    print(f'{RED}And remember: life is suffering, but at least you're suffering with style.{RESET}')

if __name__ == "__main__":
    main()