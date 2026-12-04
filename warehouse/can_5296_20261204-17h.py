"""
Campbell's Soup Can #5296
Produced: 2026-12-04 17:59:19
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
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
RESET = "\033[0m"

def clear_screen():
    """Clear the terminal screen."""
    print("\033[2J\033[H", end="")

def print_box(lines):
    """Print a simple box around given lines."""
    max_len = max(len(line) for line in lines)
    border = "+" + "-" * (max_len + 4) + "+"
    print(border)
    for line in lines:
        print("| " + line.ljust(max_len) + " |")
    print(border)

def type_quote(text, color=CYAN, delay=0.08):
    """Print text character by character with a delay."""
    for i, char in enumerate(text):
        # Change color each character for fun
        print(f"{color}{char}", end="", flush=True)
        time.sleep(delay)
    print()  # newline after typing

def main():
    clear_screen()
    
    # A Woody Allen style quote (original)
    quote = "Life is a comedy, but I'm the only one who didn't get the laugh track."
    
    # Header box
    header_lines = ["WOODY ALLEN'S PHILOSOPHY", "A very special delivery:"]
    print_box(header_lines)
    
    # Print the intro and then type the quote
    print("He said: ", end="", flush=True)
    # Use a different color for the intro
    print(YELLOW + '"', end="", flush=True)
    # Actually we'll type the quote directly, starting with the quote.
    # We'll print the quote without the quotes.
    # To make it visually interesting, we'll type the quote character by character,
    # each with a different color based on position.
    colors = [RED, GREEN, YELLOW, BLUE, MAGENTA, CYAN]  # cycle
    for i, ch in enumerate(quote):
        color = colors[i % len(colors)]
        print(f"{color}{ch}", end="", flush=True)
        time.sleep(0.08)
    print()  # newline after quote
    
    # A closing thought
    closing = "The end... or is it?"
    print(f"\nClosing: {MAGENTA}{closing}{RESET}")

if __name__ == "__main__":
    main()