"""
Campbell's Soup Can #5319
Produced: 2026-12-16 12:27:11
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

# ANSI escape codes
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
BOLD = "\033[1m"
RESET = "\033[0m"

# The ONE quote
QUOTE = (
    "I'm not afraid of death. I just don't want to be there when it happens, "
    "especially if I'm mid-sentence, mid-snack, or mid-existential-crisis. "
    "The universe is infinite, indifferent, and probably doesn't accept my insurance."
)

WIDTH = 70


def slow_type(text, delay=0.02, color=RESET):
    for char in text:
        sys.stdout.write(color + char + RESET)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def neurotic_loading():
    frames = ["🌀", "😰", "🧠", "😬"]
    end = time.time() + 1.2
    i = 0
    while time.time() < end:
        sys.stdout.write(
            "\r" + YELLOW + BOLD + frames[i % 4] + RESET +
            " having a small crisis about eternity... " + frames[i % 4] + RESET
        )
        sys.stdout.flush()
        time.sleep(0.12)
        i += 1
    print("\n")


def main():
    # Clear screen
    print("\033[2J\033[H", end="")

    neurotic_loading()

    # Top border
    print(CYAN + BOLD + "╔" + "═" * (WIDTH - 2) + "╗" + RESET)

    # Title line
    title = " A NEUROTIC PHILOSOPHY BREAK "
    inner = WIDTH - 2
    pad_left = (inner - len(title)) // 2
    pad_right = inner - len(title) - pad_left
    print(
        CYAN + BOLD + "║" + RESET +
        " " * pad_left + MAGENTA + BOLD + title + RESET +
        " " * pad_right + CYAN + BOLD + "║" + RESET
    )

    print(CYAN + BOLD + "╠" + "═" * (WIDTH - 2) + "╣" + RESET)

    # Wrap quote manually to fit box
    words = QUOTE.split()
    lines = []
    current = ""
    max_len = WIDTH - 6  # account for borders and padding

    for w in words:
        trial = (current + " " + w).strip()
        if len(trial) <= max_len:
            current = trial
        else:
            lines.append(current)
            current = w
    if current:
        lines.append(current)

    # Type out each line inside the box
    for line in lines:
        sys.stdout.write(CYAN + BOLD + "║" + RESET + "   ")
        sys.stdout.flush()
        slow_type(YELLOW + line.ljust(max_len) + RESET, delay=0.025)
        sys.stdout.write(CYAN + BOLD + "   ║" + RESET + "\n")
        time.sleep(0.15)

    print(CYAN + BOLD + "╠" + "═" * (WIDTH - 2) + "╣" + RESET)

    # Signature
    sig = "- Probably Woody Allen, or his anxious cousin"
    pad_left = (inner - len(sig)) // 2
    pad_right = inner - len(sig) - pad_left
    print(
        CYAN + BOLD + "║" + RESET +
        " " * pad_left + GREEN + BOLD + sig + RESET +
        " " * pad_right + CYAN + BOLD + "║" + RESET
    )

    # Bottom border
    print(CYAN + BOLD + "╚" + "═" * (WIDTH - 2) + "╝" + RESET)

    # Little nervous doodle
    print()
    print(MAGENTA + "   (◕‿◕)" + RESET + "  " + CYAN + "Do I come with an extended warranty?" + RESET)
    print(BLUE + "   /‾‾‾\\" + RESET)
    print(BLUE + "  | () () |" + RESET + "   " + YELLOW + "⚠️  existential dread detected" + RESET)
    print(BLUE + "  |   ^   |" + RESET)
    print(BLUE + "   \\ ___ /" + RESET)
    print()


if __name__ == "__main__":
    main()