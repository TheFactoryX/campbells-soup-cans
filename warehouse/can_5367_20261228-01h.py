"""
Campbell's Soup Can #5367
Produced: 2026-12-28 01:06:06
Worker: Free Models Router (openrouter/free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import sys
import time
import random

RESET = "\033[0m"
BOLD = "\033[1m"
ITALIC = "\033[3m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"
COLORS = ["\033[91m", "\033[93m", "\033[94m", "\033[95m", "\033[96m"]

def clear():
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()

def wrap_text(text, width):
    words = text.split()
    lines = []
    current = []
    current_len = 0
    for word in words:
        wlen = len(word)
        needed = wlen if not current else current_len + 1 + wlen
        if needed > width:
            lines.append(" ".join(current))
            current = [word]
            current_len = wlen
        else:
            current.append(word)
            current_len = needed
    if current:
        lines.append(" ".join(current))
    return lines

def main():
    clear()

    print(MAGENTA + BOLD)
    print(r"""
       ___
     /  _  \
    |  / \  |
    | |   | |
    |  \_/  |
     \_____/
    """)
    print(RESET)

    quote = (
        "I'm not afraid of the void. I'm just worried the void doesn't accept "
        "my insurance, has terrible Yelp reviews, and my therapist isn't in-network."
    )
    attribution = "- Woody Allen (probably, if he had a PPO)"

    width = 62
    top = CYAN + BOLD + "╔" + "═" * width + "╗" + RESET
    mid_empty = CYAN + BOLD + "║" + " " * width + "║" + RESET
    bottom = CYAN + BOLD + "╚" + "═" * width + "╝" + RESET

    print(top)
    print(mid_empty)

    lines = wrap_text(quote, width - 4)

    for line in lines:
        colored_words = []
        for word in line.split():
            colored_words.append(random.choice(COLORS) + word + RESET)
        colored_line = " ".join(colored_words)
        padded = colored_line + " " * (width - 2 - len(line))
        print(CYAN + BOLD + "║ " + RESET + padded + CYAN + BOLD + " ║" + RESET)
        time.sleep(0.25)

    print(mid_empty)

    attr_len = len(attribution)
    total_pad = width - 2 - attr_len
    left_pad = total_pad // 2
    right_pad = total_pad - left_pad
    print(
        CYAN + BOLD + "║" + RESET
        + " " * left_pad
        + ITALIC + attribution + RESET
        + " " * right_pad
        + CYAN + BOLD + "║" + RESET
    )

    print(bottom)
    print()

if __name__ == "__main__":
    main()