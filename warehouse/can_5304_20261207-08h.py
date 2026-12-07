"""
Campbell's Soup Can #5304
Produced: 2026-12-07 08:14:46
Worker: Tinsel Alpha (stealth/tinsel-alpha)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

# A tiny existential jazz machine: press run, worry responsibly.
import sys
import time
import textwrap

RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
RAINBOW = ["\033[91m", "\033[93m", "\033[92m", "\033[96m", "\033[94m", "\033[95m"]

QUOTE = (
    "Life is meaningless, death is unavoidable, and I'm still late for "
    "therapy because I couldn't decide whether to be anxious about both "
    "at once or just pick one and commit to it properly."
)

GLASSES_ART = [
    "          ♪        ♫",
    "   ▄▄▄▄▄▄   ▄▄▄▄▄▄",
    "   █  ◉ █───█ ◉  █",
    "   ▀▀▀▀▀▀   ▀▀▀▀▀▀",
    "         ╰─╯  ♩ ♬ ♪",
]


def appear_glasses():
    for line in GLASSES_ART:
        print(f"{CYAN}{BOLD}{line.center(62)}{RESET}", flush=True)
        time.sleep(0.06)


def calibrate_existential_dread():
    total = 28
    print()
    for i in range(total + 1):
        filled = "█" * i
        empty = "░" * (total - i)
        pct = i * 100 // total
        sys.stdout.write(
            f"\r        {CYAN}[{YELLOW}{filled}{DIM}{empty}{CYAN}] "
            f"{WHITE}{pct:3d}% {MAGENTA}{BOLD}worrying...{RESET}"
        )
        sys.stdout.flush()
        time.sleep(0.028 if i < total else 0.2)
    print()
    print()


def type_quote_in_box():
    lines = textwrap.wrap(QUOTE, width=54)
    inner = max(len(line) for line in lines)
    top = "╭" + "─" * (inner + 2) + "╮"
    bottom = "╰" + "─" * (inner + 2) + "╯"

    print(f"  {MAGENTA}{top}{RESET}", flush=True)
    time.sleep(0.12)

    rainbow_index = 0
    for line in lines:
        sys.stdout.write(f"  {MAGENTA}│{RESET} ")
        sys.stdout.flush()
        for ch in line:
            color = RAINBOW[rainbow_index % len(RAINBOW)]
            rainbow_index += 1
            sys.stdout.write(f"{color}{ch}{RESET}")
            sys.stdout.flush()
            time.sleep(0.005 if ch == " " else 0.015)
        padding = inner - len(line)
        sys.stdout.write(" " * padding + f" {MAGENTA}│{RESET}\n")
        sys.stdout.flush()
        time.sleep(0.06)

    print(f"  {MAGENTA}{bottom}{RESET}", flush=True)


def clarinet_finale():
    frames = [
        "★ ☆ ♪ ☆ ★",
        "☆ ★ ♫ ★ ☆",
        "★ ☆ ♪ ☆ ★",
    ]
    for frame in frames:
        sys.stdout.write(f"\r{MAGENTA}{BOLD}{frame.center(60)}{RESET}")
        sys.stdout.flush()
        time.sleep(0.22)
    print()


def main():
    print()
    appear_glasses()
    calibrate_existential_dread()
    type_quote_in_box()
    print()
    clarinet_finale()


if __name__ == "__main__":
    main()