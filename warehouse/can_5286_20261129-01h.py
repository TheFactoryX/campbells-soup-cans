"""
Campbell's Soup Can #5286
Produced: 2026-11-29 01:16:07
Worker: Baidu: ERNIE-5.5-Flash-Preview (free) (baidu/ernie-5.5-flash-preview:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ❌ (missing print)

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
"""
THE THEATER OF THE ABSURD
A one-act play in one terminal. No dependencies, no meaning.
"""

import colorsys
import random
import re
import shutil
import sys
import textwrap
import time

RESET = "\033[0m"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"
CLEAR = "\033[2J\033[H"
ANSI_RE = re.compile(r"\033\[[0-9;?]*[A-Za-z]")

QUOTE = (
    "I've finally made peace with the universe. Unfortunately the universe "
    "is still screening my calls, and it doesn't leave a message, it just "
    "hums. I told my analyst, and he said the humming is coming from inside "
    "me, which explains why I can never find the source. He charges two "
    "hundred dollars an hour for insights like that, and I keep paying, "
    "because the alternative is sitting home alone with a man who hums."
)


# ---------------------------------------------------------------- color utils

def col(r, g, b, text):
    return "\033[38;2;%d;%d;%dm%s%s" % (r, g, b, text, RESET)


def hsv(h, s, v, text):
    r, g, b = colorsys.hsv_to_rgb(h % 1.0, s, v)
    return col(int(r * 255), int(g * 255), int(b * 255), text)


def gradient(text, h0=0.0, dh=0.02, s=0.85, v=1.0):
    return "".join(hsv(h0 + i * dh, s, v, ch) for i, ch in enumerate(text))


def dim(text):
    return "\033[2m" + text + RESET


def visible_len(s):
    return len(ANSI_RE.sub("", s))


def put(s):
    sys.stdout.write(s)
    sys.stdout.flush()


def term_width():
    return shutil.get_terminal_size(fallback=(100, 30)).columns


# ------------------------------------------------------------------- renderer

def render(lines, delay=0.0):
    width = max([visible_len(l) for l in lines] + [1])
    width = min(width, max(10, term_width() - 1))
    left = max(0, (term_width() - width) // 2)
    margin = " " * left
    body = []
    for l in lines:
        pad = " " * max(0, width - visible_len(l))
        body.append(margin + l + pad + "\033[K")
    put("\033[H" + "\r\n".join(body) + "\033[J")
    if delay:
        time.sleep(delay)


# --------------------------------------------------------------------- actors

def man_art(blink=False):
    eyes = "(-  -)" if blink else "(o  o)"
    return [
        '          .-""""""-.',
        '         /  .--.    \\',
        '        |  ' + eyes + '    |',
        '        |     ^      |',
        '         \\   \\_/    /',
        "          '-....-'",
        '        ___|______|___',
        '       /___|______|___\\',
    ]


def bubble_art(frame):
    r = random.Random(frame * 7919 + 13)
    g = lambda n: "".join(r.choice("~=+*ox.,;:") for _ in range(n))
    return [
        '        .-""""""-.',
        "      .' " + g(9) + " '.'",
        "     /  " + g(11) + "  \\",
        "    |   " + g(11) + "   |",
        "     \\  " + g(11) + "  /",
        "      '. " + g(9) + " .'",
        "        '-......-'",
    ]


# ----------------------------------------------------------------- the scenes

def intro():
    for f in range(16):
        blink = (f % 7) in (5, 6)
        man = man_art(blink)
        bub = bubble_art(f)
        lines = [""]
        lines.append(gradient("T H E   T H E A T R E   O F   T H E   A B S U R D",
                              f * 0.02, 0.03))
        lines.append("")
        for i in range(max(len(man), len(bub))):
            m = man[i] if i < len(man) else " " * 24
            b = bub[i] if i < len(bub) else ""
            lines.append(m + "      " + b)
        lines.append("")
        lines.append(dim("FIG. 1  -  THE AVERAGE TUESDAY, 4:15 PM"))
        lines.append("")
        bar = hsv(0.0, 0.9, 1.0, "##") + dim("........")
        lines.append(dim("MEANING  ") + bar + dim("   12%   (STABLE, MORE OR LESS)"))
        lines.append("")
        render(lines, delay=0.10)


def box_frame(lines, h0=0.0, min_inner=0):
    inner = max([visible_len(l) for l in lines] + [min_inner, 1])
    edge = "+" + "-" * (inner + 2) + "+"
    out = [gradient(edge, h0, 0.008, 0.7, 0.9)]
    for i, l in enumerate(lines):
        pad = " " * max(0, inner - visible_len(l))
        left = hsv(h0, 0.45, 0.75, "|")
        right = hsv(h0 + 0.08, 0.45, 0.75, "|")
        body = hsv(h0 + 0.5 + i * 0.012, 0.8, 1.0, l)
        out.append(left + " " + body + pad + " " + right)
    out.append(gradient(edge, h0 + 0.6, 0.008, 0.7, 0.9))
    return out


def type_box(text, inner, h0, speed=0.008):
    wrapped = textwrap.wrap(text, inner)
    done = []
    for wl in wrapped:
        cur = ""
        for ch in wl:
            cur += ch
            frame = box_frame(done + [cur + "\033[7m_\033[0m"], h0, inner)
            render(frame)
            time.sleep(speed + random.uniform(0.0, 0.012))
            if ch in ".,;:!?":
                time.sleep(0.09)
        done.append(cur)
    return wrapped


def dissolve(lines, h0):
    inner0 = max([visible_len(l) for l in lines] + [1])
    rows = [list(l) for l in lines]
    for _ in range(16):
        for row in rows:
            for i in range(len(row)):
                if row[i] != " " and random.random() < 0.22:
                    row[i] = " "
        render(box_frame(["".join(r) for r in rows], h0, inner0), delay=0.07)


def quote_scene():
    h0 = 0.55
    inner = max(30, min(62, term_width() - 10))
    render(["",
            gradient("A   M O N O L O G U E   I N   O N E   A N X I E T Y",
                     h0, 0.015),
            ""], delay=0.5)
    wrapped = type_box(QUOTE, inner, h0)
    time.sleep(0.4)
    last = wrapped[-1] + "\033[7m_\033[0m"
    for _ in range(3):
        render(box_frame(wrapped[:-1] + [last], h0, inner), delay=0.17)
        render(box_frame(wrapped, h0, inner), delay=0.17)
    dissolve(wrapped, h0)
    time.sleep(0.35)


def finale():
    sig = [
        "",
        gradient("-  W O O D Y   A L L E N ,   M O R E   O R   L E S S",
                 0.1, 0.012),
        dim("   (he would like it noted that he was not consulted)"),
        "",
        hsv(0.58, 0.35, 0.85, "Thank you.  Please tip your therapist."),
        "",
    ]
    for i in range(1, len(sig) + 1):
        render(sig[:i], delay=0.22)
    for _ in range(4):
        render(sig + ["\033[7m_\033[0m"], delay=0.22)
        render(sig, delay=0.22)


def main():
    random.seed()
    put(HIDE_CURSOR + CLEAR)
    try:
        intro()
        put(CLEAR)
        time.sleep(0.25)
        quote_scene()
        finale()
    except KeyboardInterrupt:
        pass
    finally:
        put(SHOW_CURSOR + RESET + "\n")


if __name__ == "__main__":
    main()