"""
Campbell's Soup Can #5353
Produced: 2026-12-24 17:45:25
Worker: Xiaomi: MiMo-V2.6-Pro-UltraSpeed (xiaomi/mimo-v2.6-pro-ultraspeed)
Employment: Paid
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
                 THE ANXIOUS QUOTE MACHINE
   A small existential crisis, delivered with ANSI escape codes.
"""

import os
import re
import sys
import time
import textwrap

# ----------------------------------------------------------------- ANSI ---
if os.name == "nt":
    os.system("")

RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"


def fg(code):
    return "\033[38;5;%dm" % code


_ANSI = re.compile(r"\033\[[0-9;]*m")


def vlen(text):
    return len(_ANSI.sub("", text))


def pad(text, width):
    gap = width - vlen(text)
    return text + " " * gap if gap > 0 else text


# ------------------------------------------------------------- palettes ---
RAINBOW = [203, 209, 220, 190, 155, 123, 111, 147, 219, 213]
BULBS = [226, 220, 214, 208, 203, 219, 153, 123]


# --------------------------------------------------------------- pieces ---
def rainbow(text, offset=0):
    out = []
    for i, ch in enumerate(text):
        if ch.strip() == "":
            out.append(ch)
        else:
            out.append(fg(RAINBOW[(i + offset) % len(RAINBOW)]))
            out.append(ch)
    return "".join(out) + RESET


def char_chunks(text, offset=0):
    chunks = []
    for i, ch in enumerate(text):
        if ch.strip() == "":
            chunks.append((ch, ch))
        else:
            chunks.append((ch, fg(RAINBOW[(i + offset) % len(RAINBOW)]) + ch))
    return chunks


def bulb_row(width, phase):
    out = []
    for i in range(width):
        lit = (i + phase) % 3 != 0
        ch = "\u25cf" if lit else "\u25cb"
        color = BULBS[(i + phase) % len(BULBS)] if lit else 238
        out.append(fg(color) + ch)
    return "".join(out) + RESET


def shimmer(text, phase):
    n = max(1, len(text))
    out = []
    for i, ch in enumerate(text):
        if ch.strip() == "":
            out.append(ch)
            continue
        d = min(abs(i - phase), abs(i - phase - n), abs(i - phase + n))
        if d < 4:
            code = 231
        elif d < 8:
            code = 250
        elif d < 12:
            code = 243
        else:
            code = 238
        out.append(fg(code) + ch)
    return "".join(out) + RESET


def move(from_line, to_line, col=1):
    s = ""
    if to_line < from_line:
        s += "\033[%dA" % (from_line - to_line)
    elif to_line > from_line:
        s += "\033[%dB" % (to_line - from_line)
    s += "\033[%dG" % col
    return s


def marquee_block(content, width):
    gold = fg(220)
    rows = [bulb_row(width + 2, 0)]
    rows.append(gold + "\u2554" + "\u2550" * width + "\u2557" + RESET)
    for line in content:
        rows.append(gold + "\u2551" + RESET + pad(line, width) + gold + "\u2551" + RESET)
    rows.append(gold + "\u255a" + "\u2550" * width + "\u255d" + RESET)
    rows.append(bulb_row(width + 2, 0))
    return rows


# ----------------------------------------------------------------- art ----
PORTRAIT = [
    '          .-""""-.',
    "         /  _  _  \\",
    "        |  (o)(o)  |      \u201cI have an unconscious urge",
    "        |    /\\    |       to be unconscious.\u201d",
    "         \\  '=='  /",
    "          '-.____.-'",
]

THOUGHTS = [
    "Analyzing the void...",
    "Rehearsing a witty remark for a party in 1994...",
    "Wondering whether the universe is judging my posture...",
    "Consulting the analyst (he is busy, of course)...",
    "Preparing a mildly profound observation...",
    "Regretting at least three things simultaneously...",
]

QUOTE = (
    "Death doesn't scare me. It's the eternity afterward that I cannot "
    "schedule. Two hours is my absolute limit for anything: dinner parties, "
    "relationships, the entire Renaissance. And now I am being offered "
    "FOREVER? With THESE people? I should have read the fine print on "
    "existence before I signed it. I was in a hurry \u2014 they said there "
    "was a two-for-one special on consciousness."
)


