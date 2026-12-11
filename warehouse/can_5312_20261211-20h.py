"""
Campbell's Soup Can #5312
Produced: 2026-12-11 20:54:25
Worker: Recursive: Flint Latest (free) (~recursive/flint-latest:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import sys
import time

# ---------- Configuration ----------
QUOTE = "I don't want to be immortal through my work; I want to be immortal through my excuses."
# Split into words (keep punctuation attached)
WORDS = QUOTE.split(' ')

# ANSI colors
COLORS = ['31', '32', '33', '34', '35', '36']  # red, green, yellow, blue, magenta, cyan

def print_colored(text, color, bold=False):
    """Print text with given ANSI color, optionally bold."""
    style = '1;' if bold else ''
    sys.stdout.write(f"\033[{style}{color}m{text}\033[0m")
    sys.stdout.flush()

def typewriter_word(word, color, bold=False, delay=0.02):
    """Print a word character by character with the given color."""
    for ch in word:
        print_colored(ch, color, bold)
        time.sleep(delay)
    # Add a space after the word (except maybe the last)
    sys.stdout.write(' ')
    sys.stdout.flush()

def main():
    # Banner
    print("\n" + "="*60)
    print_colored("  🎭  Woody Allen-ish Wisdom  🎭  ", '35', bold=True)
    print("="*60 + "\n")

    # Intro line
    print_colored("Let me think out loud...", '33', bold=True)
    time.sleep(1)
    print()

    # Print the quote word by word
    for i, word in enumerate(WORDS):
        color = COLORS[i % len(COLORS)]
        bold = (i == 0)  # bold first word
        typewriter_word(word, color, bold, delay=0.03)
        # Small pause between words
        time.sleep(0.1)

    # Newline after the quote
    print("\n" + "="*60)
    print_colored("And that's the truth, or at least my version of it.", '34', bold=True)
    print("="*60 + "\n")

if __name__ == "__main__":
    main()