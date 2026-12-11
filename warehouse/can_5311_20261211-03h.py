"""
Campbell's Soup Can #5311
Produced: 2026-12-11 03:29:24
Worker: Free Models Router (openrouter/free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ❌ (broken)

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
"""
Woody Allen Quote Generator - Neurotic Wisdom Edition
A visually entertaining single-file Python experience
"""

import sys
import time
import random

# ┌─────────────────────────────────────────────────────────────────┐
# │  ANSI COLOR PALETTE - Because life needs more saturation       │
# └─────────────────────────────────────────────────────────────────┘
class C:
    R = '\033[0m'          # Reset (therapy)
    B = '\033[1m'          # Bold (assertive)
    D = '\033[2m'          # Dim (depressed)
    I = '\033[3m'          # Italic (introspective)
    U = '\033[4m'          # Underline (underlying issues)
    
    # Foreground - emotional spectrum
    RED = '\033[91m'       # Anxiety
    GREEN = '\033[92m'     # Fleeting optimism
    YELLOW = '\033[93m'    # Neurosis
    BLUE = '\033[94m'      # Melancholy
    MAGENTA = '\033[95m'   # Existential crisis
    CYAN = '\033[96m'      # Intellectual detachment
    WHITE = '\033[97m'     # Blank mind
    GRAY = '\033[90m'      # Resignation
    
    # Bright backgrounds - for dramatic emphasis
    BG_RED = '\033[101m'
    BG_BLACK = '\033[40m'
    BG_BLUE = '\033[44m'

# ┌─────────────────────────────────────────────────────────────────┐
# │  ASCII ART - Visual representation of inner turmoil            │
# └─────────────────────────────────────────────────────────────────┘
WOODY_FACE = r"""
        {C.YELLOW}┌─────────────────┐{C.R}
        │  {C.B}{C.RED}◉{C.R}       {C.B}{C.RED}◉{C.R}   │  ← Eyes that have seen too much
        │                 │
        │   {C.CYAN}┌─────┐{C.R}    │  ← Nose (deviated septum, obviously)
        │   │     │{C.R}    │
        │   {C.CYAN}└─────┘{C.R}    │
        │                 │
        │  {C.MAGENTA}┌───────────┐{C.R}  │  ← Mouth (perpetually skeptical)
        │  │           │{C.R}  │
        │  {C.MAGENTA}└───────────┘{C.R}  │
        {C.YELLOW}└─────────────────┘{C.R}
           {C.GRAY}│         │{C.R}
           {C.GRAY}└─────────┘{C.R}   ← Shoulders (carrying the weight of existence)
"""

BRAIN_ART = r"""
        {C.CYAN}    ╔════════════╗{C.R}
       {C.CYAN}╔═══╩════════════╩═══╗{C.R}
      {C.CYAN}║  {C.YELLOW}├─┤ {C.GREEN}├─┤ {C.RED}├─┤ {C.MAGENTA}├─┤{C.CYAN}  ║{C.R}  ← Competing neuroses
     {C.CYAN}║  {C.BLUE}│ │ {C.YELLOW}│ │ {C.GREEN}│ │ {C.RED}│ │{C.CYAN}  ║{C.R}
    {C.CYAN}║   {C.MAGENTA}└─┘ {C.BLUE}└─┘ {C.YELLOW}└─┘ {C.GREEN}└─┘{C.CYAN}   ║{C.R}
    {C.CYAN}║                     ║{C.R}
    {C.CYAN}║  {C.D}"Why did I say that?"{C.R}{C.CYAN}  ║{C.R}  ← 1984-2024 (running loop)
    {C.CYAN}║  {C.D}"Did I lock the door?"{C.R}{C.CYAN}  ║{C.R}
    {C.CYAN}║  {C.D}"Am I dying?"{C.R}{C.CYAN}       ║{C.R}
    {C.CYAN}╚═════════════════════╝{C.R}