# ------------------------------------------------------------- sequence ---
def clear_screen():
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()


def show_portrait():
    for i, line in enumerate(PORTRAIT):
        color = 153 + i * 6
        sys.stdout.write("  " + fg(color) + line + RESET + "\n")
    sys.stdout.write("\n")
    sys.stdout.flush()
    time.sleep(0.35)


def neurotic_spinner():
    frames = list("\u280b\u2819\u2839\u2838\u283c\u2834\u2826\u2827\u2807\u280f")
    for thought in THOUGHTS:
        for f in frames:
            sys.stdout.write(
                "\r  " + DIM + f + RESET + "  " + fg(245) + thought + RESET + "    "
            )
            sys.stdout.flush()
            time.sleep(0.045)
    sys.stdout.write("\r" + " " * 74 + "\r")
    sys.stdout.flush()
    time.sleep(0.15)


def type_quote(rows, all_chunks, width, n):
    """Typewrite the quote *inside* the already printed marquee block."""
    cur = n + 4          # cursor sits one line below the block
    phase = 0
    counter = 0

    for i, chunks in enumerate(all_chunks):
        target = 2 + i
        for k, (plain, colored) in enumerate(chunks):
            sys.stdout.write(move(cur, target, 4 + k) + colored + RESET)
            cur = target
            sys.stdout.flush()

            if plain in ".,!?\u2014":
                time.sleep(0.16)
            elif plain == " ":
                time.sleep(0.008)
            else:
                time.sleep(0.012)

            counter += 1
            if counter % 5 == 0:                      # twinkle the bulbs
                sys.stdout.write(move(cur, 0, 1) + bulb_row(width + 2, phase) + RESET)
                sys.stdout.write(move(0, 3 + n, 1) + bulb_row(width + 2, phase + 1) + RESET)
                cur = 3 + n
                phase += 1
                sys.stdout.flush()

    sys.stdout.write(move(cur, n + 4, 1))
    sys.stdout.flush()
    time.sleep(0.4)


def signature():
    lines = [
        ("  " + fg(244) + "\u2014 " + fg(250) +
         "W.A., speaking from inside a very long coat, " + fg(244) + "mid-thought",),
        ("  " + fg(244) + "  on his way to the restroom to avoid making small talk.",),
    ]
    for (line,) in lines:
        sys.stdout.write(line + RESET + "\n")
    sys.stdout.write("\n")
    sys.stdout.flush()
    time.sleep(0.5)

    word = "T H E   E N D   ( p r o b a b l y )"
    for phase in range(len(word) + 12):
        sys.stdout.write("\r  " + shimmer(word, phase) + RESET)
        sys.stdout.flush()
        time.sleep(0.055)
    sys.stdout.write("\n")
    sys.stdout.flush()
    time.sleep(0.2)

    for i in range(6):
        sys.stdout.write("\r  " + fg(226) + "\u25b6 " + DIM + "now returning to the void" +
                         RESET + fg(226) + " " + "." * (i % 4) + "   ")
        sys.stdout.flush()
        time.sleep(0.32)
    sys.stdout.write("\r" + " " * 60 + "\r")
    sys.stdout.flush()


def run():
    clear_screen()
    show_portrait()
    neurotic_spinner()

    try:
        cols = os.get_terminal_size().columns
    except Exception:
        cols = 80
    width = max(28, min(58, cols - 10))

    wrapped = textwrap.wrap("\u201c" + QUOTE + "\u201d", width)
    n = len(wrapped)
    chunks = [char_chunks(line, offset=i * 3) for i, line in enumerate(wrapped)]
    blank = ["" for _ in wrapped]
    rows = marquee_block(blank, width)

    title = " A   M O M E N T   O F   E X I S T E N T I A L   D R E A D "
    sys.stdout.write("  " + rainbow(title, offset=1) + "\n\n")
    for row in rows:
        sys.stdout.write("  " + row + "\n")
    sys.stdout.flush()

    type_quote(rows, chunks, width, n)
    signature()


def main():
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()
    try:
        run()
    except KeyboardInterrupt:
        sys.stdout.write("\n  ...fine, I'll stop talking. Typical.\n")
    finally:
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()


if __name__ == "__main__":
    main()