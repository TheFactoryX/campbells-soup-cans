"""
Campbell's Soup Can #5347
Produced: 2026-12-23 02:21:40
Worker: Baidu: ERNIE-Light-DT-1.0 (baidu/ernie-light-dt-1.0-intl)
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
ONE quote, served with far more formatting than it deserves.
Pure standard library. No dependencies. No cure.
"""

import os
import random
import re
import sys
import textwrap
import time

try:
    from shutil import get_terminal_size
except ImportError:  # very old Python
    get_terminal_size = None


# ---------------------------------------------------------------------------
# Terminal preparation
# ---------------------------------------------------------------------------

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

if os.name == "nt":
    try:
        import ctypes

        kernel32 = ctypes.windll.kernel32
        handle = kernel32.GetStdHandle(-11)  # STD_OUTPUT_HANDLE
        mode = ctypes.c_uint32()
        if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            kernel32.SetConsoleMode(handle, mode.value | 0x4)  # enable VT100
    except Exception:
        pass

INTERACTIVE = bool(getattr(sys.stdout, "isatty", lambda: False)())
USE_COLOR = (
    INTERACTIVE
    and not os.environ.get("NO_COLOR")
    and os.environ.get("TERM") != "dumb"
)

RESET = "\x1b[0m"
ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")

if get_terminal_size is not None:
    TERM_WIDTH = max(40, get_terminal_size((80, 24)).columns)
else:
    TERM_WIDTH = 80

CONTENT_WIDTH = min(56, TERM_WIDTH - 8)


# ---------------------------------------------------------------------------
# The star of the show
# ---------------------------------------------------------------------------

QUOTE = (
    "The universe is utterly indifferent to human existence \u2014 "
    "and yet, somehow, it still finds time to reject me personally."
)
ATTRIBUTION = "\u2014 with apologies to Woody Allen"
TITLE = "TODAY'S EXISTENTIAL UPDATE"
FOOTER = "[ press Ctrl+C to stop overthinking \u2014 it won't help ]"

PALETTE = [129, 135, 141, 147, 153, 159, 51]  # purple -> cyan

ART = [
    "       _____      ",
    "      /     \\     ",
    "      |     |     ",
    "      |     |     ",
    "    __|_____|__   ",
    "   /___________\\  ",
    "                  ",
    " .-----.   .-----.",
    " (  o  )---(  o  )",
    " '-----'   '-----'",
]


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------

def style(text, *codes):
    """Wrap text in one or more basic ANSI SGR codes."""
    if not USE_COLOR or not codes:
        return text
    prefix = "".join("\x1b[%dm" % code for code in codes)
    return prefix + text + RESET


def color256(text, n, bold=False):
    """Wrap text in a 256-color foreground code."""
    if not USE_COLOR:
        return text
    prefix = ("\x1b[1;38;5;%dm" if bold else "\x1b[38;5;%dm") % n
    return prefix + text + RESET


