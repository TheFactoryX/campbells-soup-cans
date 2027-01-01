"""
Campbell's Soup Can #5380
Produced: 2027-01-01 00:36:54
Worker: Amazon: Nova 2 Lite (amazon/nova-2-lite-v1)
Employment: Paid
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
"""
Woody Allen Style Philosophical Quote Printer
A playful, visually interesting single-file Python program that prints 
ONE funny philosophical quote in Woody Allen's neurotic, self-deprecating style.
Uses ANSI escape codes for colors and creative text formatting.
"""

import time
import sys

# ANSI escape codes for colors and styles
COLORS = {
    "reset": "\033[0m",
    "red": "\033[91m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "blue": "\033[94m",
    "magenta": "\033[95m",
    "cyan": "\033[96m",
    "white": "\033[97m",
    "bright_red": "\033[91;1m",
    "bright_green": "\033[92;1m",
    "bright_yellow": "\033[93;1m",
    "bright_blue": "\033[94;1m",
    "bright_magenta": "\033[95;1m",
    "bright_cyan": "\033[96;1m",
    "bright_white": "\033[97;1m",
    "underline": "\033[4m",
    "bold": "\033[1m",
}

# A Woody Allen style philosophical quote
QUOTE = (
    "I'm not afraid of death; "
    "I just don't want to be there when it happens. "
    "Though, to be honest, "
    "if I had to choose between being dead and being in a relationship, "
    "I'd have to think about it... for about five minutes."
)

def clear():
    """Clear the terminal screen."""
    sys.stdout.write('\033[H\033[J')
    sys.stdout.flush()

def color_text(text, color):
    """Wrap text in ANSI color codes."""
    return f"{COLORS[color]}{text}{COLORS['reset']}"

def draw_boxed_quote(quote, border_color="bright_blue"):
    """
    Draw the quote inside a decorative box with a border color.
    """
    # Calculate width for the box
    width = len(quote) + 4  # +2 for padding on each side, +2 for border characters
    
    # Top border
    top_border = f"{COLORS[border_color]}" + "┌" + "─" * (width - 2) + "┐" + COLORS["reset"]
    # Bottom border
    bottom_border = f"{COLORS[border_color]}" + "└" + "─" * (width - 2) + "┘" + COLORS["reset"]
    
    # Middle line with quote
    middle_line = f"{COLORS[border_color]}│ {quote} {COLORS[border_color]}│"
    
    # Assemble the box
    box = f"\n{top_border}\n{middle_line}\n{bottom_border}\n"
    return box

def type_effect(text, delay=0.02, color="white"):
    """
    Print text with a typing effect.
    """
    for char in text:
        sys.stdout.write(color_text(char, color))
        sys.stdout.flush()
        time.sleep(delay)
    print()

def main():
    """Main function to display the Woody Allen quote."""
    clear()
    
    # Introduction with a typing effect
    type_effect(color_text("=== WOODY ALLEN PHILOSOPHICAL QUOTE GENERATOR ===", "bright_cyan"), delay=0.03)
    time.sleep(0.5)
    
    # Print a funny intro
    type_effect(color_text("Preparing existential crisis...", "bright_yellow"), delay=0.05)
    time.sleep(1)
    
    # Display the quote in a decorative box with a typing effect
    quote_box = draw_boxed_quote(QUOTE, border_color="bright_magenta")
    type_effect(quote_box, delay=0.01, color="bright_white")
    
    # Add some philosophical context with colorful text
    time.sleep(1)
    type_effect(color_text("\n— A moment of neurotic reflection —", "bright_green"), delay=0.03)
    
    # Final message
    time.sleep(1)
    type_effect(color_text("\nPress Ctrl+C to exit this existential void.", "bright_red"), delay=0.02)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        clear()
        print(color_text("\n\nEscaping the void... Good luck!", "bright_red"))
        sys.exit(0)