"""

THERAPIST_CHAIR = r"""
        {C.GRAY}┌─────────────────────────────────┐{C.R}
        │  {C.B}{C.WHITE}DR. FREUD'S OFFICE{C.R}{C.GRAY}            │{C.R}
        │                               │{C.R}
        │  {C.CYAN}☐{C.R} "And how does that make you   │{C.R}
        │  {C.CYAN}☐{C.R}  feel about your mother?"      │{C.R}
        │  {C.CYAN}☐{C.R} "Have you tried not being     │{C.R}
        │  {C.CYAN}☐{C.R}  neurotic?"                   │{C.R}
        │                               │{C.R}
        │  {C.YELLOW}$450/hour{C.R}  {C.RED}(not covered by insurance){C.R}{C.GRAY} │{C.R}
        └─────────────────────────────────┘{C.R}
"""

# ┌─────────────────────────────────────────────────────────────────┐
# │  THE QUOTE - Crafted with authentic Allen-esque neuroses       │
# └─────────────────────────────────────────────────────────────────┘
QUOTE_LINES = [
    ("I don't believe in an afterlife,", "setup"),
    ("but I've already packed", "escalation"),
    ("an overnight bag", "detail"),
    ("and written", "action"),
    ("a strongly worded letter", "climax"),
    ("to the management.", "punchline"),
]

# Alternative quotes (randomly selected for variety)
ALTERNATE_QUOTES = [
    [
        ("My therapist says I have a", "setup"),
        ("preoccupation with death.", "escalation"),
        ("I told her:", "transition"),
        (""It's not a preoccupation,", "clarification"),
        ("it's a hobby."", "punchline"),
        ("And hobbies are healthy."", "tag"),
    ],
    [
        ("I tried to find myself once.", "setup"),
        ("Turns out I was hiding", "reveal"),
        ("in the refrigerator", "location"),
        ("eating leftover Chinese food", "detail"),
        ("at 3 AM on a Tuesday.", "timestamp"),
        ("We didn't speak for weeks.", "aftermath"),
    ],
    [
        ("The universe is indifferent,", "cosmic"),
        ("my therapist is judgmental,", "professional"),
        ("and my cat", "domestic"),
        ("thinks I'm the help.", "punchline"),
        ("We're all just", "philosophical"),
        ("waiting for the vet.", "existential"),
    ],
    [
        ("Existential dread", "subject"),
        ("is just the universe's way", "mechanism"),
        ("of asking if you've", "inquiry"),
        ("flossed today.", "punchline"),
        ("I haven't.", "confession"),
        ("The universe is disappointed.", "conclusion"),
    ],
]

# ┌─────────────────────────────────────────────────────────────────┐
# │  ANIMATION UTILITIES - For that cinematic typing effect        │
# └─────────────────────────────────────────────────────────────────┘
def typewriter(text: str, color: str = C.WHITE, delay: float = 0.03, 
               jitter: float = 0.02, end: str = "") -> None:
    """Print text with a neurotic typewriter effect."""
    for char in text:
        sys.stdout.write(f"{color}{char}{C.R}")
        sys.stdout.flush()
        time.sleep(delay + random.uniform(-jitter, jitter))
    if end:
        sys.stdout.write(end)
        sys.stdout.flush()

def typewriter_line(line: str, color: str = C.WHITE, prefix: str = "", 
                    delay: float = 0.025) -> None:
    """Print a full line with typewriter effect."""
    if prefix:
        sys.stdout.write(prefix)
    typewriter(line, color, delay)
    print()

def dramatic_pause(seconds: float = 1.0) -> None:
    """Pause for dramatic effect (and anxiety)."""
    time.sleep(seconds)

def clear_screen() -> None:
    """Clear terminal (fresh start, like therapy)."""
    sys.stdout.write('\033[2J\033[H')
    sys.stdout.flush()

def hide_cursor() -> None:
    sys.stdout.write('\033[?25l')
    sys.stdout.flush()

def show_cursor() -> None:
    sys.stdout.write('\033[?25h')
    sys.stdout.flush()

# ┌─────────────────────────────────────────────────────────────────┐
# │  VISUAL EFFECTS - Boxes, gradients, sparkles                   │
# └─────────────────────────────────────────────────────────────────┘
def gradient_text(text: str, start_color: str, end_color: str) -> str:
    """Apply a gradient to text (approximated with ANSI)."""
    # Simple 3-stop gradient for compatibility
    colors = [start_color, C.YELLOW, end_color]
    third = len(text) // 3
    result = ""
    for i, char in enumerate(text):
        if i < third:
            result += colors[0] + char
        elif i < 2 * third:
            result += colors[1] + char
        else:
            result += colors[2] + char
    return result + C.R

def draw_box(content_lines: list, width: int = 70, 
             border_color: str = C.CYAN, title: str = "") -> list:
    """Draw a fancy box around content."""
    lines = []
    inner_width = width - 4
    
    # Top border
    if title:
        title_padded = f" {title} "
        left_pad = (inner_width - len(title_padded)) // 2
        right_pad = inner_width - len(title_padded) - left_pad
        top = f"{border_color}╔{'═' * left_pad}{C.B}{title_padded}{C.R}{border_color}{'═' * right_pad}╗{C.R}"
    else:
        top = f"{border_color}╔{'═' * inner_width}╗{C.R}"
    lines.append(top)
    
    # Content lines
    for line in content_lines:
        # Strip ANSI for width calculation
        import re
        clean = re.sub(r'\033\[[0-9;]*m', '', line)
        padding = inner_width - len(clean)
        lines.append(f"{border_color}║{C.R} {line}{' ' * padding} {border_color}║{C.R}")
    
    # Bottom border
    lines.append(f"{border_color}╚{'═' * inner_width}╝{C.R}")
    return lines

def sparkle_animation(duration: float = 2.0) -> None:
    """Subtle sparkle effect in corners."""
    sparkles = ['✦', '✧', '★', '☆', '✶', '✸']
    end_time = time.time() + duration
    positions = [(2, 2), (2, 75), (20, 2), (20, 75)]
    
    while time.time() < end_time:
        for x, y in positions:
            sys.stdout.write(f'\033[{x};{y}H{C.YELLOW}{random.choice(sparkles)}{C.R}')
        sys.stdout.flush()
        time.sleep(0.3)
        for x, y in positions:
            sys.stdout.write(f'\033[{x};{y}H  ')
        sys.stdout.flush()
        time.sleep(0.2)

# ┌─────────────────────────────────────────────────────────────────┐
# │  MAIN PRESENTATION - The neurotic theater                      │
# └─────────────────────────────────────────────────────────────────┘
def print_header() -> None:
    """Print the dramatic header."""
    print()
    header_lines = [
        f"{C.B}{C.MAGENTA}WOODY ALLEN QUOTE GENERATOR{C.R}",
        f"{C.D}{C.GRAY}Neurotic Wisdom Division  •  Est. 1935 (therapy began 1962){C.R}",
        f"{C.GRAY}{'─' * 60}{C.R}",
    ]
    for line in header_lines:
        print(f"  {line}")
    print()

def print_woody_face() -> None:
    """Print Woody's face with animation."""
    print(WOODY_FACE.format(C=C))
    dramatic_pause(0.5)

