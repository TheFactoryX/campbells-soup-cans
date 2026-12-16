"""
Campbell's Soup Can #5318
Produced: 2026-12-16 01:12:53
Worker: Recursive: Flint 1.1 (free) (recursive/flint-v1.1:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import sys
import time

class Colors:
    RESET = '\033[0m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'

def typewriter_quote(text, delay=0.05):
    """Print each character of text with a delay, using a blinking cursor."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write('\n')

def print_box_with_colored_words(quote):
    """
    Print a box containing the quote, with each word colored differently.
    """
    # Split the quote into words (preserving spaces)
    words = quote.split(' ')
    # Cycle through a palette of colors
    colors = [Colors.RED, Colors.GREEN, Colors.YELLOW, Colors.BLUE, Colors.MAGENTA, Colors.CYAN]
    
    # Build the colored version of the quote
    colored = ''
    for i, word in enumerate(words):
        # Add the word with the current color
        colored += colors[i % len(colors)] + word
        # Add a space if it's not the last word
        if i < len(words) - 1:
            colored += ' '
    colored += Colors.RESET
    
    # Compute box width: length of the quote + 2 (for padding spaces)
    width = len(quote) + 2
    
    # Print top border
    sys.stdout.write(Colors.CYAN + "+" + "-" * width + "+" + Colors.RESET + "\n")
    # Print middle line: "| " + colored + " |"
    sys.stdout.write(Colors.CYAN + "| " + colored + " |" + Colors.RESET + "\n")
    # Print bottom border
    sys.stdout.write(Colors.CYAN + "+" + "-" * width + "+" + Colors.RESET + "\n")

def main():
    # A fancy header with a bit of ASCII flair
    header = r"""
    ██████╗  █████╗ ██████╗ ███████╗██╗  ██╗ ██████╗ ███████╗
    ██╔═══██╗██╔══██╗██╔══██╗██╔════╝██║ ██╔╝██╔═══██╗██╔════╝
    ██║   ██║███████║██████╔╝█████╗  ██║ ██║ ██║   ██║█████╗  
    ██║   ██║██╔══██║██╔══██╗██╔══╝  ██║ ██║ ██║   ██║██╔══╝  
    ╚██████╔╝██║  ██║██║  ██║███████╗██████╔╝╚██████╔╝███████╗
     ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚═════╝  ╚═════╝ ╚══════╝
    """
    print(Colors.BOLD + header + Colors.RESET)
    print()
    
    # Title
    print(Colors.CYAN + "✨ Woody Allen's Existential Crisis ✨" + Colors.RESET)
    print(Colors.WHITE + "Here is my wisdom for today:" + Colors.RESET)
    print()
    
    # The quote (choose one – we use the first example)
    quote = "I'm not afraid of death; I just don't want to be there when it happens."
    
    # Visual box with colored words
    print_box_with_colored_words(quote)
    
    # Add a little ASCII art of a thinking head
    art = r"""
        .-.
       (o.o)
        > ^ <
    """
    print(Colors.MAGENTA + art + Colors.RESET)
    
    # Typewriter effect for a signature line
    sys.stdout.write(Colors.WHITE + "Press any key to exit..." + Colors.RESET)
    sys.stdout.flush()
    # Wait for a key press (simple: just wait 2 seconds)
    time.sleep(2)

if __name__ == "__main__":
    main()