def center(text):
    plain = ANSI_RE.sub("", text)
    pad = max(0, (TERM_WIDTH - len(plain)) // 2)
    return " " * pad + text


# ---------------------------------------------------------------------------
# Visual bits
# ---------------------------------------------------------------------------

def print_art():
    art_width = max(len(line) for line in ART)
    for i, line in enumerate(ART):
        if i == 6:
            print()
            continue
        padded = line.ljust(art_width)
        color = 93 if i < 6 else 96  # yellow hat, cyan glasses
        print(center(style(padded, 1, color)))


def print_title():
    print()
    print(center(style(TITLE, 1, 95)))
    print(center(style("\u2500" * (len(TITLE) + 6), 90)))
    print()


def show_loading():
    if not INTERACTIVE:
        return
    spinner = "\u280b\u2819\u2819\u2839\u2838\u283c\u2834\u2827\u2807\u280f"
    messages = [
        "wrestling with mortality",
        "consulting my therapist (she hung up)",
        "negotiating with the void",
        "second-guessing the universe",
        "achieving nothing through my work",
    ]
    start = time.time()
    frame = 0
    while time.time() - start < 2.1:
        msg = messages[(frame // 7) % len(messages)]
        glyph = spinner[frame % len(spinner)]
        line = "%s  %s..." % (style(glyph, 1, 93), style(msg, 90))
        plain_len = len(glyph) + 2 + len(msg) + 3
        pad = max(0, (TERM_WIDTH - plain_len) // 2)
        sys.stdout.write("\r\x1b[2K" + " " * pad + line)
        sys.stdout.flush()
        time.sleep(0.12)
        frame += 1
    sys.stdout.write("\r\x1b[2K")
    sys.stdout.flush()


def print_dread_meter():
    label = "EXISTENTIAL DREAD"
    target = 87
    bar_width = max(10, min(32, TERM_WIDTH - 32))

    def make_bar(pct):
        filled = int(bar_width * pct / 100)
        bar = "\u2588" * filled + "\u2591" * (bar_width - filled)
        if pct < 40:
            color = 46   # green
        elif pct < 70:
            color = 226  # yellow
        else:
            color = 196  # red
        return color256(bar, color)

    if INTERACTIVE:
        for pct in range(0, target + 1, 3):
            line = "%s  %s %3d%%" % (style(label, 1), make_bar(pct), pct)
            plain_len = len(label) + 2 + bar_width + 1 + 4
            pad = max(0, (TERM_WIDTH - plain_len) // 2)
            sys.stdout.write("\r\x1b[2K" + " " * pad + line)
            sys.stdout.flush()
            time.sleep(0.028)
        sys.stdout.write("\n")
    else:
        line = "%s  %s %3d%%" % (style(label, 1), make_bar(target), target)
        print(center(line))


def print_quote():
    lines = textwrap.wrap(QUOTE, CONTENT_WIDTH)
    inner = CONTENT_WIDTH + 2
    top = "\u2554" + "\u2550" * inner + "\u2557"
    bottom = "\u255a" + "\u2550" * inner + "\u255d"
    indent = " " * max(0, (TERM_WIDTH - (inner + 2)) // 2)

    print(indent + style(top, 1, 96))

    total_chars = sum(len(line) for line in lines)
    index = 0
    for line in lines:
        sys.stdout.write(indent + style("\u2551 ", 96))
        for ch in line:
            if ch == " ":
                sys.stdout.write(" ")
            else:
                t = index / max(1, total_chars - 1)
                color = PALETTE[int(t * (len(PALETTE) - 1) + 0.5)]
                sys.stdout.write(color256(ch, color, bold=True))
            sys.stdout.flush()
            if INTERACTIVE:
                time.sleep(random.uniform(0.010, 0.026))
                if ch in ",;.\u2014":
                    time.sleep(0.10)
            index += 1
        pad = " " * (CONTENT_WIDTH - len(line))
        sys.stdout.write(" " + pad + style("\u2551\n", 96))
        sys.stdout.flush()

    print(indent + style(bottom, 1, 96))

    attribution = ATTRIBUTION
    box_width = inner + 2
    start = max(0, (TERM_WIDTH - box_width) // 2 + box_width - len(attribution))
    sys.stdout.write(" " * start)
    for ch in attribution:
        sys.stdout.write(style(ch, 2, 90))
        sys.stdout.flush()
        if INTERACTIVE:
            time.sleep(0.012)
    sys.stdout.write("\n")


def print_footer():
    print()
    print(center(style(FOOTER, 2, 90)))


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    if INTERACTIVE and USE_COLOR:
        sys.stdout.write("\x1b[2J\x1b[H")

    print_art()
    print_title()
    show_loading()
    print_dread_meter()

    if INTERACTIVE:
        time.sleep(0.25)

    print()
    print_quote()
    print_footer()

    if INTERACTIVE:
        time.sleep(0.4)
    sys.stdout.flush()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
        print(center(style("(interrupted) the dread was interrupted \u2014 not cured.", 2, 90)))
        sys.exit(130)