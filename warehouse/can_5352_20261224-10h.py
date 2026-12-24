"""
Campbell's Soup Can #5352
Produced: 2026-12-24 10:40:19
Worker: MoonshotAI: Kimi Pro Latest (~moonshotai/kimi-pro-latest)
Employment: Paid
Flavor: Woody Allen Philosophy
Quality: ❌ (broken)

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
"""A tiny, beautifully formatted request to existence."""

import os
import shutil
import sys
import textwrap
import time


QUOTE = (
    "I don't need life to have a meaning; I'd settle for an apology "
    "and some indication of where I parked."
)


def configure_terminal():
    """Enable ANSI colors on modern Windows terminals."""
    if os.name == "nt":
        os.system("")


configure_terminal()

USE_COLOR = sys.stdout.isatty() and "NO_COLOR" not in os.environ
ANIMATE = sys.stdout.isatty() and "NO_ANIMATION" not in os.environ


def paint(code, text):
    if USE_COLOR:
        return f"\033[{code}m{text}\033[0m"
    return text


def pause(seconds):
    if ANIMATE:
        time.sleep(seconds)


def type_character(character):
    sys.stdout.write(character)
    sys.stdout.flush()
    if ANIMATE:
        if character in ".!?":
            time.sleep(0.13)
        elif character in ",;:":
            time.sleep(0.06)
        else:
            time.sleep(0.009)


def main():
    columns = shutil.get_terminal_size((80, 24)).columns
    width = max(30, min(74, columns - 2))
    indent = " " * max(0, (columns - width) // 2)

    cosmos = [
        "         .          *               .",
        "   *         .-~~~~~~~~~~~~~-.         ",
        "            /   .         .   \\       ",
        "           |      ( -_- )      |       ",
        "            \\  *           .  /       ",
        "             '-~~~~~~~~~~~~~-'         ",
        "       .              |              . ",
    ]
    cosmic_colors = ("94", "96", "95", "1;95", "95", "96", "94")

    # A shooting star crosses the terminal before the cosmos delivers its reply.
    if ANIMATE:
        trail_length = max(12, min(48, columns - 12))
        for position in range(0, trail_length, 3):
            frame = " " * position + paint("1;93", "*") + paint("90", "~~~")
            sys.stdout.write("\r" + frame)
            sys.stdout.flush()
            time.sleep(0.035)
        sys.stdout.write("\r" + " " * (trail_length + 8) + "\r")

    print()
    for color, line in zip(cosmic_colors, cosmos):
        print(paint(color, line.center(columns)))
    pause(0.25)

    print()
    quoted = f'"{QUOTE}"'
    inner_width = width - 4
    lines = textwrap.wrap(
        quoted,
        width=inner_width,
        break_long_words=False,
        break_on_hyphens=False,
    )

    horizontal = "+" + paint("90", "=") + "-" * (width - 4) + paint("90", "=") + "+"
    print(indent + paint("1;36", horizontal))

    # A quiet line of space makes the box feel less claustrophobic than life.
    print(indent + paint("36", "| ") + " " * inner_width + paint("36", " |"))

    for line_number, line in enumerate(lines):
        print(indent, end="")
        sys.stdout.write(paint("36", "| "))
        if USE_COLOR:
            sys.stdout.write("\033[1;97m" if line_number % 2 == 0 else "\033[97m")

        for character in line:
            type_character(character)

        if USE_COLOR:
            sys.stdout.write("\033[0m")
        sys.stdout.write(" " * (inner_width - len(line)))
        sys.stdout.write(paint("36", " |") + "\n")

    print(indent + paint("36", "| ") + " " * inner_width + paint("36", " |"))
    print(indent + paint("1;36", horizontal))

    # The plaintiff, still optimistic enough to be standing beneath the box.
    human = [r"   (o_o)", r"   /|\", r"   / \"]
    print()
    for line in human:
        print(paint("90", line.center(columns)))
    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.stdout.write("\033[0m\n" if USE_COLOR else "\n")