def print_brain() -> None:
    """Print the brain diagram."""
    print(BRAIN_ART.format(C=C))
    dramatic_pause(0.5)

def print_therapist_chair() -> None:
    """Print therapist's office."""
    print(THERAPIST_CHAIR.format(C=C))
    dramatic_pause(0.5)

def select_quote() -> list:
    """Select a quote (main or random alternate)."""
    if random.random() < 0.7:
        return QUOTE_LINES
    return random.choice(ALTERNATE_QUOTES)

def present_quote(quote_lines: list) -> None:
    """Present the quote with maximum dramatic flair."""
    print()
    
    # Build up anticipation
    prefixes = [
        f"  {C.D}{C.GRAY}▶ {C.R}",
        f"  {C.D}{C.GRAY}▶ {C.R}",
        f"  {C.YELLOW}▶ {C.R}",
        f"  {C.YELLOW}▶ {C.R}",
        f"  {C.RED}▶ {C.R}",
        f"  {C.B}{C.RED}▶ {C.R}",
    ]
    
    colors = [C.WHITE, C.CYAN, C.GREEN, C.YELLOW, C.MAGENTA, C.B + C.RED]
    
    for i, (text, tag) in enumerate(quote_lines):
        prefix = prefixes[min(i, len(prefixes)-1)]
        color = colors[min(i, len(colors)-1)]
        
        # Special handling for punchline
        if tag in ("punchline", "climax"):
            dramatic_pause(0.4)
            typewriter_line(text, color, prefix, delay=0.04)
            dramatic_pause(0.8)
        elif tag == "tag":
            typewriter_line(text, C.D + C.GRAY, f"  {C.D}{C.GRAY}  ↳ {C.R}", delay=0.03)
        else:
            typewriter_line(text, color, prefix, delay=0.025)
        
        # Micro-pause between lines
        if tag not in ("punchline", "climax", "tag"):
            time.sleep(0.15)
    
    print()

