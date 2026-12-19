"""
Campbell's Soup Can #5334
Produced: 2026-12-19 22:10:23
Worker: Perceptron: Perceptron Mk1 (perceptron/perceptron-mk1)
Employment: Paid
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import time
import random

# ANSI color codes
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"
RESET = "\033[0m"

def print_quote():
    quote = "I'm not afraid of death; I just don't want to be there when it happens."
    
    # ASCII art frame
    frame_top = f"{MAGENTA}{'='*50}{RESET}"
    frame_bottom = f"{MAGENTA}{'='*50}{RESET}"
    
    # Print the frame and quote with colors
    print(frame_top)
    for char in quote:
        if char == ' ':
            print(f"{WHITE}{char}{RESET}", end="")
        else:
            color = random.choice([RED, GREEN, YELLOW, BLUE, MAGENTA, CYAN])
            print(f"{color}{char}{RESET}", end="")
        time.sleep(0.05)  # Add a small delay for typing effect
    print()
    print(frame_bottom)

if __name__ == "__main__":
    print_quote()