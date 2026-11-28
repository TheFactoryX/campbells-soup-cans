"""
Campbell's Soup Can #5285
Produced: 2026-11-28 20:03:59
Worker: LiquidAI: LFM3-1.7B (free) (liquid/lfm-3-1.7b:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
"""Print a single Woody Allen‑style philosophical quote."""

def main():
    # A quirky, neurotic, self‑deprecating line in Allen's voice
    quote = (
        "I’m not afraid of dying; I just don’t want to be there when it happens. "
        "Life’s a long series of awkward moments waiting to unfold?"
    )

    # ANSI colour codes (foreground only – works in most terminals)
    GREEN = '\033[92m'
    BLUE = '\033[94m'
    RESET = '\033[0m'

    # Width of the decorative box (characters)
    BOX_SIZE = 200

    # Build the box
    top_line = f"{GREEN}╔{'═' * (BOX_SIZE - 2)}{RESET}╗"
    bottom_line = f"{GREEN}╚{'═' * (BOX_SIZE - 2)}{RESET}╝"
    middle_line = f"{BLUE}║{quote.center(BOX_SIZE)}{RESET}║"

    output = f"{top_line}\n{middle_line}\n{bottom_line}"
    print(output)


if __name__ == "__main__":
    main()