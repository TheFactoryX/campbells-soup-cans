"""
Campbell's Soup Can #5358
Produced: 2026-12-25 22:56:35
Worker: Google: Gemma 4 26B A4B  (TEE) (google/gemma-4-26b-a4b-it:tee)
Employment: Paid
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import time
import sys
import random

# ANSI Color Codes
CYAN = "\033[96m"
MAGENTA = "\033[95m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
RED = "\033[91m"
BOLD = "\033[1m"
UNDERLINE = "\033[4m"
RESET = "\033[0m"

def clear_screen():
    print("\033[H\033[J", end="")

def typewriter(text, delay=0.06, color=RESET):
    """Simulates a neurotic, hesitant typing effect."""
    for char in text:
        sys.stdout.write(f"{color}{char}{RESET}")
        sys.stdout.flush()
        # Add a little 'stutter' to the typing to mimic neurosis
        time.sleep(delay + random.uniform(0, 0.1))
    print()

def draw_frame(content, width=60):
    """Draws a fancy, slightly pretentious box."""
    top = f"{MAGENTA}╔{'═' * (width-2)}╗{RESET}"
    bottom = f"{MAGENTA}╚{'═' * (width-2)}╝{RESET}"
    
    print(top)
    for line in content:
        padding = width - len(line) - 2
        if padding > 0:
            print(f"{MAGENTA}║{RESET}{line}{' ' * padding}{MAGENTA}║{RESET}")
        else:
            print(f"{MAGENTA}║{RESET}{line[:width-4]}{' ' * (padding + 2)}{MAGENTA}║{RESET}")
    print(bottom)

def neurotic_intellectual_intro():
    """Prints some dramatic, anxious ASCII art."""
    intro_art = [
        "      .---.      ",
        "     /     \\     ",
        "    | () () |    ",
        "     \\  ^  /     ",
        "      |||||      ",
        "      '---'      ",
        "  (A Nervous Soul)"
    ]
    for line in intro_art:
        print(f"{CYAN}{line}{RESET}")
        time.sleep(0.2)
    print("\n")

def main():
    clear_screen()
    
    # The Quote
    quote = "I don't want to find the meaning of life; I just want to find a way to spend the next ten minutes without having a panic attack about the void."
    
    neurotic_intellectual_intro()
    
    time.sleep(1)
    print(f"{YELLOW}--- SESSION START: Existential Dread Analysis ---{RESET}\n")
    time.sleep(1.5)

    # Preparing the text for the box
    words = quote.split(' ')
    lines = []
    current_line = ""
    
    for word in words:
        if len(current_line) + len(word) + 1 < 50:
            current_line += (word + " ")
        else:
            lines.append(current_line.strip())
            current_line = word + " "
    lines.append(current_line.strip())

    # The Performance
    print(f"{BOLD}{UNDERLINE}THOUGHT OF THE DAY:{RESET}")
    print()
    
    # Animate the drawing of the box and text
    draw_frame(lines)
    
    print("\n")
    typewriter("...and honestly, even the void seems a bit too much paperwork.", 0.08, RED)
    
    print("\n")
    time.sleep(1)
    print(f"{GREEN}Status: Neurotic but functioning.{RESET}")
    print(f"{GREEN}Probability of existential crisis in next 5 mins: 98.4%{RESET}")
    print("\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{RED}Even the interruption was an existential crisis.{RESET}")