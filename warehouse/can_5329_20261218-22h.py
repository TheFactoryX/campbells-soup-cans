"""
Campbell's Soup Can #5329
Produced: 2026-12-18 22:48:40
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
A playful Python program that prints a funny philosophical quote 
in Woody Allen's neurotic, self-deprecating style, with colorful ASCII art.
"""

import time
import sys

# ANSI escape codes for colors and styling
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
}

# A Woody Allen style philosophical quote
QUOTE = (
    "I would never want to achieve immortality through my work. "
    "I want to achieve it by not dying, and also by never having to "
    "go to the dentist again. Life is full of misery, loneliness, "
    "and suffering - and it's all over much too soon. But hey, "
    "at least we have popcorn."
)

def clear():
    """Clear the terminal screen."""
    sys.stdout.write('\033[H\033[J')
    sys.stdout.flush()

def colored_text(text, color):
    """Return text wrapped in ANSI color codes."""
    return f"{COLORS[color]}{text}{COLORS['reset']}"

def draw_boxed_quote(quote, width=60):
    """Draw the quote inside a decorative box with colors."""
    lines = quote.split('\n')
    max_length = max(len(line) for line in lines) if lines else len(quote)
    actual_width = max(width, max_length + 4)
    
    # Build the box
    top_border = colored_text('+' + '-' * (actual_width - 2) + '+', "bright_blue")
    bottom_border = colored_text('+' + '-' * (actual_width - 2) + '+', "bright_blue")
    
    # Create the box lines
    box_lines = [top_border]
    
    for line in lines if lines else [quote]:
        padding = (actual_width - len(line) - 2) // 2
        padded_line = ' ' * padding + line + ' ' * (actual_width - len(line) - padding - 2)
        colored_line = colored_text('| ' + padded_line + ' |', "bright_cyan")
        box_lines.append(colored_line)
    
    box_lines.append(bottom_border)
    
    return '\n'.join(box_lines)

def spinning_cursor(duration=2.0):
    """Display a spinning cursor animation."""
    symbols = ['|', '/', '-', '\\']
    start_time = time.time()
    
    while time.time() - start_time < duration:
        for symbol in symbols:
            sys.stdout.write(f'\r{colored_text("Thinking " + symbol, "bright_magenta")}')
            sys.stdout.flush()
            time.sleep(0.1)
            if time.time() - start_time >= duration:
                break

def main():
    """Main function to display the Woody Allen quote with style."""
    try:
        clear()
        
        # Show a spinning cursor before revealing the quote
        spinning_cursor(1.5)
        
        # Display a title
        title = centered_text("Woody Allen's Philosophical Musings", width=60, color="bright_yellow")
        print(title)
        print()
        
        # Display the quote in a box
        boxed_quote = draw_boxed_quote(QUOTE, width=70)
        print(boxed_quote)
        print()
        
        # Add a funny footer
        footer = centered_text("Remember: It's not the years in your life that count...", width=60, color="bright_green")
        footer2 = centered_text("...it's the life in your years. And also, try the vegan option.", width=60, color="bright_green")
        print(footer)
        print(footer2)
        
    except KeyboardInterrupt:
        print("\n" + colored_text("Aborted by user.", "red"))
    except Exception as e:
        print(f"\n{colored_text('An error occurred:', 'red')} {str(e)}")

def centered_text(text, width=60, color="white"):
    """Center a text within a given width, with optional color."""
    if len(text) >= width:
        return colored_text(text, color)
    
    padding = (width - len(text)) // 2
    return colored_text(' ' * padding + text + ' ' * (width - len(text) - padding), color)

if __name__ == "__main__":
    main()