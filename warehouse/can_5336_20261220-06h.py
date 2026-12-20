"""
Campbell's Soup Can #5336
Produced: 2026-12-20 06:21:21
Worker: Free Models Router (openrouter/free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import sys
import time

# ANSI escape codes
RESET = '\033[0m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
CYAN = '\033[96m'
MAGENTA = '\033[95m'
BG_DARK = '\033[48;5;236m'

def set_bg():
    sys.stdout.write(BG_DARK)
    sys.stdout.flush()

def reset_bg():
    sys.stdout.write(RESET)
    sys.stdout.flush()

def print_border(char):
    total_width = 60
    line = '+' + char * (total_width - 2) + '+'
    sys.stdout.write(line + '\n')
    sys.stdout.flush()

def print_line_with_text(text, text_color=CYAN, left_color=GREEN, right_color=GREEN, pad_to=56):
    sys.stdout.write(f"{left_color}| {RESET}")
    sys.stdout.write(f"{text_color}{text}{RESET}")
    # pad with spaces to reach pad_to
    spaces_needed = pad_to - len(text)
    for _ in range(spaces_needed):
        sys.stdout.write(' ')
    sys.stdout.flush()
    sys.stdout.write(f"{right_color} |{RESET}")
    sys.stdout.write('\n')
    sys.stdout.flush()

def main():
    set_bg()
    
    # Title
    title = "WOODY ALLEN'S PHILOSOPHY"
    sys.stdout.write(f"{MAGENTA}{title}{RESET}\n")
    sys.stdout.flush()
    
    subtitle = "A profound observation, delivered with neurotic charm."
    sys.stdout.write(f"{CYAN}{subtitle}{RESET}\n")
    sys.stdout.flush()
    
    # Top border
    print_border('-')
    
    # Left border for the quote line
    sys.stdout.write(f"{GREEN}| {RESET}")
    sys.stdout.flush()
    
    # Type the quote character by character
    quote = "I'm not afraid of death; I just don't want to be there."
    sys.stdout.write(f"{YELLOW}")
    for ch in quote:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(0.05)
    # Reset color and pad with spaces
    sys.stdout.write(f"{RESET}")
    content_width = 56
    num_spaces = content_width - len(quote)
    for _ in range(num_spaces):
        sys.stdout.write(' ')
    sys.stdout.flush()
    # Right border
    sys.stdout.write(f"{GREEN} |{RESET}")
    sys.stdout.write('\n')
    sys.stdout.flush()
    
    # Attribution line
    print_line_with_text("- Woody Allen")
    
    # Bottom border
    print_border('-')
    
    reset_bg()

if __name__ == "__main__":
    main()