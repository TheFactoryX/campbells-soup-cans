"""
Campbell's Soup Can #5330
Produced: 2026-12-19 02:12:47
Worker: MiniMax: MiniMax M2.5 (minimax/minimax-m2.5)
Employment: Paid
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
"""
Woody Allen Style Philosophical Quote Generator
A neurotic, self-deprecating, existential masterpiece in terminal form.
"""

import sys
import time
import os

# ANSI Color Codes
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    ITALIC = '\033[3m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'
    BLINK = '\033[5m'

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def slow_print(text, delay=0.05):
    """Print text character by character for dramatic effect"""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def print_boxed_text(text, color=Colors.CYAN):
    """Print text inside a fancy ASCII box"""
    lines = text.split('\n')
    max_len = max(len(line) for line in lines)
    
    print(color + "┌" + "─" * (max_len + 2) + "┐" + Colors.RESET)
    for line in lines:
        padding = max_len - len(line)
        print(color + "│ " + Colors.RESET + line + " " * padding + color + " │" + Colors.RESET)
    print(color + "└" + "─" * (max_len + 2) + "┘" + Colors.RESET)

def woody_allen_quote():
    """The one and only Woody Allen style philosophical quote"""
    
    quote = """I'm not afraid of death;
I just don't want to be there when it happens.
Actually, I'm terrified of both:
being there AND not being there.
I guess you could say I'm an existential hypochondriac."""

    return quote

def animate_loading():
    """Animate a nervous loading indicator"""
    frames = ["◐", "◑", "◒", "◓", "◔", "◕"]
    for _ in range(15):
        for frame in frames:
            sys.stdout.write(f"\r{Colors.YELLOW}{Colors.BLINK}Thinking... {frame}{Colors.RESET}")
            sys.stdout.flush()
            time.sleep(0.08)
    sys.stdout.write("\r" + " " * 20 + "\r")
    sys.stdout.flush()

def print_ascii_art():
    """Print some Woody Allen themed ASCII art"""
    art = f"""
    {Colors.MAGENTA}
        ▄████▄     ▒█████    ██████  ███▄ ▄███▓ ██▓ ▄████▄ 
       ▒██▀ ▀█    ▒██▒  ██▒▒██    ▒ ▓██▄▄▄███▓▓██▒▒██▀ ▀█ 
       ▒▓█    ▄   ▒██░  ██▒░ ▓██▄   ▓██▀▀█▄  ▒▀▀▀▀▒▓█    ▄ 
       ▒▓▓▄ ▄██▒  ▒██   ██░  ▒   ██▒▓██▄▄▄▄██▒▒    ░▓▓▄ ▄██▒
       ▒ ▓███▀ ░  ░ ████▓▒▒▒██████▒██▒▓███▀ ░▒    ░ ▓███▀ ░
       ░ ░▒ ▒  ░  ░ ▒░▒░▒░ ▒ ▒▓▒ ▒ ░▒░▒   ░▒    ░ ░▒ ▒  ░
         ░  ▒     ░ ▒ ▒░ ░ ░ ░▒  ░ ░ ░    ░           ░  ░
                    ░ ░    ░  ░  ░          ░        ░  ░
            ░           ░                          ░         
    {Colors.RESET}
    """
    print(art)

def main():
    clear_screen()
    
    # Header
    print(Colors.BOLD + Colors.CYAN + "\n" + "═" * 60 + Colors.RESET)
    print(Colors.BOLD + Colors.YELLOW + "🎬 WOODY ALLEN'S DAILY EXISTENTIAL CRISIS 🎬".center(60) + Colors.RESET)
    print(Colors.BOLD + Colors.CYAN + "═" * 60 + Colors.RESET)
    
    # ASCII Art
    print_ascii_art()
    
    # Loading animation (because Woody Allen is ALWAYS anxious)
    print(Colors.ITALIC + Colors.WHITE + "\n\"I'm having a crisis... but at least it's an artistic one.\"\n" + Colors.RESET)
    animate_loading()
    
    # The Quote
    print(Colors.BOLD + Colors.RED + "\n┌" + "─" * 58 + "┐" + Colors.RESET)
    
    quote_text = woody_allen_quote()
    words = quote_text.split()
    
    # Type out the quote word by word with color changes
    colors_list = [Colors.GREEN, Colors.YELLOW, Colors.CYAN, Colors.MAGENTA, Colors.WHITE]
    color_idx = 0
    
    print(Colors.BOLD + Colors.RED + "│" + Colors.RESET, end="")
    
    for i, word in enumerate(words):
        current_color = colors_list[color_idx % len(colors_list)]
        sys.stdout.write(current_color + word + Colors.RESET + " ")
        sys.stdout.flush()
        time.sleep(0.08)
        
        # Add newline after certain words for dramatic effect
        if word.endswith('.') and i < len(words) - 1:
            print(Colors.BOLD + Colors.RED + "│" + Colors.RESET)
            print(Colors.BOLD + Colors.RED + "│" + Colors.RESET, end="")
        
        color_idx += 1
        
    print(" " * 45 + Colors.BOLD + Colors.RED + "│" + Colors.RESET)
    print(Colors.BOLD + Colors.RED + "└" + "─" * 58 + "┘" + Colors.RESET)
    
    # Attribution with animation
    print()
    for char in "— Woody Allen (probably)":
        sys.stdout.write(Colors.ITALIC + Colors.BLUE + char + Colors.RESET)
        sys.stdout.flush()
        time.sleep(0.05)
    print()
    
    # Footer
    print(Colors.BOLD + Colors.CYAN + "\n" + "═" * 60 + Colors.RESET)
    print((Colors.GREEN + "💡 " + Colors.RESET + Colors.ITALIC + "Remember: Life is full of misery, loneliness, and suffering..." + Colors.RESET).center(60))
    print((Colors.GREEN + "   ...but at least we have great movies about it!" + Colors.RESET + " 💡").center(60))
    print(Colors.BOLD + Colors.CYAN + "═" * 60 + Colors.RESET + "\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}\nInterrupted! But then again, so is life.{Colors.RESET}")