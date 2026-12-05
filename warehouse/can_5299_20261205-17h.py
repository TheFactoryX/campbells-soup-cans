"""
Campbell's Soup Can #5299
Produced: 2026-12-05 17:59:59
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

# Woody Allen quote - original, neurotic, existential
QUOTE = "I told my therapist I was having an identity crisis.\nHe said, 'That'll be $200.'\nI said, 'Can I pay you in installments?'\nHe said, 'Only if you pay me in multiple personalities.'"

# ANSI colors
class C:
    R = '\033[91m'      # Red
    G = '\033[92m'      # Green
    Y = '\033[93m'      # Yellow
    B = '\033[94m'      # Blue
    M = '\033[95m'      # Magenta
    C = '\033[96m'      # Cyan
    W = '\033[97m'      # White
    D = '\033[90m'      # Dim
    BOLD = '\033[1m'
    UNDER = '\033[4m'
    BLINK = '\033[5m'
    REV = '\033[7m'
    END = '\033[0m'
    CLR = '\033[2J\033[H'  # Clear screen

# ASCII art frames
FRAMES = [
    f"""
{C.D}╔══════════════════════════════════════════════════════════════════════╗
║  {C.Y}🧠  WOODY ALLEN'S NEUROTIC WISDOM DISPENSER  🛋️  {C.D}║
╠═══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║  {C.C}"I told my therapist I was having an identity crisis."{C.D}     ║
║  {C.M}"He said, 'That'll be $200.'"{C.D}                            ║
║  {C.Y}"I said, 'Can I pay you in installments?'"{C.D}                 ║
║  {C.G}"He said, 'Only if you pay me in multiple personalities.'"{C.D} ║
║                                                                      ║
║  {C.D}— Existential crisis: now with payment plans! —{C.D}            ║
╚═══════════════════════════════════════════════════════════════════════╝{C.END}
""",
    f"""
{C.D}╔══════════════════════════════════════════════════════════════════════╗
║  {C.Y}🧠  WOODY ALLEN'S NEUROTIC WISDOM DISPENSER  🛋️  {C.D}║
╠═══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║  {C.C}"I told my therapist I was having an identity crisis."{C.D}     ║
║  {C.M}"He said, 'That'll be $200.'"{C.D}                            ║
║  {C.Y}"I said, 'Can I pay you in installments?'"{C.D}                 ║
║  {C.G}"He said, 'Only if you pay me in multiple personalities.'"{C.D} ║
║                                                                      ║
║  {C.D}— Your ego called. It's confused. —{C.D}                        ║
╚═══════════════════════════════════════════════════════════════════════╝{C.END}
""",
    f"""
{C.D}╔══════════════════════════════════════════════════════════════════════╗
║  {C.Y}🧠  WOODY ALLEN'S NEUROTIC WISDOM DISPENSER  🛋️  {C.D}║
╠═══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║  {C.C}"I told my therapist I was having an identity crisis."{C.D}     ║
║  {C.M}"He said, 'That'll be $200.'"{C.D}                            ║
║  {C.Y}"I said, 'Can I pay you in installments?'"{C.D}                 ║
║  {C.G}"He said, 'Only if you pay me in multiple personalities.'"{C.D} ║
║                                                                      ║
║  {C.D}— My superego is on a payment plan too —{C.D}                   ║
╚═══════════════════════════════════════════════════════════════════════╝{C.END}
""",
]

# Neurotic thoughts for animation
NEUROTIC_THOUGHTS = [
    "Wait, do I exist? Or do I just think I exist?",
    "My id wants a refund. My ego wants a receipt.",
    "Freud would've charged extra for this level of repression.",
    "I'm not paranoid. The universe really IS out to get me.",
    "Anxiety: the only exercise I get regularly.",
    "My therapist has a therapist. I checked.",
    "Death is nature's way of saying 'your subscription expired.'",
    "I have a fear of commitment... to existence.",
    "Nietzsche stared into the abyss. I just avoid eye contact.",
    "My unconscious mind has better credit than me.",
]

def typewriter(text, delay=0.02, color=C.W):
    """Print text with typewriter effect"""
    for char in text:
        sys.stdout.write(f"{color}{char}{C.END}")
        sys.stdout.flush()
        time.sleep(delay)
    print()

def glitch_text(text, iterations=3):
    """Glitch effect on text"""
    chars = "!@#$%^&*()_+-=[]{}|;':\",./<>?"
    for _ in range(iterations):
        glitched = ''.join(c if random.random() > 0.1 else random.choice(chars) for c in text)
        sys.stdout.write(f"\r{C.R}{glitched}{C.END}")
        sys.stdout.flush()
        time.sleep(0.05)
    sys.stdout.write(f"\r{text}")
    sys.stdout.flush()
    print()

def animate_brain():
    """ASCII brain animation"""
    brains = [
        f"{C.C}  (  )  ",
        f"{C.C} ( (  ) ) ",
        f"{C.M}( ( (  ) ) )",
        f"{C.M} ( (  ) ) ",
        f"{C.C}  (  )  ",
    ]
    for _ in range(2):
        for brain in brains:
            sys.stdout.write(f"\r{brain}  {C.D}Thinking neurotically...{C.END}")
            sys.stdout.flush()
            time.sleep(0.15)

def main():
    # Clear screen
    print(C.CLR)
    
    # Intro animation
    print(f"\n{C.BOLD}{C.Y}Initializing existential dread module...{C.END}\n")
    animate_brain()
    print()
    
    # Random neurotic thought
    thought = random.choice(NEUROTIC_THOUGHTS)
    typewriter(f"{C.D}💭 {thought}{C.END}", 0.03, C.D)
    print()
    
    # Typewriter the quote line by line
    lines = QUOTE.split('\n')
    colors = [C.C, C.M, C.Y, C.G]
    
    for i, line in enumerate(lines):
        typewriter(f"  {line}", 0.015, colors[i % len(colors)])
        time.sleep(0.3)
    
    print()
    
    # Animate through frames
    print(f"{C.D}Rendering philosophical framework...{C.END}\n")
    time.sleep(0.5)
    
    for frame in FRAMES * 2:
        print(C.CLR)
        print(frame)
        time.sleep(1.2)
    
    # Final glitch effect on punchline
    print(C.CLR)
    final_frame = FRAMES[0]
    print(final_frame)
    
    # Glitch the last line
    time.sleep(0.5)
    punchline = "— Existential crisis: now with payment plans! —"
    glitch_text(punchline, 5)
    print()
    
    # Final neurotic sign-off
    print(f"\n{C.D}{C.BOLD}* adjusts glasses nervously *{C.END}")
    print(f"{C.D}* checks if universe is still there *{C.END}")
    print(f"{C.D}* it is. unfortunately. *{C.END}\n")
    
    # Credits
    print(f"{C.D}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(f"  Quote generated by: {C.Y}Woody Allen Simulator v3.14{C.D}")
    print(f"  Therapy copay not included. Void where prohibited by reality.")
    print(f"  Side effects may include: overthinking, underachieving,")
    print(f"  and sudden urges to move to Manhattan and date younger women.{C.END}")
    print(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{C.END}\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{C.R}\n* existential crisis interrupted *{C.END}")
        print(f"{C.D}The void stares back. Goodbye.{C.END}\n")
        sys.exit(0)