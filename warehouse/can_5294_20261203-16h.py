"""
Campbell's Soup Can #5294
Produced: 2026-12-03 16:34:34
Worker: NVIDIA: Nemotron 3.5 Lightning (free) (nvidia/nemotron-3.5-lightning:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
import sys, time

# A Woody Allen style philosophical quote
quote = ("I'm not afraid of death. I just don't want to be there when it happens. "
         "Also, I was really hoping for a dramatic final monologue, "
         "but my life just auto-plays like a bad sitcom.")

RESET = "\033[0m"
# Rainbow ANSI foreground codes
RAINBOW = [31, 33, 34, 35, 32, 36]  # red, yellow, blue, magenta, green, cyan

def col(txt, n): return f"\033[{n}m{txt}{RESET}"

# Typewriter effect with optional delay
def typewriter(t, d=0.02):
    for ch in t:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(d)
    sys.stdout.write("\n")

if __name__ == "__main__":
    # Draw a cycling-color ASCII box (3 rapid frames)
    for _ in range(3):
        for c in RAINBOW:
            top    = col("┏" + "━"*60 + "┓", c)
            bottom = col("┗" + "━"*60 + "┛", c)
            sides  = col("┃" + " "*60 + "┃", c)
            # Center the quote line (safely truncate/center)
            q = quote[:57].ljust(59)
            txt  = col("┃  " + q + "  ┃", c)
            print(top); print(sides); print(txt); print(bottom)
            time.sleep(0.012)

    # Typewriter-reveal the quote in bright cyan
    typewriter(col(quote, 36))