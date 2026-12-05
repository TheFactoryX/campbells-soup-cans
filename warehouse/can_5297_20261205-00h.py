"""
Campbell's Soup Can #5297
Produced: 2026-12-05 00:58:52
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

# Woody Allen's color palette: neurotic beige, anxiety blue, existential gray, panic red
C = {
    'reset': '\033[0m',
    'bold': '\033[1m',
    'dim': '\033[2m',
    'italic': '\033[3m',
    'underline': '\033[4m',
    'blink': '\033[5m',
    'reverse': '\033[7m',
    'beige': '\033[38;5;223m',
    'anxiety_blue': '\033[38;5;67m',
    'existential_gray': '\033[38;5;244m',
    'panic_red': '\033[38;5;196m',
    'therapist_green': '\033[38;5;107m',
    'freud_gold': '\033[38;5;220m',
    'bg_dark': '\033[48;5;234m',
    'bg_beige': '\033[48;5;230m',
}

QUOTE = (
    "I told my therapist I have a fear of commitment.\n"
    "She said, 'That'll be $200.' I said, 'Can I pay in installments?'\n"
    "She said, 'That defeats the purpose.' I said, 'So does my marriage.'\n"
    "She said, 'You're not married.' I said, 'Exactly. Commitment issues.'"
)

FRAME_TOP = "╔" + "═" * 68 + "╗"
FRAME_BOT = "╚" + "═" * 68 + "╝"
FRAME_SIDE = "║"

def clear_screen():
    print('\033[2J\033[H', end='')

def move_cursor(y, x):
    print(f'\033[{y};{x}H', end='')

def hide_cursor():
    print('\033[?25l', end='')

def show_cursor():
    print('\033[?25h', end='')

def typewriter(text, color=C['beige'], delay=0.015, newline_delay=0.4):
    for char in text:
        if char == '\n':
            print()
            time.sleep(newline_delay)
        else:
            print(f"{color}{char}{C['reset']}", end='', flush=True)
            time.sleep(delay + random.uniform(-0.005, 0.008))
    print()

def neurotic_breathing(frames=8):
    """Animate a little neurotic breathing box"""
    breaths = ["inhale...", "hold...", "exhale...", "panic..."]
    colors = [C['anxiety_blue'], C['freud_gold'], C['therapist_green'], C['panic_red']]
    for i in range(frames):
        breath = breaths[i % 4]
        color = colors[i % 4]
        print(f"\r{C['dim']}[ {color}{breath:<10}{C['dim']} ]{C['reset']}", end='', flush=True)
        time.sleep(0.6)
    print("\r" + " " * 30 + "\r", end='')

def draw_frame(lines, width=68):
    print(f"{C['existential_gray']}{FRAME_TOP}{C['reset']}")
    for line in lines:
        visible_len = len(line)
        padding = width - visible_len
        left_pad = padding // 2
        right_pad = padding - left_pad
        print(f"{C['existential_gray']}{FRAME_SIDE}{C['reset']}" + " " * left_pad + line + " " * right_pad + f"{C['existential_gray']}{FRAME_SIDE}{C['reset']}")
    print(f"{C['existential_gray']}{FRAME_BOT}{C['reset']}")

def woody_intro():
    intro_lines = [
        f"{C['italic']}{C['anxiety_blue']}*adjusts glasses nervously*{C['reset']}",
        f"{C['dim']}My analyst says I have a preoccupation with mortality.{C['reset']}",
        f"{C['dim']}I told him, 'Doc, at my age, mortality isn't a preoccupation.{C['reset']}",
        f"{C['dim']}It's a {C['bold']}{C['panic_red']}roommate{C['reset']}{C['dim']}.'{C['reset']}",
        "",
        f"{C['freud_gold']}⋱ ⋰ ⋱ ⋰ ⋱ ⋰ ⋱ ⋰ ⋱ ⋰ ⋱ ⋰ ⋱ ⋰ ⋱ ⋰ ⋱ ⋰ ⋱ ⋰ ⋱ ⋰ ⋱{C['reset']}",
    ]
    for line in intro_lines:
        print(f"  {line}")
        time.sleep(0.35)
    print()

def main():
    hide_cursor()
    clear_screen()
    
    # Neurotic breathing exercise
    print(f"{C['bg_dark']}{C['bold']}{' ' * 80}{C['reset']}")
    move_cursor(1, 1)
    print(f"{C['bold']}{C['freud_gold']}  🛋  WOODY ALLEN'S THERAPY SESSION #847  🛋{C['reset']}")
    print()
    
    woody_intro()
    
    # The quote with typewriter effect inside a frame
    print(f"  {C['dim']}Session transcript:{C['reset']}")
    print()
    
    quote_lines = QUOTE.split('\n')
    # Build the visual lines with inline colors preserved
    visual_lines = []
    for line in quote_lines:
        visual_lines.append(line)
    
    draw_frame(visual_lines)
    
    print()
    print(f"  {C['italic']}{C['anxiety_blue']}*twitches*{C['reset']} {C['dim']}Anyway... where was I? Oh right. The void.{C['reset']}")
    print()
    
    # Final neurotic touch
    neurotic_breathing(6)
    
    # Parting thought
    print(f"\n  {C['freud_gold']}{C['italic']}\"The only thing standing between me and enlightenment is... me.\n  Also my HMO doesn't cover enlightenment.\"{C['reset']}")
    print()
    print(f"  {C['existential_gray']}═══════════════════════════════════════════════════════════════{C['reset']}")
    print(f"  {C['dim']}Session ended. Please leave payment on the nightstand.{C['reset']}")
    print(f"  {C['dim']}(Cash only. My analyst doesn't trust Venmo. \"It's too... committed.\"){C['reset']}")
    
    show_cursor()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        show_cursor()
        print(f"\n{C['panic_red']}*runs out of room screaming*{C['reset']}")
        sys.exit(0)