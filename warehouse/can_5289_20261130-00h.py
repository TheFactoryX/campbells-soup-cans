"""
Campbell's Soup Can #5289
Produced: 2026-11-30 00:17:59
Worker: Baidu: ERNIE-5.5-Flash-Preview (free) (baidu/ernie-5.5-flash-preview:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ✅

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

import os
import re
import shutil
import sys
import textwrap
import time

ESC = "\033["
RESET = f"{ESC}0m"
HIDE_CURSOR = f"{ESC}?25l"
SHOW_CURSOR = f"{ESC}?25h"

ART = [
    "          .-''''''-.",
    "         /  .-  -.  \\",
    "        |  (  ?  )  |",
    "         \\  '-  -'  /",
    "          '-.....-.'",
    "             /\\",
    "            /__\\",
]
ART_COLORS = [205, 213, 219, 229, 117, 159, 183]


def c256(n):
    return f"{ESC}38;5;{n}m"


def clear():
    sys.stdout.write(f"{ESC}2J{ESC}H")
    sys.stdout.flush()


def enable_vt():
    if os.name == "nt":
        try:
            import ctypes
            kernel32 = ctypes.windll.kernel32
            kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
        except Exception:
            os.system("")


def term_cols():
    try:
        return max(20, shutil.get_terminal_size((80, 24)).columns)
    except Exception:
        return 80


def color_art_line(line, col, qcol):
    parts = line.split("?")
    if len(parts) == 1:
        return f"{ESC}38;5;{col}m{line}{RESET}"
    out = f"{ESC}38;5;{col}m{parts[0]}{RESET}"
    for part in parts[1:]:
        out += f"{ESC}38;5;{qcol}m?{RESET}{ESC}38;5;{col}m{part}{RESET}"
    return out


def render_prefix(line, colors, n):
    n = max(0, min(n, len(line)))
    if n == 0:
        return "", 0
    parts = []
    i = 0
    while i < n:
        col = colors[i]
        j = i + 1
        while j < n and colors[j] == col:
            j += 1
        chunk = line[i:j]
        if col is None:
            parts.append(chunk)
        else:
            parts.append(f"{ESC}38;5;{col}m{chunk}{RESET}")
        i = j
    return "".join(parts), n


def build_box(data, box_w, typed_line_idx, typed_char, blink):
    inner_w = box_w - 4
    top = (
        f"{ESC}38;5;205m╭{RESET}"
        + f"{ESC}38;5;93m{'─' * (box_w - 2)}{RESET}"
        + f"{ESC}38;5;205m╮{RESET}"
    )
    bottom = (
        f"{ESC}38;5;205m╰{RESET}"
        + f"{ESC}38;5;93m{'─' * (box_w - 2)}{RESET}"
        + f"{ESC}38;5;205m╯{RESET}"
    )
    content_lines = []
    all_done = typed_line_idx >= len(data)

    for i, (line, colors) in enumerate(data):
        if i < typed_line_idx or all_done:
            content, vis = render_prefix(line, colors, len(line))
        elif i == typed_line_idx:
            content, vis = render_prefix(line, colors, typed_char)
        else:
            content, vis = "", 0

        if all_done and blink and i == len(data) - 1 and vis < inner_w:
            content += f"{ESC}38;5;229m▌{RESET}"
            vis += 1

        pad = inner_w - vis
        if pad < 0:
            pad = 0

        content_lines.append(
            f"{ESC}38;5;205m│{RESET} {content}{' ' * pad} {ESC}38;5;205m│{RESET}"
        )

    return [top] + content_lines + [bottom]


def draw_scene(data, box_w, typed_line_idx, typed_char, blink, frame):
    clear()
    cols = term_cols()
    print()

    bob = (frame // 10) % 2
    for i, line in enumerate(ART):
        pad = max(0, (cols - len(line)) // 2 + (bob if i < 4 else 0))
        col = ART_COLORS[i % len(ART_COLORS)]
        qcol = 229 if (frame // 3) % 2 == 0 else 93
        print(" " * pad + color_art_line(line, col, qcol))

    print()

    box = build_box(data, box_w, typed_line_idx, typed_char, blink)
    pad = max(0, (cols - box_w) // 2)
    for line in box:
        print(" " * pad + line)

    print()


def main():
    enable_vt()
    clear()
    sys.stdout.write(HIDE_CURSOR)
    sys.stdout.flush()

    quote = (
        "“I used to worry about death, but then I realized the real horror is "
        "that I’m already a supporting character in my own life, and my agent "
        "keeps asking for a rewrite.”"
    )

    cols = term_cols()
    box_w = min(max(26, cols - 2), 78)
    inner_w = box_w - 4

    lines = textwrap.wrap(
        quote,
        width=inner_w,
        break_long_words=False,
        break_on_hyphens=False,
    )

    palette = [205, 213, 219, 229, 117, 159, 183, 222, 198, 93]
    data = []
    word_idx = 0

    for line in lines:
        colors = [None] * len(line)
        for m in re.finditer(r"\S+", line):
            for i in range(m.start(), m.end()):
                colors[i] = palette[word_idx % len(palette)]
            word_idx += 1
        data.append((line, colors))

    if not data:
        data = [("...", [None, None, None])]

    frame = 0
    typed_line_idx = 0
    typed_char = 0

    while typed_line_idx < len(data):
        draw_scene(data, box_w, typed_line_idx, typed_char, False, frame)
        frame += 1

        if typed_char < len(data[typed_line_idx][0]):
            typed_char += 1
            time.sleep(0.012)
        else:
            time.sleep(0.12)
            typed_line_idx += 1
            typed_char = 0

    end_time = time.time() + 2.2
    blink = True

    while time.time() < end_time:
        draw_scene(data, box_w, len(data), 0, blink, frame)
        frame += 1
        blink = not blink
        time.sleep(0.42)

    draw_scene(data, box_w, len(data), 0, False, frame)
    sys.stdout.write(SHOW_CURSOR)
    sys.stdout.flush()


if __name__ == "__main__":
    main()