def print_signature() -> None:
    """Print the signature flourish."""
    sig_lines = [
        f"{C.D}{C.GRAY}— Woody Allen (probably){C.R}",
        f"{C.D}{C.GRAY}(paraphrased by a neurotic algorithm){C.R}",
    ]
    for line in sig_lines:
        print(f"  {line}")
    print()

def print_footer() -> None:
    """Print the footer with fake credits."""
    footer = [
        f"{C.GRAY}{'─' * 60}{C.R}",
        f"{C.D}Executive Producer: Anxiety{C.R}",
        f"{C.D}Director of Photography: Self-Doubt{C.R}",
        f"{C.D}Music by: The Sound of One Hand Clapping (in an empty room){C.R}",
        f"{C.D}No egos were harmed in the making of this quote. (They were already fragile.){C.R}",
    ]
    for line in footer:
        print(f"  {line}")
    print()

def run_intro_sequence() -> None:
    """Run the visual intro sequence."""
    clear_screen()
    hide_cursor()
    
    try:
        print_header()
        dramatic_pause(0.3)
        
        # Show face
        typewriter_line("Loading neuroses...", C.CYAN, "  ", 0.02)
        dramatic_pause(0.3)
        print_woody_face()
        
        # Show brain
        typewriter_line("Mapping neural pathways...", C.CYAN, "  ", 0.02)
        dramatic_pause(0.3)
        print_brain()
        
        # Show therapist
        typewriter_line("Consulting therapist...", C.CYAN, "  ", 0.02)
        dramatic_pause(0.3)
        print_therapist_chair()
        
        # Thinking animation
        print()
        thoughts = [
            "Ruminating on mortality...",
            "Checking if stove is off...",
            "Replaying conversation from 2003...",
            "Calculating probability of meaning...",
            "Found something. Maybe.",
        ]
        for thought in thoughts:
            sys.stdout.write(f"  {C.D}{C.GRAY}{thought}{C.R}")
            sys.stdout.flush()
            time.sleep(0.4)
            sys.stdout.write('\r' + ' ' * 50 + '\r')
            sys.stdout.flush()
        
        dramatic_pause(0.5)
        clear_screen()
        print_header()
        
    finally:
        show_cursor()

def main() -> None:
    """Main entry point - where the magic (anxiety) happens."""
    # Check terminal capabilities
    if not sys.stdout.isatty():
        # Fallback for non-TTY
        quote = select_quote()
        for text, _ in quote:
            print(text)
        return
    
    # Full visual experience
    run_intro_sequence()
    
    # Select and present quote
    quote = select_quote()
    present_quote(quote)
    
    # Signature and credits
    print_signature()
    print_footer()
    
    # Final sparkle
    typewriter_line("Press Ctrl+C to continue existing...", C.D + C.GRAY, "  ", 0.02)
    print()

# ┌─────────────────────────────────────────────────────────────────┐
# │  ENTRY POINT                                                   │
# └─────────────────────────────────────────────────────────────────┘
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n  {C.YELLOW}Interrupted. Even the quote has commitment issues.{C.R}\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n  {C.RED}Error: {e}{C.R}")
        print(f"  {C.D}{C.GRAY}(Even the code has existential crises){C.R}\n")
        sys.exit(1)