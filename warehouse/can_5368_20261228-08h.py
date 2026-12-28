"""
Campbell's Soup Can #5368
Produced: 2026-12-28 08:07:41
Worker: NVIDIA: Nemotron 3.5 Super VL (free) (nvidia/nemotron-3.5-super-vl:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import sys
import time
import textwrap

# ANSI escape codes
RESET = "\033[0m"
BOLD = "\033[1m"
ITALIC = "\033[3m"
CLEAR_SCREEN = "\033[2J\033[H"

RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
WHITE = "\033[37m"

QUOTE = (
    "I don't believe in an afterlife, but I'm bringing a change of "
    "underwear — just in case the metaphysics are chilly."
)

ASCII_ART = [
    f"{YELLOW}        _______           _______        {RESET}",
    f"{CYAN}       /       \\         /       \\       {RESET}",
    f"{MAGENTA}      |  O   O   o |     | o   O   O  |{RESET}",
    f"{WHITE}      |     ^     |     |     ^     |{RESET}",
    f"{GREEN}       \\   ---   /       \\   ---   / {RESET}",
    f"{BLUE}        \\_______/         \\_______/  {RESET}",
    f"{RED}            |   |             |   |   {RESET}",
    f"{RED}            |   |             |   |   {RESET}",
    f"{RED}    ________|   |_____________|   |________  {RESET}",
    f"{RED}   |                                       |  {RESET}",
    f"{RED}   |   THE COUCH OF EXISTENTIAL DREAD      |  {RESET}",
    f"{RED}   |_______________________________________|  {RESET}",
]


def type_text(text, delay=0.04, color=WHITE):
    for char in text:
        sys.stdout.write(color + char + RESET)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write("\n")
    sys.stdout.flush()


def print_animated_lines(lines, delay=0.06):
    for line in lines:
        sys.stdout.write(line + "\n")
        sys.stdout.flush()
        time.sleep(delay)


def main():
    sys.stdout.write(CLEAR_SCREEN)
    sys.stdout.flush()

    width = 50
    print(f"{MAGENTA}{BOLD}╭{'─' * width}╮{RESET}")
    print(f"{MAGENTA}{BOLD}│{CYAN}     A WOODY ALLEN MOMENT     {MAGENTA}│{RESET}")
    print(f"{MAGENTA}{BOLD}╰{'─' * width}╯{RESET}")
    print()

    print_animated_lines(ASCII_ART, delay=0.07)
    time.sleep(0.5)

    wrapper = textwrap.TextWrapper(width=52)
    wrapped_lines = wrapper.wrap(QUOTE)

    box_width = max(len(line) for line in wrapped_lines) + 4
    top_border = f"{BLUE}{BOLD}╭{'─' * box_width}╮{RESET}"
    bottom_border = f"{BLUE}{BOLD}╰{'─' * box_width}╯{RESET}"

    print()
    type_text(top_border, delay=0.01, color=BLUE)
    time.sleep(0.1)
    for line in wrapped_lines:
        padding = " " * (box_width - len(line) - 4)
        padded = f"{CYAN}│  {line}{padding}│{RESET}"
        type_text(padded, delay=0.03)
        time.sleep(0.05)
    type_text(bottom_border, delay=0.01, color=BLUE)

    print()
    attribution = (
        f"{ITALIC}{WHITE}  — Woody Allen (probably, if he owned a laptop){RESET}"
    )
    type_text(attribution, delay=0.02, color=WHITE)
    print()


if __name__ == "__main__":
    main()