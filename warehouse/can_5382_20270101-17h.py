"""
Campbell's Soup Can #5382
Produced: 2027-01-01 17:26:10
Worker: NVIDIA: Nemotron 3.5 Super VL (free) (nvidia/nemotron-3.5-super-vl:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
import sys
import time
import os

# Enable ANSI escape sequences on Windows
if os.name == "nt":
    os.system("")

RESET   = "\033[0m"
BOLD    = "\033[1m"
DIM     = "\033[2m"
ITALIC  = "\033[3m"
RED     = "\033[91m"
GREEN   = "\033[92m"
YELLOW  = "\033[93m"
BLUE    = "\033[94m"
MAGENTA = "\033[95m"
CYAN    = "\033[96m"
WHITE   = "\033[97m"

COLORS = [RED, GREEN, YELLOW, BLUE, MAGENTA, CYAN]


def clear():
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()


def typewrite_inline(text, delay=0.04, color=WHITE):
    """Print text character by character without a trailing newline."""
    for ch in text:
        sys.stdout.write(color + ch + RESET)
        sys.stdout.flush()
        time.sleep(delay)


def main():
    clear()
    WIDTH = 54

    # Neurotic loading sequence
    sys.stdout.write(MAGENTA + BOLD + "Loading neurosis")
    sys.stdout.flush()
    for _ in range(4):
        time.sleep(0.35)
        sys.stdout.write(".")
        sys.stdout.flush()
    print(RESET)
    time.sleep(0.2)

    # ASCII neurotic face (Woody Allen energy)
    face = [
        "      .-'''-.",
        "     /       \\",
        "    |  O   O  |",
        "    |    ^    |",
        "     \\  ---  /",
        "      '-----'",
    ]
    for line in face:
        print(CYAN + line + RESET)
        time.sleep(0.04)

    print()
    typewrite_inline("A WOODY ALLEN MEDITATION", delay=0.03, color=MAGENTA + BOLD)
    print()
    time.sleep(0.3)

    quote_lines = [
        "I don't want to achieve immortality through my",
        "work. I want to achieve it through not dying.",
        "Preferably while reclining on a therapist's",
        "couch. Is that covered by insurance?",
    ]

    sig = "— Woody Allen (probably, between sessions)"

    # Draw the box with a typewriter effect inside
    sys.stdout.write(CYAN + "+" + "-" * WIDTH + "+" + RESET)
    print()

    for line in quote_lines:
        sys.stdout.write(CYAN + "|" + RESET + " ")
        typewrite_inline(line, delay=0.05, color=YELLOW)
        spaces = WIDTH - 1 - len(line)
        sys.stdout.write(" " * spaces)
        sys.stdout.write(CYAN + "|" + RESET)
        print()
        time.sleep(0.15)

    # Empty spacer line inside the box
    sys.stdout.write(CYAN + "|" + RESET + " " * WIDTH + CYAN + "|" + RESET)
    print()

    # Signature line
    sys.stdout.write(CYAN + "|" + RESET + " ")
    typewrite_inline(sig, delay=0.03, color=MAGENTA + ITALIC)
    spaces = WIDTH - 1 - len(sig)
    sys.stdout.write(" " * spaces)
    sys.stdout.write(CYAN + "|" + RESET)
    print()

    sys.stdout.write(CYAN + "+" + "-" * WIDTH + "+" + RESET)
    print()

    print()
    typewrite_inline("Existential dread successfully loaded.", delay=0.03, color=DIM + WHITE)
    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(RESET + "\nInterrupted. Good choice.")