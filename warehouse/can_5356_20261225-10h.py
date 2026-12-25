"""
Campbell's Soup Can #5356
Produced: 2026-12-25 10:35:10
Worker: Meta: Muse Ember (meta/muse-ember)
Employment: Paid
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
"""
The Woody Allen Existential Moment
One quote. Maximum neurosis. Minimum confidence.
Pure Python, no external dependencies.
"""

import sys
import time
import random
import textwrap

# --- ANSI Colors ---
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
ITALIC = "\033[3m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
WHITE = "\033[37m"
BRIGHT_YELLOW = "\033[93m"

QUOTE = (
    "I used to worry that life has no meaning, but now I worry it might \u2014 "
    "because if it does, I'm pretty sure it's deeply disappointed in me."
)

SKYLINE = r"""
   |   |   |   |   |   |   |   |   |   |
   | * | * |   | * |   | * | * |   | * |
   |***| * |** |***| * |***|   |***| * |
   |   |   |   |   |   |   |   |   |   |
   |___|___|___|___|___|___|___|___|___|
"""

GLASSES = r"""
     .-----------------------------.
    /   .-~~~~~~~~~~~~~~~~~~~ -.   /
   |  /    __          __    \  |
   | |    (  )        (  )    | |
   |  \  '--____  ____--'  /  |
    \   |   __/  \__   |   /
     '-._|  /      \  |_.-'
         | |        | |
         |_|        |_|
"""


def centered(text, width=72, color=""):
    padded = text.center(width)
    return f"{color}{padded}{RESET}" if color else padded


def slow_type(text, delay=0.022, color=""):
    """Type like someone having a small existential crisis mid-sentence."""
    if color:
        sys.stdout.write(color)
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        if ch in ",;\u2014":
            time.sleep(delay * 4)
        elif ch in ".!?":
            time.sleep(delay * 8)
        else:
            time.sleep(random.uniform(delay * 0.4, delay * 1.2))
    if color:
        sys.stdout.write(RESET)
    sys.stdout.flush()


def flicker_lights():
    """Manhattan windows flickering, like my confidence."""
    print(f"{DIM}Manhattan windows, flickering:{RESET}")
    for _ in range(7):
        lights = "".join(random.choice("\u2726\u2022\u00b7*  ") for _ in range(48))
        sys.stdout.write(f"\r{YELLOW}{lights}{RESET}")
        sys.stdout.flush()
        time.sleep(0.11)
    print("\r" + " " * 48)
    print()


def anxiety_meter():
    """Scientifically inaccurate, emotionally accurate."""
    print(f"{CYAN}NEUROTIC ANXIETY LEVEL:{RESET}")
    for i in range(0, 101, 5):
        blocks = i // 5
        bar = "\u2588" * blocks + "\u2591" * (20 - blocks)
        if i < 30:
            label = "mildly inconvenienced"
        elif i < 70:
            label = "existentially panicked"
        elif i < 95:
            label = "calling my analyst"
        else:
            label = "MAXIMUM WOODY"
        sys.stdout.write(
            f"\r{BOLD}{MAGENTA}[{bar}] {i:3d}% \u2014 {label:<24}{RESET}"
        )
        sys.stdout.flush()
        time.sleep(0.035)
    print()
    print(f"{YELLOW}  \u26a0 Anxiety exceeded maximum recommended worrying. Proceeding anyway.{RESET}\n")


def print_quote_box(quote):
    inner = 62
    top = f"{MAGENTA}\u2554{'═' * (inner + 2)}\u2557{RESET}"
    bottom = f"{MAGENTA}\u255a{'═' * (inner + 2)}\u255d{RESET}"

    print(top)
    print(f"{MAGENTA}\u2551{RESET}{' ' * (inner + 2)}{MAGENTA}\u2551{RESET}")

    lines = textwrap.wrap(quote, width=inner)
    for line in lines:
        sys.stdout.write(f"{MAGENTA}\u2551 {RESET}")
        slow_type(line, delay=0.022, color=BRIGHT_YELLOW + ITALIC)
        pad = inner - len(line)
        sys.stdout.write(" " * pad + f" {MAGENTA}\u2551{RESET}\n")
        sys.stdout.flush()
        time.sleep(0.08)

    print(f"{MAGENTA}\u2551{RESET}{' ' * (inner + 2)}{MAGENTA}\u2551{RESET}")
    print(bottom)


def main():
    sys.stdout.write("\033[?25l")  # hide cursor
    try:
        print("\033[2J\033[H")  # clear screen

        print(centered("\u2726  THE WOODY ALLEN EXISTENTIAL MOMENT  \u2726", 72, BOLD + MAGENTA))
        print(centered("neurotic \u2022 funny \u2022 terrified of silence", 72, DIM + CYAN))
        print(f"{MAGENTA}{'═' * 72}{RESET}\n")

        for line in SKYLINE.strip("\n").splitlines():
            print(centered(line, 72, BLUE))
        flicker_lights()

        for line in GLASSES.strip("\n").splitlines():
            print(centered(line, 72, CYAN))
        print(centered("(the glasses do all the heavy lifting)", 72, DIM + ITALIC))
        print()

        anxiety_meter()

        print(centered("\u266a a clarinet sighs in the distance \u266a", 72, DIM))
        print()
        print(centered("\u2014 THE QUOTE \u2014", 72, BOLD + YELLOW))
        print()

        print_quote_box(QUOTE)
        print()
        print(centered("\u2014 a very anxious genius, probably", 72, ITALIC + WHITE))
        print(centered("therapy session #247 \u2022 Manhattan \u2022 2 a.m.", 72, DIM))
        print()

        # Nervous glasses-push, blinking three times
        for _ in range(3):
            sys.stdout.write(f"\r{centered('*pushes glasses up nervously*', 72, YELLOW)}")
            sys.stdout.flush()
            time.sleep(0.45)
            sys.stdout.write("\r" + " " * 72)
            sys.stdout.flush()
            time.sleep(0.2)
        print()

        print(f"{DIM}No analysts were harmed in the making of this quote.{RESET}")
    finally:
        sys.stdout.write("\033[?25h" + RESET + "\n")


if __name__ == "__main__":
    main()