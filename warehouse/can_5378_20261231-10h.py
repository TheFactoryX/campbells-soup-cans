"""
Campbell's Soup Can #5378
Produced: 2026-12-31 10:57:38
Worker: Recursive: Flint Latest (free) (~recursive/flint-latest:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import sys
import time

def print_quote():
    # ANSI color codes
    RED = "\033[91m"
    YELLOW = "\033[93m"
    CYAN = "\033[96m"
    BLUE = "\033[94m"
    RESET = "\033[0m"

    # Header with box
    print(RED + "╔══════════════════════════════════╗" + RESET)
    print(RED + "║  WOODY ALLEN STYLE QUOTE          ║" + RESET)
    print(RED + "╚══════════════════════════════════╝" + RESET)

    # "Thinking" animation with spinner
    print(YELLOW + "Thinking" + RESET, end="", flush=True)
    spinner = ["|", "/", "-", "\\"]
    for i in range(10):
        sys.stdout.write("\r" + spinner[i % 4])
        sys.stdout.flush()
        time.sleep(0.1)
    print()  # newline

    # Quote lines (one quote, broken for display)
    quote_lines = [
        "I'm not saying my life is a disaster,",
        "but if you looked at it from the outside,",
        "you'd say 'someone needs a hobby.'"
    ]

    # Determine max line length
    max_len = max(len(line) for line in quote_lines)
    # Line format: "| " + padded_to_max_len + " |"
    # Total characters = 2 + max_len + 2 = max_len + 4
    # Border: "+" + "-"*(max_len+2) + "+"  (total max_len+4)
    border = "+" + "-" * (max_len + 2) + "+"

    print(CYAN + border, RESET)
    for line in quote_lines:
        padded = line.ljust(max_len)
        print(CYAN + "| " + padded + " |" + RESET)
    print(CYAN + border, RESET)

    # Footer decoration
    print(BLUE + "  " + "=" * 40 + RESET)

if __name__ == "__main__":
    print_quote()