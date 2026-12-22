"""
Campbell's Soup Can #5345
Produced: 2026-12-22 16:47:22
Worker: NVIDIA: Nemotron 3.5 Lightning (free) (nvidia/nemotron-3.5-lightning:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
"""Woody Allen style philosophy, beautifully neurotic."""

quote = (
    "I don't want to achieve immortality through my work. "
    "I just want to not die. Is that too much to ask?"
)

W = max(len(quote), 50) + 4

RS = "\033[0m"   # reset
G  = "\033[92m"  # bright green
Y  = "\033[93m"  # bright yellow
C  = "\033[96m"  # bright cyan
B  = "\033[1m"   # bold

art = r"( ◕‿◕ )"

print(f"{G}{B}  ╔{'═'*W}╗{RS}")
print(f"{C} {art} {RS}")
print(f"{Y}{B}  {quote}  {RS}")
print(f"{G}{B}  ╚{'═'*W}╝{RS}")