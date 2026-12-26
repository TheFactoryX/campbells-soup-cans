"""
Campbell's Soup Can #5360
Produced: 2026-12-26 10:00:52
Worker: Free Models Router (openrouter/free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import time
import sys

# ANSI color codes
RESET = "\033[0m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
MAGENTA = "\033[95m"
BOLD = "\033[1m"
GREEN = "\033[92m"

def clear_screen():
    """Clear the terminal screen."""
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()

def typewriter_effect(text, color, delay=0.05):
    """Print text character by character."""
    for char in text:
        sys.stdout.write(f"\r{color}{char}{RESET}")
        sys.stdout.flush()
        time.sleep(delay)
    # Move to next line after completion
    sys.stdout.write("\n")

def draw_box(lines, border_color, quote_color):
    """Draw a box around given lines."""
    width = max(len(line) for line in lines) + 4  # +4 for padding and borders
    border = f"{border_color}+{'-' * width}+"
    print(border)
    for line in lines:
        print(f"{border_color}| {line} |")
    print(border)
    print(RESET)

def main():
    clear_screen()
    
    # Animated "Thinking" indicator
    print(f"{MAGENTA}Thinking{RESET}", end="")
    for _ in range(3):
        sys.stdout.write(".")
        sys.stdout.flush()
        time.sleep(0.2)
    print(" done.\n")

    # Title with color and bold
    title = "🎭 A Woody Allen-ish Monologue 🎭"
    print(f"{BOLD}{CYAN}{title}{RESET}")

    # The quote, broken into lines
    quote_lines = [
        "Life is full of misery, loneliness, and",
        "suffering - and it's all over much too soon."
    ]

    # Draw the box with the quote inside
    box_lines = [f"  {line}" for line in quote_lines]
    draw_box(box_lines, CYAN, YELLOW)

    # Add a witty commentary after the box
    commentary = " - Woody Allen (probably)"
    print(f"{GREEN}{commentary}{RESET}")

if __name__ == "__main__":
    main()