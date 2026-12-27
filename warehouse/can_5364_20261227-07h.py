"""
Campbell's Soup Can #5364
Produced: 2026-12-27 07:16:39
Worker: Particle AI: Particle-1 (free) (particle-ai/particle-1:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ❌ (missing print)

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
import sys, time

# Enable UTF-8 output on Windows if possible
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

RESET = "\033[0m"
BOLD  = "\033[1m"
DIM   = "\033[2m"
CYAN  = "\033[96m"
YELLOW= "\033[93m"
MAGENTA="\033[95m"
GREEN = "\033[92m"
RED   = "\033[91m"
BLUE  = "\033[94m"
WHITE = "\033[97m"
GRAY  = "\033[90m"

def clear():
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()

def spinner(message, cycles=3, delay=0.06):
    frames = ["⠋","⠙","⠹","⠸","⠼","⠴","⠦","⠧","⠇","⠏"]
    for i in range(cycles * len(frames)):
        sys.stdout.write("\r\033[K" + YELLOW + message + " " + frames[i % len(frames)] + RESET)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write("\r\033[K")
    sys.stdout.flush()

def draw_banner(width=58):
    title = "W O O D Y   A L L E N   S A Y S"
    top = "╔" + "═" * width + "╗"
    mid = "║" + title.center(width) + "║"
    bot = "╚" + "═" * width + "╝"
    for line, col in [(top, CYAN), (mid, YELLOW + BOLD), (bot, CYAN)]:
        sys.stdout.write(col + line + RESET + "\n")
        sys.stdout.flush()
        time.sleep(0.15)

def quote_box(lines, width=64):
    top = "╔" + "═" * width + "╗"
    bot = "╚" + "═" * width + "╝"
    sys.stdout.write(MAGENTA + top + RESET + "\n")
    sys.stdout.flush()
    for line in lines:
        sys.stdout.write(MAGENTA + "║ " + RESET)
        sys.stdout.flush()
        for ch in line:
            sys.stdout.write(WHITE + ch)
            sys.stdout.flush()
            time.sleep(0.02)
        pad = max(0, width - 2 - len(line))
        sys.stdout.write(" " * pad + MAGENTA + " ║" + RESET + "\n")
        sys.stdout.flush()
        time.sleep(0.22)
    sys.stdout.write(MAGENTA + bot + RESET + "\n")
    sys.stdout.flush()

def main():
    clear()

    spinner("  Loading existential crisis", cycles=3, delay=0.05)
    sys.stdout.write("\n")
    sys.stdout.flush()

    draw_banner()
    sys.stdout.write("\n")
    time.sleep(0.2)

    quote = [
        "I'm not afraid of death.",
        "I just don't want to be there when it happens —",
        "and frankly, I'm not crazy about being here when it doesn't.",
        "",
        "Life is like a bad restaurant: the food is terrible,",
        "the portions are tiny, and the check arrives",
        "before you've finished complaining.",
    ]

    quote_box(quote, width=64)

    time.sleep(0.3)
    sys.stdout.write("\n")

    footer = "  ★  MADE WITH LOVE, ANXIETY & TOO MUCH COFFEE  ★"
    sys.stdout.write(DIM + YELLOW)
    for ch in footer:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(0.02)
    sys.stdout.write(RESET + "\n\n")
    sys.stdout.flush()

    # Blinking cursor finale
    for _ in range(2):
        sys.stdout.write(GREEN + BOLD + "  ▊" + RESET)
        sys.stdout.flush()
        time.sleep(0.5)
        sys.stdout.write("\r\033[K")
        sys.stdout.flush()
        time.sleep(0.3)
    sys.stdout.write(GREEN + BOLD + "  ▊" + RESET + "\n")
    sys.stdout.flush()

if __name__ == "__main__":
    main()