"""
Campbell's Soup Can #5291
Produced: 2026-11-30 23:24:35
Worker: Recursive: Flint (free) (recursive/flint-v1.0:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import time

quote = "I'm not saying I'm not afraid of death, but I'm pretty sure it's just a rumor."

RED = "\033[91m"
BLUE = "\033[94m"
CYAN = "\033[96m"
RESET = "\033[0m"
BOLD = "\033[1m"

def main():
    print(CYAN + "✨ The Universe's Little Secret ✨" + RESET)
    print()
    print(RED + "=" * 60 + RESET)
    words = quote.split()
    colored_words = []
    for i, word in enumerate(words):
        if i % 2 == 0:
            colored_words.append(f"{RED}{BOLD}{word}{RESET}")
        else:
            colored_words.append(f"{BLUE}{word}{RESET}")
    print(" ".join(colored_words))
    print(RED + "=" * 60 + RESET)
    print(CYAN + "— Woody Allen (probably)" + RESET)

if __name__ == "__main__":
    main()