"""
Campbell's Soup Can #5376
Produced: 2026-12-30 22:05:51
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

# ANSI escape codes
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

WOODY_QUOTE = (
    "I took a speed-reading course and read War and Peace in twenty minutes. "
    "It involves Russia."
)

WOODY_GLASSES = r"""
     .--.       .--.
    /    \     /    \
   |  __  |   |  __  |
   | |  | |   | |  | |
   | |__| |   | |__| |
    \____/     \____/
"""

WOODY_FACE = r"""
         .--.       .--.
        /    \     /    \
       |  @@  |   |  @@  |
       |      |   |      |
       |  \/  |   |  \/  |
        \____/     \____/
             |
        .----+----.
       /           \
      |  _       _  |
      | | |     | | |
      | |_|     |_| |
       \           /
        '---------'
"""

def clear_screen():
    print('\033[2J\033[H', end='')

def hide_cursor():
    print('\033[?25l', end='')

def show_cursor():
    print('\033[?25h', end='')

def typewriter(text, color=WHITE, delay=0.03, end='\n'):
    for char in text:
        print(f"{color}{char}{RESET}", end='', flush=True)
        time.sleep(delay)
    print(end, end='', flush=True)

def typewriter_line(text, color=WHITE, delay=0.02):
    for char in text:
        print(f"{color}{char}{RESET}", end='', flush=True)
        time.sleep(delay)
    print()

def rainbow_text(text):
    colors = [RED, YELLOW, GREEN, CYAN, BLUE, MAGENTA]
    result = ""
    for i, char in enumerate(text):
        result += f"{colors[i % len(colors)]}{char}"
    return result + RESET

def pulse_text(text, color=CYAN, times=3):
    for _ in range(times):
        print(f"\r{color}{BOLD}{text}{RESET}", end='', flush=True)
        time.sleep(0.3)
        print(f"\r{DIM}{text}{RESET}", end='', flush=True)
        time.sleep(0.3)
    print(f"\r{color}{BOLD}{text}{RESET}")

def draw_box(lines, width=70, border_color=CYAN, title="", title_color=YELLOW):
    top = f"{border_color}╔{'═' * (width - 2)}╗{RESET}"
    bottom = f"{border_color}╚{'═' * (width - 2)}╝{RESET}"
    
    print(top)
    if title:
        title_line = f" {title} "
        padding = (width - 2 - len(title_line)) // 2
        print(f"{border_color}║{RESET}{' ' * padding}{title_color}{BOLD}{title_line}{RESET}{' ' * (width - 2 - padding - len(title_line))}{border_color}║{RESET}")
        print(f"{border_color}╠{'═' * (width - 2)}╣{RESET}")
    
    for line in lines:
        visible_len = len(line)
        # Count ANSI codes roughly
        padding = width - 2 - visible_len
        if padding < 0:
            padding = 0
        print(f"{border_color}║{RESET} {line}{' ' * padding} {border_color}║{RESET}")
    
    print(bottom)

def animate_glasses():
    frames = [
        r"""
     .--.       .--.
    /    \     /    \
   |      |   |      |
   |      |   |      |
   |      |   |      |
    \____/     \____/
""",
        r"""
     .--.       .--.
    /    \     /    \
   |  __  |   |  __  |
   | |  | |   | |  | |
   | |__| |   | |__| |
    \____/     \____/
""",
        r"""
     .--.       .--.
    /    \     /    \
   |  @@  |   |  @@  |
   |      |   |      |
   |  \/  |   |  \/  |
    \____/     \____/
""",
    ]
    for _ in range(2):
        for frame in frames:
            print('\033[2J\033[H', end='')
            print(f"{CYAN}{frame}{RESET}")
            time.sleep(0.4)

def main():
    hide_cursor()
    try:
        clear_screen()
        
        # Animated glasses entrance
        animate_glasses()
        
        clear_screen()
        
        # Draw Woody's face with glasses
        print(f"{CYAN}{WOODY_FACE}{RESET}")
        time.sleep(0.5)
        
        # Title animation
        print()
        typewriter("  🧠  A WOODY ALLEN MOMENT  🧠", YELLOW, 0.05)
        print()
        
        # Neurotic buildup
        neurotic_thoughts = [
            "Wait, is that quote too derivative?",
            "My analyst says I have a preoccupation with mortality.",
            "Also with my mother. And death. And my mother's death.",
            "Should I have ordered the salad instead?",
            "Why did I say 'War and Peace'? Too pretentious?",
            "Everyone knows I only read the Cliff Notes.",
            "And even then, I skimmed the Cliff Notes.",
        ]
        
        for thought in neurotic_thoughts:
            print(f"  {BRIGHT_BLACK}{ITALIC}{thought}{RESET}")
            time.sleep(0.4)
        
        print()
        time.sleep(0.3)
        
        # Dramatic pause
        print(f"  {YELLOW}{BOLD}▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓{RESET}")
        time.sleep(0.5)
        
        # The quote in a nice box
        quote_lines = [
            f"{WHITE}\"I took a speed-reading course{RESET}",
            f"{WHITE} and read War and Peace in{RESET}",
            f"{WHITE} twenty minutes. It involves{RESET}",
            f"{WHITE} Russia.\"{RESET}",
        ]
        
        draw_box(quote_lines, width=68, border_color=MAGENTA, title=" THE QUOTE ", title_color=YELLOW)
        
        print()
        
        # Punchline reaction
        reactions = [
            f"{GREEN}✓{RESET} Technically accurate.",
            f"{CYAN}✓{RESET} Existentially devastating.",
            f"{YELLOW}✓{RESET} My therapist will have a field day.",
            f"{RED}✓{RESET} I should fire my speed-reading instructor.",
        ]
        
        for reaction in reactions:
            typewriter(f"  {reaction}", WHITE, 0.02)
            time.sleep(0.2)
        
        print()
        time.sleep(0.3)
        
        # Final neurotic sign-off
        signoff = "— Woody Allen (probably, I didn't ask his permission, don't sue me)"
        typewriter(f"  {DIM}{ITALIC}{signoff}{RESET}", BRIGHT_BLACK, 0.02)
        print()
        print()
        
        # Final blink
        pulse_text("  Existence is absurd. Have a bagel.  ", CYAN, 2)
        print()
        print()
        
    finally:
        show_cursor()

if __name__ == "__main__":
    main()