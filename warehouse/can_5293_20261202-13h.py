"""
Campbell's Soup Can #5293
Produced: 2026-12-02 13:53:08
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
import random

# ┌─────────────────────────────────────────────────────────────┐
# │  WOODY ALLEN QUOTE GENERATOR - Neurotic Edition™           │
# └─────────────────────────────────────────────────────────────┘

# ANSI Color Palette - for when you're feeling chromatically anxious
class C:
    R = '\033[0m'      # Reset (like therapy, but faster)
    B = '\033[1m'      # Bold (for emphasis during panic attacks)
    D = '\033[2m'      # Dim (for mumbling to yourself)
    I = '\033[3m'      # Italic (internal monologue)
    U = '\033[4m'      # Underline (important neuroses)
    
    # Foreground colors - each representing a different phobia
    BLACK = '\033[30m'
    RED = '\033[31m'       # Fear of commitment
    GREEN = '\033[32m'     # Hypochondria
    YELLOW = '\033[33m'    # Existential dread
    BLUE = '\033[34m'      # Melancholy
    MAGENTA = '\033[35m'   # Neurotic romance
    CYAN = '\033[36m'      # Intellectual superiority complex
    WHITE = '\033[37m'
    
    # Bright variants - for when the anxiety spikes
    BRED = '\033[91m'
    BGREEN = '\033[92m'
    BYELLOW = '\033[93m'
    BBLUE = '\033[94m'
    BMAGENTA = '\033[95m'
    BCYAN = '\033[96m'
    BWHITE = '\033[97m'
    
    # Backgrounds - because sometimes you need a safety blanket
    BG_BLACK = '\033[40m'
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'
    BG_MAGENTA = '\033[45m'
    BG_CYAN = '\033[46m'
    BG_WHITE = '\033[47m'

# The Quote - hand-crafted with artisanal neuroses
WOODY_QUOTE = (
    "I took a speed-reading course and read 'War and Peace' in twenty minutes. "
    "It involves Russia. And peace. Mostly Russia."
)

# Alternative quotes for the commitment-phobic
QUOTE_POOL = [
    "I took a speed-reading course and read 'War and Peace' in twenty minutes. "
    "It involves Russia. And peace. Mostly Russia.",
    
    "My therapist says I have a preoccupation with death. "
    "Which is ridiculous — I'm preoccupied with *not* dying. There's a difference.",
    
    "I don't believe in an afterlife, but I'm bringing a change of underwear "
    "just in case. And a light sweater. It gets drafty in the void.",
    
    "The universe is indifferent to our suffering. "
    "Which is fine — I'm indifferent to the universe's suffering. We have an arrangement.",
    
    "I'm not afraid of heights. I'm afraid of widths. "
    "And depths. And the concept of spatial dimensions in general.",
    
    "Life is divided into the horrible and the miserable. "
    "The horrible are terminal cases. The miserable is everyone else. "
    "I'm miserable. You're welcome.",
    
    "I tried to commit suicide by inhaling next to an Armenian. "
    "Wait, wrong joke. That's from *Annie Hall*. I *am* the joke.",
    
    "If only God would give me a sign — like a large deposit in my name "
    "at a Swiss bank. Or a note saying 'You're okay, but floss more.'"
]

def clear_screen():
    """Clear the terminal — like repression, but for pixels."""
    print('\033[2J\033[H', end='')

def hide_cursor():
    print('\033[?25l', end='')

def show_cursor():
    print('\033[?25h', end='')

def move_cursor(y, x):
    print(f'\033[{y};{x}H', end='')

def typing_effect(text, x, y, color=C.WHITE, delay_range=(0.02, 0.08), 
                  glitch_chance=0.03, glitch_color=C.RED):
    """Type text character by character with occasional 'freudian slip' glitches."""
    hide_cursor()
    move_cursor(y, x)
    sys.stdout.flush()
    
    for i, char in enumerate(text):
        # Occasional glitch - the subconscious leaking through
        if random.random() < glitch_chance and char.isalpha():
            glitch_char = random.choice('!?@#$%&*')
            print(f'{glitch_color}{glitch_char}{C.R}', end='', flush=True)
            time.sleep(0.05)
            print('\b \b', end='', flush=True)
        
        print(f'{color}{char}{C.R}', end='', flush=True)
        sys.stdout.flush()
        time.sleep(random.uniform(*delay_range))
    
    show_cursor()

def draw_neurotic_box(width, height, y, x, title="", color=C.CYAN):
    """Draw a box with trembling corners — it has commitment issues."""
    # Top border
    move_cursor(y, x)
    print(f'{color}┌{"─" * (width - 2)}┐{C.R}')
    
    # Title if provided
    if title:
        move_cursor(y, x + 2)
        print(f'{C.B}{C.YELLOW} {title} {C.R}{color}', end='')
    
    # Side borders
    for i in range(1, height - 1):
        move_cursor(y + i, x)
        print(f'{color}│{C.R}')
        move_cursor(y + i, x + width - 1)
        print(f'{color}│{C.R}')
    
    # Bottom border
    move_cursor(y + height - 1, x)
    print(f'{color}└{"─" * (width - 2)}┘{C.R}')

def draw_woody_silhouette(y, x, color=C.YELLOW):
    """A minimalist Woody - glasses, nervous posture, existential tilt."""
    silhouette = [
        f"{color}    ╭─╮   ╭─╮    {C.R}",
        f"{color}   │ ● │ │ ● │   {C.R}",
        f"{color}   ╰─┬─╯ ╰─┬─╯   {C.R}",
        f"{color}     │     │      {C.R}",
        f"{color}    ╭┴─────┴╮    {C.R}",
        f"{color}    │  ┌─┐  │    {C.R}",
        f"{color}    │  │ │  │    {C.R}",
        f"{color}    ╰──┘ └──╯    {C.R}",
    ]
    for i, line in enumerate(silhouette):
        move_cursor(y + i, x)
        print(line)

def draw_floating_anxieties(y, x, width, count=8):
    """Little floating worry bubbles — because anxiety is always present."""
    worries = [
        "☠", "💀", "😰", "😨", "😱", "🤯", "💭", "⚡",
        "🌀", "🕳", "📉", "😵", "🥴", "🫠", "💸", "🏥"
    ]
    for _ in range(count):
        wx = x + random.randint(2, width - 3)
        wy = y + random.randint(1, 3)
        move_cursor(wy, wx)
        print(f'{C.RED}{random.choice(worries)}{C.R}')

def pulse_text(text, y, x, color=C.BYELLOW, cycles=3):
    """Make text breathe — like a panic attack, but aesthetic."""
    for _ in range(cycles):
        # Bright
        move_cursor(y, x)
        print(f'{C.B}{color}{text}{C.R}')
        sys.stdout.flush()
        time.sleep(0.4)
        # Dim
        move_cursor(y, x)
        print(f'{C.D}{color}{text}{C.R}')
        sys.stdout.flush()
        time.sleep(0.4)
    # Final bright
    move_cursor(y, x)
    print(f'{C.B}{color}{text}{C.R}')

def scroll_credits(start_y, width):
    """Fake credits — because life is a movie you didn't audition for."""
    credits = [
        ("Starring", "Your Neuroses"),
        ("Directed by", "Childhood Trauma"),
        ("Written by", "3am Overthinking"),
        ("Cinematography", "Tunnel Vision"),
        ("Music by", "Internal Screaming"),
        ("Edited by", "Repression & Denial"),
        ("Produced by", "The Universe (Uncredited)"),
        ("", ""),
        ("Special Thanks", "Therapy Copays"),
        ("", ""),
        ("No egos were harmed", "in the making of this quote"),
        ("(They were already fragile)", ""),
    ]
    
    for i, (role, name) in enumerate(credits):
        if i + start_y > 40:
            break
        move_cursor(i + start_y, width // 2 - 20)
        if role:
            print(f'{C.D}{C.CYAN}{role:>20}{C.R} {C.I}{C.WHITE}{name}{C.R}')
        else:
            print()
        time.sleep(0.15)

def main():
    clear_screen()
    
    # Terminal dimensions (assume decent size)
    term_width = 80
    term_height = 35
    
    # Choose a quote (or use the main one)
    quote = WOODY_QUOTE  # Could random.choice(QUOTE_POOL) for variety
    
    # ===== OPENING SEQUENCE =====
    # Draw the main quote box
    box_y, box_x = 4, 5
    box_width = 70
    box_height = 10
    
    draw_neurotic_box(box_width, box_height, box_y, box_x, 
                      " TODAY'S NEUROTIC INSIGHT ", C.MAGENTA)
    
    # Draw Woody silhouette on the right
    draw_woody_silhouette(box_y + 1, box_x + box_width + 2, C.YELLOW)
    
    # Floating anxieties around the box
    draw_floating_anxieties(box_y, box_x, box_width, 12)
    
    # Type the quote inside the box
    quote_lines = []
    words = quote.split(' ')
    line = ""
    max_line_width = box_width - 6
    
    for word in words:
        if len(line) + len(word) + 1 <= max_line_width:
            line += (" " if line else "") + word
        else:
            quote_lines.append(line)
            line = word
    if line:
        quote_lines.append(line)
    
    # Type each line
    for i, line in enumerate(quote_lines):
        typing_effect(line, box_x + 3, box_y + 2 + i, C.WHITE, 
                      delay_range=(0.015, 0.05), glitch_chance=0.02)
        time.sleep(0.15)
    
    # ===== REACTION PHASE =====
    time.sleep(0.5)
    
    # Woody's reaction - a nervous nod
    reaction_y = box_y + box_height + 2
    reactions = [
        f"{C.I}{C.CYAN}* adjusts glasses nervously *{C.R}",
        f"{C.I}{C.CYAN}* checks pulse *{C.R}",
        f"{C.I}{C.CYAN}* wonders if that was too honest *{C.R}",
        f"{C.I}{C.CYAN}* considers moving to a cabin in Vermont *{C.R}",
    ]
    
    for reaction in reactions:
        typing_effect(reaction, box_x + 3, reaction_y, C.CYAN, 
                      delay_range=(0.02, 0.04), glitch_chance=0.0)
        time.sleep(0.4)
        # Clear line
        move_cursor(reaction_y, box_x + 3)
        print(' ' * 60)
    
    # ===== EXISTENTIAL FOOTER =====
    footer_y = reaction_y + 2
    
    # Draw a divider
    move_cursor(footer_y, box_x)
    print(f'{C.D}{C.BLUE}{"═" * box_width}{C.R}')
    
    # Philosophical footer
    footer_lines = [
        f"{C.D}{C.WHITE}— As seen in the mirror at 3:47 AM, rehearsing conversations from 2003 —{C.R}",
        f"{C.D}{C.MAGENTA}Quote generated by: Neuroticism v4.2 | Anxiety Engine™ | Guilt Renderer 9000{C.R}",
        f"{C.D}{C.YELLOW}Side effects may include: overthinking, sudden urge to call your mother, {C.R}",
        f"{C.D}{C.YELLOW}              checking the stove 14 times, and existential vertigo{C.R}",
    ]
    
    for i, line in enumerate(footer_lines):
        move_cursor(footer_y + 1 + i, box_x + 2)
        print(line)
    
    # ===== PULSING QUOTE ATTRIBUTION =====
    attrib_y = footer_y + 6
    pulse_text("— Woody Allen (probably, maybe, who's to say?)", attrib_y, box_x + 5, C.BMAGENTA, 2)
    
    # ===== FAKE CREDITS SCROLL =====
    time.sleep(1)
    scroll_credits(attrib_y + 3, box_width)
    
    # ===== FINAL MESSAGE =====
    final_y = 32
    move_cursor(final_y, box_x)
    print(f'{C.B}{C.GREEN}Press Ctrl+C to continue spiraling...{C.R}')
    move_cursor(final_y + 1, box_x)
    print(f'{C.D}{C.WHITE}(or close this window — the void understands){C.R}')
    
    show_cursor()
    
    # Keep alive for a moment
    try:
        time.sleep(3)
    except KeyboardInterrupt:
        pass
    
    clear_screen()
    print(f'{C.B}{C.YELLOW}')
    print("    ╭────────────────────────────────────────╮")
    print("    │  The quote has been delivered.         │")
    print("    │  Your anxiety has been validated.      │")
    print("    │  Please remember to breathe.           │")
    print("    │  (In. Out. In. Out. Not *that* fast.)  │")
    print("    ╰────────────────────────────────────────╯")
    print(f'{C.R}')

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        show_cursor()
        clear_screen()
        print(f"\n{C.YELLOW}Interrupted. The neuroses will wait.{C.R}\n")
    except Exception as e:
        show_cursor()
        print(f"\n{C.RED}An error occurred — much like life itself: {e}{C.R}\n")