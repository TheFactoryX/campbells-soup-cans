"""
Campbell's Soup Can #5300
Produced: 2026-12-06 00:06:04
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

# Woody Allen's color palette: neurotic beige, existential gray, panic red, therapy blue
RESET = '\033[0m'
BOLD = '\033[1m'
DIM = '\033[2m'
ITALIC = '\033[3m'
UNDERLINE = '\033[4m'
BLINK = '\033[5m'

# Colors
BEIGE = '\033[38;5;180m'
GRAY = '\033[38;5;245m'
DARK_GRAY = '\033[38;5;240m'
RED = '\033[38;5;196m'
PINK = '\033[38;5;211m'
BLUE = '\033[38;5;39m'
CYAN = '\033[38;5;51m'
GREEN = '\033[38;5;83m'
YELLOW = '\033[38;5;220m'
ORANGE = '\033[38;5;208m'
MAGENTA = '\033[38;5;201m'
WHITE = '\033[38;5;255m'

# Backgrounds
BG_DARK = '\033[48;5;234m'
BG_BEIGE = '\033[48;5;230m'

def clear_screen():
    print('\033[2J\033[H', end='')

def hide_cursor():
    print('\033[?25l', end='')

def show_cursor():
    print('\033[?25h', end='')

def move_cursor(y, x):
    print(f'\033[{y};{x}H', end='')

def typing_effect(text, color=WHITE, delay=0.03, newline=True):
    for char in text:
        print(f'{color}{char}{RESET}', end='', flush=True)
        time.sleep(delay + random.uniform(-0.01, 0.015))
    if newline:
        print()

def glitch_text(text, color=RED, intensity=3):
    glitch_chars = '!@#$%^&*()_+-=[]{}|;:,.<>?/~`'
    result = ''
    for char in text:
        if random.random() < 0.02 * intensity:
            result += f'{RED}{random.choice(glitch_chars)}{RESET}'
        else:
            result += f'{color}{char}{RESET}'
    return result

def draw_box(width, height, title="", color=CYAN):
    top = f'{color}╔{"═" * (width - 2)}╗{RESET}'
    bottom = f'{color}╚{"═" * (width - 2)}╝{RESET}'
    middle = f'{color}║{" " * (width - 2)}║{RESET}'
    
    lines = [top]
    if title:
        title_line = f'{color}║{RESET} {BOLD}{title}{RESET} {" " * (width - 4 - len(title))}{color}║{RESET}'
        lines.append(title_line)
        lines.append(f'{color}╠{"═" * (width - 2)}╣{RESET}')
    for _ in range(height - (3 if title else 2)):
        lines.append(middle)
    lines.append(bottom)
    return '\n'.join(lines)

def animate_woody_face(frames=8):
    faces = [
        f"""{BEIGE}
    ┌─────────┐
    │  {DARK_GRAY}•{BEIGE}   {DARK_GRAY}•{BEIGE}  │
    │    {GRAY}┌─┐{BEIGE}    │
    │    {GRAY}└─┘{BEIGE}    │
    └─────────┘{RESET}""",
        f"""{BEIGE}
    ┌─────────┐
    │  {DARK_GRAY}◉{BEIGE}   {DARK_GRAY}◉{BEIGE}  │
    │    {GRAY}┌─┐{BEIGE}    │
    │    {GRAY}└─┘{BEIGE}    │
    └─────────┘{RESET}""",
        f"""{BEIGE}
    ┌─────────┐
    │  {RED}●{BEIGE}   {RED}●{BEIGE}  │
    │  {PINK}┌───┐{BEIGE}  │
    │  {PINK}└───┘{BEIGE}  │
    └─────────┘{RESET}""",
        f"""{BEIGE}
    ┌─────────┐
    │  {DARK_GRAY}•{BEIGE}   {DARK_GRAY}•{BEIGE}  │
    │    {GRAY}╮ ╭{BEIGE}    │
    │    {GRAY}╰─╯{BEIGE}    │
    └─────────┘{RESET}""",
        f"""{BEIGE}
    ┌─────────┐
    │  {DARK_GRAY}•{BEIGE}   {DARK_GRAY}•{BEIGE}  │
    │   {GRAY}╭───╮{BEIGE}   │
    │   {GRAY}╰───╯{BEIGE}   │
    └─────────┘{RESET}""",
    ]
    for _ in range(frames):
        for face in faces:
            clear_screen()
            print(face)
            time.sleep(0.15)

def neurotic_loader():
    thoughts = [
        "Analyzing mortality...",
        "Checking if I left the stove on...",
        "Wondering if that mole is cancerous...",
        "Replaying conversation from 1997...",
        "Calculating probability of meaning...",
        "Considering therapy for my therapist...",
        "Questioning the nature of reality...",
        "Worrying about worrying...",
    ]
    spinner = '⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏'
    for i, thought in enumerate(thoughts):
        for _ in range(15):
            idx = _ % len(spinner)
            print(f'\r{BLUE}{spinner[idx]}{RESET} {GRAY}{thought}{RESET}', end='', flush=True)
            time.sleep(0.05)
    print('\r' + ' ' * 60 + '\r', end='')

def main():
    hide_cursor()
    try:
        clear_screen()
        
        # Opening neurotic animation
        print(f'{BOLD}{MAGENTA}')
        print("     ██╗    ██╗██╗███╗   ██╗███████╗██████╗ ")
        print("     ██║    ██║██║████╗  ██║██╔════╝██╔══██╗")
        print("     ██║ █╗ ██║██║██╔██╗ ██║█████╗  ██████╔╝")
        print("     ██║███╗██║██║██║╚██╗██║██╔══╝  ██╔══██╗")
        print("     ╚███╔███╔╝██║██║ ╚████║███████╗██║  ██║")
        print("      ╚══╝╚══╝ ╚═╝╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝")
        print(f'{RESET}')
        print(f'{GRAY}     A Neurotic Philosophy Generator v1.0{RESET}\n')
        
        time.sleep(1)
        
        # Woody face animation
        animate_woody_face(4)
        
        clear_screen()
        print(f'{YELLOW}Initializing existential dread...{RESET}\n')
        neurotic_loader()
        
        time.sleep(0.5)
        clear_screen()
        
        # The quote - original Woody Allen style
        quote = "I tried to find the meaning of life, but the universe sent it to my spam folder and I accidentally deleted it while looking for coupons."
        
        # Draw decorative box
        box_width = 78
        box_lines = 9
        
        print(f'{BG_DARK}', end='')
        print(draw_box(box_width, box_lines, " WOODY ALLEN'S DAILY AFFIRMATION ", MAGENTA))
        print(f'{RESET}')
        
        # Move cursor inside box
        move_cursor(3, 4)
        
        # Print quote with typing effect, centered-ish
        quote_lines = [
            "I tried to find the meaning of life,",
            "but the universe sent it to my spam",
            "folder and I accidentally deleted it",
            "while looking for coupons."
        ]
        
        for i, line in enumerate(quote_lines):
            move_cursor(4 + i, 5)
            # Random color variations for neurotic effect
            colors = [WHITE, BEIGE, CYAN, YELLOW, GREEN]
            typing_effect(line, color=random.choice(colors), delay=0.025, newline=False)
            time.sleep(0.3)
        
        # Add signature
        move_cursor(8, 5)
        typing_effect("— Woody Allen (probably, maybe, who knows?)", color=GRAY, delay=0.02)
        
        # Bottom decoration
        move_cursor(11, 2)
        print(f'{MAGENTA}═' * 74 + f'{RESET}')
        move_cursor(12, 2)
        print(f'{DIM}{GRAY}  Existential crisis provided free of charge. Side effects may include:{RESET}')
        move_cursor(13, 2)
        print(f'{DIM}{GRAY}  insomnia, hypochondria, and sudden urge to move to Manhattan.{RESET}')
        move_cursor(14, 2)
        print(f'{MAGENTA}═' * 74 + f'{RESET}')
        
        # Final neurotic touch - blinking cursor of doom
        move_cursor(16, 2)
        for _ in range(10):
            print(f'{BLINK}{RED}▮{RESET} ', end='', flush=True)
            time.sleep(0.1)
            print(f'\b\b{GRAY}▮{RESET} ', end='', flush=True)
            time.sleep(0.1)
        print()
        
        move_cursor(18, 2)
        print(f'{ITALIC}{DARK_GRAY}Press Enter to continue spiraling...{RESET}')
        input()
        
    finally:
        show_cursor()
        clear_screen()
        print(f'{BOLD}{CYAN}')
        print("    Thanks for the neurosis! Remember:")
        print(f'{RESET}')
        typing_effect('"The universe is indifferent. So order the dessert."', color=YELLOW, delay=0.02)
        print(f'\n{GRAY}— Your Inner Woody{RESET}\n')

if __name__ == '__main__':
    main()