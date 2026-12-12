"""
Campbell's Soup Can #5313
Produced: 2026-12-12 11:07:17
Worker: Qwen: Qwen3.5 Plus 2026-04-20 (qwen/qwen3.5-plus-20260420)
Employment: Paid
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import sys
import time

def main():
    # ANSI Color Palette
    R = "\033[0m"
    C = "\033[36m"
    Y = "\033[33m"
    M = "\033[35m"
    G = "\033[32m"
    D = "\033[2m"
    B = "\033[1m"

    width = 68
    
    # Header
    print(f"{C}╔{'═'*width}╗{R}")
    print(f"{C}║{R} {Y}{B}⚙️ EXISTENTIAL DIAGNOSTIC RUNNING...{R}{C}{' '*(width-36)}║{R}")
    print(f"{C}║{R} {D}(The cosmos is currently ignoring your anxiety tickets){C}{' '*(width-36)}║{R}")
    print(f"{C}╠{'═'*width}╣{R}")
    print(f"{C}║{R} {M}{' ' * (width-4)}║{R}")

    # Quote Lines
    quote_lines = [
        "\"I've finally accepted that the universe is",
        "fundamentally indifferent to my existential",
        "dread, which feels less like cosmic truth",
        "and more like a politely worded rejection",
        "letter from a deity who never returned my",
        "voicemails. Honestly, enlightenment sounds",
        "less like spiritual awakening and more like",
        "an overpriced support group with bad coffee.\""
    ]

    # Typewriter Animation
    for line in quote_lines:
        sys.stdout.write(f"{C}║{R} {M}")
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.025)
        pad = max(0, width - len(line) - 4)
        sys.stdout.write(f"{' '*pad}{C}║{R}\n")
        time.sleep(0.15)

    # Footer
    print(f"{C}║{R} {M}{' ' * (width-4)}║{R}")
    print(f"{C}╠{'═'*width}╣{R}")
    print(f"{C}║{R} {G}{B}Neurotic Load: █████████░ 9/10{R}{C}{' '*(width-34)}║{R}")
    print(f"{C}║{R} {D}Therapy Status: Currently overbooked. Please breathe.{C}{' '*(width-36)}║{R}")
    print(f"{C}╚{'═'*width}╝{R}")

    print(f"{Y}{' ' * (width//2 - 4)}{B}✧{R} {D}You're welcome.{R}")

if __name__ == "__main__":
    main()