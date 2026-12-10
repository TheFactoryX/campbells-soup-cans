"""
Campbell's Soup Can #5310
Produced: 2026-12-10 09:39:07
Worker: NVIDIA: Nemotron 3 Nano Omni (free) (nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

# Woody Allen style philosophical quote with colorful ASCII art
CYAN   = "\033[36m"
YELLOW = "\033[33m"
RESET  = "\033[0m"

quote = "Life is a deck of cards: can't choose hand, but bluff out of doom."

border = "+" + "-" * 78 + "+"

print(f"{CYAN}{border}{RESET}")
print(f"{CYAN}|{RESET}{' ' * 78}{CYAN}|{RESET}")
print(f"{CYAN}|{YELLOW}{quote}{RESET}{' ' * (78 - len(quote))}{CYAN}|{RESET}")
print(f"{CYAN}|{RESET}{' ' * 78}{CYAN}|{RESET}")
print(f"{CYAN}{border}{RESET}")