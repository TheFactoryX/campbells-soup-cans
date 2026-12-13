"""
Campbell's Soup Can #5314
Produced: 2026-12-13 02:55:56
Worker: NVIDIA: Nemotron 3 Nano Omni (free) (nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3

def main():
    WIDTH = 80
    cyan = "\033[36m"
    reset = "\033[0m"
    yellow = "\033[1;33m"
    magenta = "\033[1;35m"

    border = cyan + "+" + "-" * (WIDTH - 2) + "+" + reset
    print(border)

    # top empty line
    print(cyan + "|" + " " * (WIDTH - 2) + "|" + reset)

    # header
    header_text = "Woody Allen says:"
    header_len = len(header_text)
    spaces_after_header = (WIDTH - 2) - 1 - header_len  # 1 for space after bar
    header_line = cyan + "| " + yellow + header_text + reset + " " * spaces_after_header + cyan + "|" + reset
    print(header_line)

    # quote
    quote = "I'm not afraid of death; I just don't want to be there when it happens."
    quote_len = len(quote)
    spaces_after_quote = (WIDTH - 2) - 2 - quote_len  # 2 for "| " before quote
    quote_line = cyan + "| " + magenta + quote + reset + " " * spaces_after_quote + cyan + "|" + reset
    print(quote_line)

    # bottom empty line
    print(cyan + "|" + " " * (WIDTH - 2) + "|" + reset)

    # bottom border
    print(border)

if __name__ == '__main__':
    main()