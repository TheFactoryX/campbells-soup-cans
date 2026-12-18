"""
Campbell's Soup Can #5327
Produced: 2026-12-18 13:53:51
Worker: NVIDIA: Nemotron 3 Ultra (free) (nvidia/nemotron-3-ultra-550b-a55b:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
"""
A neurotic moment of clarity, wrapped in ANSI.
"""

import sys
import time
import random

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# COLOR PALETTE (ANSI)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
class C:
    R = '\033[0m'      # reset
    B = '\033[1m'      # bold
    D = '\033[2m'      # dim
    I = '\033[3m'      # italic
    U = '\033[4m'      # underline
    
    # foreground
    BLK = '\033[30m'
    RED = '\033[31m'
    GRN = '\033[32m'
    YLW = '\033[33m'
    BLU = '\033[34m'
    MAG = '\033[35m'
    CYN = '\033[36m'
    WHT = '\033[37m'
    GRY = '\033[90m'
    
    # bright foreground
    BRED = '\033[91m'
    BGRN = '\033[92m'
    BYLW = '\033[93m'
    BBLU = '\033[94m'
    BMAG = '\033[95m'
    BCYN = '\033[96m'
    BWHT = '\033[97m'
    
    # background
    BG_BLK = '\033[40m'
    BG_RED = '\033[41m'
    BG_GRN = '\033[42m'
    BG_YLW = '\033[43m'
    BG_BLU = '\033[44m'
    BG_MAG = '\033[45m'
    BG_CYN = '\033[46m'
    BG_WHT = '\033[47m'

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# THE QUOTE (original, woody-esque)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
QUOTE = (
    "I told my analyst I'm having an existential crisis. "
    "He said, 'That'll be $300.' "
    "I said, 'Can I pay in installments?' "
    "He said, 'Only if you believe in an afterlife.' "
    "So now I'm immortal... but in debt."
)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# ASCII ART ELEMENTS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
WOODY_SILHOUETTE = r"""
     ╭─────────────╮
     │  (•_•)      │   ← me, overthinking
     │  <)  )╯     │
     │   /  \      │
     ╰─────────────╯
"""

THOUGHT_BUBBLE = r"""
        .--.
       /    \
      |  {}  |
       \    /
        '--'
"""

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# ANIMATION HELPERS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
def typewriter(text: str, delay: float = 0.018, color: str = C.WHT, end: str = "") -> None:
    """Print text character by character with a typewriter effect."""
    for ch in text:
        sys.stdout.write(f"{color}{ch}{C.R}")
        sys.stdout.flush()
        time.sleep(delay)
    if end:
        sys.stdout.write(end)
        sys.stdout.flush()

def fade_in(text: str, color: str = C.WHT, steps: int = 12) -> None:
    """Fade in text by gradually brightening."""
    for i in range(steps + 1):
        intensity = i / steps
        # simulate by mixing dim -> normal -> bold
        if intensity < 0.5:
            style = C.D
        elif intensity < 0.85:
            style = C.R
        else:
            style = C.B
        sys.stdout.write(f"\r{style}{color}{text}{C.R}")
        sys.stdout.flush()
        time.sleep(0.04)
    print()

def blink(text: str, times: int = 3, color: str = C.YLW) -> None:
    """Make text blink."""
    for _ in range(times):
        sys.stdout.write(f"\r{color}{C.B}{text}{C.R}")
        sys.stdout.flush()
        time.sleep(0.25)
        sys.stdout.write(f"\r{' ' * len(text)}")
        sys.stdout.flush()
        time.sleep(0.15)
    sys.stdout.write(f"\r{color}{text}{C.R}")
    sys.stdout.flush()

def scroll_marquee(text: str, width: int = 60, color: str = C.GRY, delay: float = 0.06) -> None:
    """Scroll text like a marquee."""
    padded = "   " + text + "   "
    for i in range(len(padded) - width + 1):
        sys.stdout.write(f"\r{color}{padded[i:i+width]}{C.R}")
        sys.stdout.flush()
        time.sleep(delay)
    print()

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# VISUAL COMPONENTS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
def draw_top_banner() -> None:
    """Draw a decorative top banner."""
    width = 72
    line = "═" * width
    print(f"\n{C.BLU}{C.B}╔{line}╗{C.R}")
    print(f"{C.BLU}{C.B}║{C.R}{C.MAG}{C.B}{'WOODY ALLEN MODE: ACTIVATED'.center(width)}{C.R}{C.BLU}{C.B}║{C.R}")
    print(f"{C.BLU}{C.B}╚{line}╝{C.R}\n")

def draw_woody() -> None:
    """Draw the neurotic protagonist."""
    for line in WOODY_SILHOUETTE.strip("\n").split("\n"):
        print(f"{C.CYN}{line}{C.R}")
        time.sleep(0.08)

def draw_thought_bubble(content: str) -> None:
    """Draw a thought bubble with the quote inside."""
    # wrap content to fit bubble
    max_width = 58
    words = content.split()
    lines = []
    current = ""
    for w in words:
        if len(current) + len(w) + 1 <= max_width:
            current += (" " if current else "") + w
        else:
            lines.append(current)
            current = w
    if current:
        lines.append(current)
    
    # top of bubble
    print(f"{C.YLW}        .--.{C.R}")
    print(f"{C.YLW}       /    \\{C.R}")
    
    # content lines
    for line in lines:
        padded = line.center(max_width)
        print(f"{C.YLW}      |{C.R} {C.WHT}{C.I}{padded}{C.R} {C.YLW}|{C.R}")
        time.sleep(0.12)
    
    # bottom of bubble
    print(f"{C.YLW}       \\    /{C.R}")
    print(f"{C.YLW}        '--'{C.R}")

def draw_bottom_credits() -> None:
    """Draw a small credit line."""
    print()
    credits = [
        f"{C.GRY}— As heard in the waiting room of Dr. Katz, 3 AM{C.R}",
        f"{C.D}{C.GRY}Presented by your local anxiety disorder{C.R}",
    ]
    for line in credits:
        print(f"  {line}")
        time.sleep(0.1)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# MAIN SEQUENCE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
def main() -> None:
    # clear screen (ANSI)
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()
    
    # 1. banner
    draw_top_banner()
    time.sleep(0.3)
    
    # 2. woody appears
    draw_woody()
    time.sleep(0.4)
    
    # 3. thought bubble with quote
    draw_thought_bubble(QUOTE)
    time.sleep(0.5)
    
    # 4. a little neurotic blink on the punchline
    print()
    blink("Immortal. In debt. ...Typical.", times=4, color=C.BRED)
    print()
    
    # 5. credits
    draw_bottom_credits()
    
    # 6. final marquee sign-off
    print()
    scroll_marquee(
        "Next session: Tuesday. Bring cash. And maybe a philosopher.",
        width=56,
        color=C.MAG,
        delay=0.04
    )
    
    # 7. tiny cursor restore
    print(f"\n{C.D}{C.GRY}[press enter to continue spiraling...]{C.R}")
    input()

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{C.RED}Interrupted. Even my code has commitment issues.{C.R}\n")
        sys.exit(130)