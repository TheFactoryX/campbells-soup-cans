"""
Campbell's Soup Can #5321
Produced: 2026-12-17 02:26:24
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
import shutil

# ANSI escape codes
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"
BOLD = "\033[1m"
RESET = "\033[0m"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"
CLEAR_SCREEN = "\033[2J\033[H"


def wrap_text(text, width):
    """Simple word wrap without external dependencies."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = (current + " " + word).strip()
        if len(trial) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def type_box_line(content, width, text_color=MAGENTA, delay=0.04):
    """Print one line inside the box with a typewriter effect."""
    padding = max(0, width - len(content))
    if padding < 0:
        content = content[:width]
        padding = 0

    sys.stdout.write(f"{YELLOW}{BOLD}║{RESET} {text_color}")
    sys.stdout.flush()
    for ch in content:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(f"{RESET}{' ' * padding} {YELLOW}{BOLD}║{RESET}\n")
    sys.stdout.flush()


def print_border(width, kind="top"):
    inner = "═" * (width + 2)
    if kind == "top":
        print(f"{YELLOW}{BOLD}╔{inner}╗{RESET}")
    elif kind == "bottom":
        print(f"{YELLOW}{BOLD}╚{inner}╝{RESET}")
    else:
        print(f"{YELLOW}{BOLD}╠{inner}╣{RESET}")


def main():
    try:
        sys.stdout.write(HIDE_CURSOR)
        sys.stdout.write(CLEAR_SCREEN)
        sys.stdout.flush()

        term_width = 80
        try:
            term_width = shutil.get_terminal_size().columns
        except Exception:
            pass

        width = min(58, max(40, term_width - 4))

        quote = (
            "I don't believe in an afterlife, "
            "but I'm bringing a sweater just in case it's drafty and judgmental."
        )
        attribution = "- Woody Allen (probably, between therapy sessions)"

        # Anxious little ASCII Woody
        ascii_art = [
            f"{CYAN}   .-----------.{RESET}",
            f"{CYAN}  /             \\{RESET}",
            f"{CYAN} |   o     o    |{RESET}",
            f"{CYAN} |     ___      |{RESET}",
            f"{CYAN} |  \\  ---  /  |{RESET}",
            f"{CYAN}  \\  \\_____/  /{RESET}",
            f"{CYAN}   '-----------'{RESET}",
            f"{MAGENTA}     |     |{RESET}",
        ]

        for line in ascii_art:
            print(line)
            time.sleep(0.12)

        print()

        # Title
        title = "A Neurotic Meditation"
        title_pad = max(0, width - len(title))
        print(f"{YELLOW}{BOLD}║{RESET} {BOLD}{WHITE}{title}{RESET}{' ' * title_pad} {YELLOW}{BOLD}║{RESET}")
        print_border(width, "mid")

        # The quote, wrapped and typed
        lines = wrap_text(quote, width)
        for line in lines:
            type_box_line(line, width, text_color=MAGENTA, delay=0.05)
            time.sleep(0.15)

        print_border(width, "mid")

        # Attribution
        attr = f" {attribution} "
        if len(attr) > width:
            attr = attr[:width]
        attr_pad = width - len(attr)
        left = attr_pad // 2
        right = attr_pad - left
        sys.stdout.write(f"{YELLOW}{BOLD}║{RESET} {' ' * left}{CYAN}{attr}{RESET}{' ' * right} {YELLOW}{BOLD}║{RESET}\n")
        sys.stdout.flush()
        time.sleep(0.3)

        print_border(width, "bottom")
        print()

        # Footer neurotic loop
        states = [
            f"{GREEN}* sighs deeply *{RESET}",
            f"{GREEN}* checks pulse *{RESET}",
            f"{GREEN}* rehearses argument with void *{RESET}",
            f"{GREEN}* worries about nothing *{RESET}",
        ]
        for _ in range(4):
            for state in states:
                sys.stdout.write(f"\r{state}   ")
                sys.stdout.flush()
                time.sleep(0.5)
        print()

    finally:
        sys.stdout.write(SHOW_CURSOR)
        sys.stdout.flush()


if __name__ == "__main__":
    main()