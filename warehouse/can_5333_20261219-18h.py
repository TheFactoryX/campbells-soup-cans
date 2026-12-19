"""
Campbell's Soup Can #5333
Produced: 2026-12-19 18:27:45
Worker: NVIDIA: Nemotron 3.5 Lightning (free) (nvidia/nemotron-3.5-lightning:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
"""
Woody Allen‑style philosophical quote, served with ANSI colors
and a tiny terminal animation. Pure Python, single file, no deps.
"""

import time
import sys

# ── ANSI color shortcuts ────────────────────────────────────────────
RESET = "\033[0m"
RED   = "\033[1;31m"
GRN   = "\033[1;32m"
YEL   = "\033[1;33m"
BLU   = "\033[1;34m"
MAG   = "\033[1;35m"


def spinner(msg, duration=2.0):
    """A tiny spinning‑loader while we build suspense."""
    chars = "|/-\\"
    end = time.time() + duration
    i = 0
    while time.time() < end:
        sys.stdout.write(f"\r{YEL}{msg}{RESET} {chars[i % 4]}")
        sys.stdout.flush()
        i += 1
        time.sleep(0.1)
    # clear the line
    sys.stdout.write("\r" + " " * (len(msg) + 6) + "\r")
    sys.stdout.flush()


def typewriter(text, delay=0.03):
    """Type‑writer effect, character by character."""
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()


# ── The Woody original ──────────────────────────────────────────────
QUOTE = (
    "I'm not afraid of death. I just don't want to be there when it happens. "
    "Mostly because I'd rather not be the awkward guest who stays at the "
    "party after the music stops."
)

# ── ASCII “comedy club” sign ─────────────────────────────────────────
SIGN = r"""
     \     /
      \   /
       \ /
      / \
     /   \
    /_____\
"""


if __name__ == "__main__":
    # 1. spinner
    spinner("Loading existential humor…")

    # 2. print the sign in yellow
    print(f"{YEL}{SIGN.strip()}{RESET}")

    # 3. typewriter the quote in magenta
    print()
    colored = f"{MAG}{QUOTE}{RESET}"
    typewriter(colored)

    # 4. footer
    print()
    print(f"{YEL}{'─' * 60}{RESET}")
    print(f"{GRN}   If you didn't snort‑laugh, please see a therapist. Or a priest.")
    print(f"{YEL}{'─' * 60}{RESET}")