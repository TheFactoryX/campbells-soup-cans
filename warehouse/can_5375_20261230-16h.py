"""
Campbell's Soup Can #5375
Produced: 2026-12-30 16:06:25
Worker: NVIDIA: Nemotron 3 Ultra (free) (nvidia/nemotron-3-ultra-550b-a55b:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import sys
import time
import random

# ANSI color codes
RESET = '\033[0m'
BOLD = '\033[1m'
DIM = '\033[2m'
ITALIC = '\033[3m'
UNDERLINE = '\033[4m'
BLINK = '\033[5m'

# Colors
BLACK = '\033[30m'
RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
MAGENTA = '\033[35m'
CYAN = '\033[36m'
WHITE = '\033[37m'
BRIGHT_BLACK = '\033[90m'
BRIGHT_RED = '\033[91m'
BRIGHT_GREEN = '\033[92m'
BRIGHT_YELLOW = '\033[93m'
BRIGHT_BLUE = '\033[94m'
BRIGHT_MAGENTA = '\033[95m'
BRIGHT_CYAN = '\033[96m'
BRIGHT_WHITE = '\033[97m'

# Background colors
BG_BLACK = '\033[40m'
BG_RED = '\033[41m'
BG_GREEN = '\033[42m'
BG_YELLOW = '\033[43m'
BG_BLUE = '\033[44m'
BG_MAGENTA = '\033[45m'
BG_CYAN = '\033[46m'
BG_WHITE = '\033[47m'

# The quote
QUOTE = "I told my therapist I'm having an existential crisis. He said, 'That'll be $200.' I said, 'Can I pay in installments?' He said, 'Sure — but the universe doesn't accept payment plans.'"
ATTRIBUTION = "— Woody Allen (probably)"

WOODY_ART = r"""
      ╭─────────────────────╮
      │  ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄  │
      │  █  ┌─────────┐  █  │
      │  █  │  ╭───╮  │  █  │
      │  █  │  │ ● │  │  █  │
      │  █  │  │ ○ │  │  █  │
      │  █  │  ╰───╯  │  █  │
      │  █  └─────────┘  █  │
      │  ▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀  │
      ╰─────────────────────╯
         │  ┌─────────┐  │
         │  │  NEURO  │  │
         │  │  TIC    │  │
         │  └─────────┘  │
"""

def clear_screen():
    print('\033[2J\033[H', end='')

def hide_cursor():
    print('\033[?25l', end='')

def show_cursor():
    print('\033[?25h', end='')

def move_cursor(row, col):
    print(f'\033[{row};{col}H', end='')

def typewriter(text, color=WHITE, delay=0.03, newline=True):
    for char in text:
        print(f'{color}{char}{RESET}', end='', flush=True)
        time.sleep(delay)
    if newline:
        print()

def fade_in(text, color=WHITE, steps=10):
    for i in range(steps + 1):
        alpha = i / steps
        r = int(255 * alpha)
        g = int(255 * alpha)
        b = int(255 * alpha)
        print(f'\033[38;2;{r};{g};{b}m{text}\033[0m', end='\r', flush=True)
        time.sleep(0.05)
    print()

def rainbow_text(text):
    colors = [RED, YELLOW, GREEN, CYAN, BLUE, MAGENTA]
    result = ''
    for i, char in enumerate(text):
        if char != ' ':
            result += colors[i % len(colors)] + char
        else:
            result += ' '
    return result + RESET

def sparkle_animation(duration=2):
    sparkles = ['✦', '✧', '⋆', '✵', '✸', '✹', '✺', '✻', '✼', '✽']
    end_time = time.time() + duration
    width = 60
    while time.time() < end_time:
        line = ''
        for _ in range(width):
            if random.random() < 0.1:
                line += random.choice([YELLOW, BRIGHT_YELLOW, WHITE]) + random.choice(sparkles) + RESET
            else:
                line += ' '
        print(f'\r{line}', end='', flush=True)
        time.sleep(0.1)
    print()

def draw_box(text_lines, border_color=CYAN, title=None):
    max_len = max(len(line) for line in text_lines)
    if title:
        max_len = max(max_len, len(title) + 4)
    
    top = f'{border_color}╭{"─" * (max_len + 2)}╮{RESET}'
    bottom = f'{border_color}╰{"─" * (max_len + 2)}╯{RESET}'
    
    print(top)
    if title:
        title_line = f'{border_color}│{RESET} {BOLD}{YELLOW}{title.center(max_len)}{RESET} {border_color}│{RESET}'
        print(title_line)
        print(f'{border_color}├{"─" * (max_len + 2)}┤{RESET}')
    
    for line in text_lines:
        padding = max_len - len(line)
        left_pad = padding // 2
        right_pad = padding - left_pad
        print(f'{border_color}│{RESET} {" " * left_pad}{line}{" " * right_pad} {border_color}│{RESET}')
    print(bottom)

def main():
    hide_cursor()
    try:
        clear_screen()
        
        # Opening sparkle
        print(f'\n{CYAN}{BOLD}')
        for i in range(3):
            print(' ' * (15 - i*3) + '✦ ✧ ⋆ ✵ ✸ ✹ ✺ ✻ ✼ ✽' * 2)
            time.sleep(0.2)
        print(RESET)
        
        # Draw Woody ASCII art with animation
        art_lines = WOODY_ART.strip('\n').split('\n')
        for line in art_lines:
            print(f'{MAGENTA}{line}{RESET}')
            time.sleep(0.08)
        
        print()
        time.sleep(0.3)
        
        # Typewriter the quote
        print(f'{YELLOW}{"─" * 60}{RESET}')
        print(f'{CYAN}  💭  WOODY ALLEN THOUGHT GENERATOR v1.0  💭{RESET}')
        print(f'{YELLOW}{"─" * 60}{RESET}')
        print()
        
        # Split quote into sentences for dramatic effect
        sentences = QUOTE.split('. ')
        for i, sentence in enumerate(sentences):
            if i == len(sentences) - 1:
                sentence = sentence.rstrip('.')
            typewriter(f'  {sentence}.', BRIGHT_WHITE, delay=0.02)
            time.sleep(0.4)
        
        print()
        time.sleep(0.3)
        
        # Attribution with style
        typewriter(f'  {ITALIC}{DIM}{ATTRIBUTION}{RESET}', BRIGHT_BLACK, delay=0.05)
        
        print()
        print(f'{YELLOW}{"─" * 60}{RESET}')
        
        # Final sparkle burst
        print()
        sparkle_animation(1.5)
        
        # Philosophical footer
        footers = [
            "Remember: Anxiety is just your brain doing cardio.",
            "The universe called. It said 'lol'.",
            "Existence is a subscription service you didn't sign up for.",
            "Your therapist has a therapist. Think about that.",
            "Death is nature's way of saying 'your table is ready.'",
        ]
        footer = random.choice(footers)
        print(f'\n{BRIGHT_BLACK}{ITALIC}  {footer}{RESET}\n')
        
    finally:
        show_cursor()

if __name__ == '__main__':
    main()