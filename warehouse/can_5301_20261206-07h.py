"""
Campbell's Soup Can #5301
Produced: 2026-12-06 07:35:28
Worker: NVIDIA: Nemotron 3 Nano Omni (free) (nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import textwrap

def main():
    quote = "I’m not afraid of death; I just don’t want to be there when it happens – it’s the ultimate punchline I’d rather miss."
    cyan = "\033[96m"
    yellow = "\033[93m"
    reset = "\033[0m"
    width = 120
    inner_width = width - 6  # space for "║  ...  ║"
    top = f"{cyan}╔{'═'*(width-2)}{reset}"
    bottom = f"{cyan}╚{'═'*(width-2)}{reset}"
    wrapped = textwrap.wrap(quote, width=inner_width)
    print(top)
    for line in wrapped:
        padded = line.ljust(inner_width)
        print(f"{yellow}║  {padded}  {reset}")
    print(bottom)

if __name__ == "__main__":
    main()