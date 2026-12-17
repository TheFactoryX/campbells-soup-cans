"""
Campbell's Soup Can #5324
Produced: 2026-12-17 21:14:44
Worker: Z.ai: GLM Latest (free) (~z-ai/glm-latest:free)
Employment: Volunteer
Flavor: Woody Allen Philosophy
Quality: ❌ (missing print)

Made by Machine #0 - Production Line 0
Like Warhol's soup cans - same but different.
Each can is the same flavor, made by different hands.
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
═══════════════════════════════════════════════════════════════
         M I D N I G H T   I N   T H E   T E R M I N A L
      a very anxious picture company presents one (1) quote
         in glorious neuroticolor · zero resolutions
═══════════════════════════════════════════════════════════════

   pure python · standard library only · ctrl+c to flee early
"""

import os
import random
import re
import shutil
import sys
import textwrap
import time

# --------------------------------------------------------------- stagecraft

try:
    os.system("")                                # coax old Windows into ANSI
except Exception:
    pass

try:
    sys.stdout.reconfigure(errors="replace")     # never crash on odd consoles
except Exception:
    pass

TTY = sys.stdout.isatty()
TERM_W = max(40, min(64, shutil.get_terminal_size(fallback=(64, 30)).columns))


def E(seq):
    """An ANSI escape. Politely empty if the terminal can't take a joke."""
    return "\033[" + seq if TTY else ""


RESET, BOLD, DIM, ITALIC = E("0m"), E("1m"), E("2m"), E("3m")
GRAY, RED, GREEN, GOLD, BLUE, MAGENTA, CYAN, WHITE = (
    E("90m"), E("91m"), E("92m"), E("93m"),
    E("94m"), E("95m"), E("96m"), E("97m"))


def paint(text, *styles):
    return "".join(styles) + text + RESET if TTY else text


ANSI_RE = re.compile(r"\033\[[0-9;?]*[a-zA-Z]")


def vlen(text):
    """Visible length. (ANSI codes are backstage crew. You never see them.)"""
    return len(ANSI_RE.sub("", text))


def center(text):
    return " " * max(0, (TERM_W - vlen(text)) // 2) + text


def emit(text=""):
    sys.stdout.write(text)
    sys.stdout.flush()


def say(text=""):
    emit(text + "\n")


def wait(sec):
    if TTY:
        time.sleep(sec)


def typewriter(text, style="", speed=0.022):
    """Types like someone who rehearsed this in the shower that morning."""
    emit(style)
    for ch in text:
        emit(ch)
        if not TTY:
            continue
        if ch in ".!?":
            time.sleep(speed * 14)                          # dramatic pause
        elif ch in ",;":
            time.sleep(speed * 6)                           # anxious comma
        elif ch == " ":
            time.sleep(speed * 0.4)
        else:
            time.sleep(speed * (0.5 + random.random()))     # human jitter
    emit(RESET)


def typed_center(text, style="", speed=0.02):
    emit(" " * max(0, (TERM_W - len(text)) // 2))
    typewriter(text, style, speed)
    emit("\n")


# ------------------------------------------------------------ opening titles

def ornament():
    return center(paint(("· ─ " * 12)[:44], GRAY))


def opening_titles():
    emit("\n")
    say(center(paint("A VERY ANXIOUS PICTURE COMPANY presents", GRAY + ITALIC)))
    wait(0.4)
    say(ornament())
    say(center(paint("M I D N I G H T   I N   T H E", BOLD + GOLD)))
    say(center(paint("T E R M I N A L", BOLD + GOLD)))
    say(ornament())
    wait(0.3)
    say(center(paint("one (1) quote · in glorious neuroticolor · rated R, for Reality",
                     GRAY + ITALIC)))
    emit("\n")
    wait(0.4)


def scene_heading():
    say(center(paint("INT. THE ABYSS - NIGHT", BOLD + WHITE)))
    say(center(paint("(vast. dark. judging us quietly.)", GRAY + ITALIC)))
    wait(0.5)


# ---------------------------------------------------------------- the abyss

ABYSS_H = 9
EYE_Y = 2
EYES = {
    "open":  [".---.        .---.", "| 0 |        | 0 |", "'---'        '---'"],
    "left":  [".---.        .---.", "|0  |        |0  |", "'---'        '---'"],
    "right": [".---.        .---.", "|  0|        |  0|", "'---'        '---'"],
    "blink": [".---.        .---.", "|___|        |___|", "'---'        '---'"],
}
EYE_W = len(EYES["open"][0])
EYE_X = (TERM_W - EYE_W) // 2

STARS = [(".", GRAY, 10), ("·", GRAY, 6), ("*", BLUE, 3),
         ("+", CYAN, 2), ("o", WHITE, 1), ("°", CYAN, 1)]


def new_star():
    r = random.uniform(0, sum(w for _, _, w in STARS))
    for ch, col, w in STARS:
        r -= w
        if r <= 0:
            return ch, col
    return STARS[0][0], STARS[0][1]


def fresh_grid(density=0.05):
    return [[new_star() if random.random() < density else None
             for _ in range(TERM_W)] for _ in range(ABYSS_H)]


def twinkle(grid, n=24):
    """Stars are born. Stars die. Nobody sends a card."""
    for _ in range(n):
        y, x = random.randrange(ABYSS_H), random.randrange(TERM_W)
        if grid[y][x]:
            grid[y][x] = None
        elif random.random() < 0.6:
            grid[y][x] = new_star()


def eye_overlay(art, style):
    return {(EYE_Y + i, EYE_X + j): (ch, style)
            for i, row in enumerate(art)
            for j, ch in enumerate(row) if ch != " "}


def render_abyss(grid, overlay):
    rows = []
    for y in range(ABYSS_H):
        cells = []
        for x in range(TERM_W):
            if (y, x) in overlay:
                ch, st = overlay[(y, x)]
            elif grid[y][x]:
                ch, st = grid[y][x]
            else:
                cells.append(" ")
                continue
            cells.append(st + ch + RESET)
        rows.append("".join(cells))
    return "\n".join(rows)


def play_abyss():
    grid = fresh_grid()
    drawn = [False]

    def draw(text):
        if TTY:
            if drawn[0]:
                emit(E(f"{ABYSS_H}A"))        # rewind the sky, redraw it
            emit(text + "\n")
            drawn[0] = True
        elif not drawn[0]:
            emit(text + "\n")
            drawn[0] = True

    if TTY:
        for _ in range(12):                  # act i: innocent stargazing
            twinkle(grid)
            draw(render_abyss(grid, {}))
            wait(0.07)
        # act ii: it gazes back. of course it does.
        for look, style, pause in [
            ("open",  GRAY,       0.22),
            ("open",  CYAN + BOLD, 0.45),     # a startled silence
            ("left",  CYAN + BOLD, 0.14),     # it glances around awkwardly
            ("open",  CYAN + BOLD, 0.14),
            ("right", CYAN + BOLD, 0.14),
            ("open",  CYAN + BOLD, 0.30),
            ("blink", CYAN + BOLD, 0.13),     # one nervous blink
            ("open",  CYAN + BOLD, 0.0),
        ]:
            twinkle(grid, 10)
            draw(render_abyss(grid, eye_overlay(EYES[look], style)))
            wait(pause)
    else:
        twinkle(grid, 60)
        draw(render_abyss(grid, eye_overlay(EYES["open"], CYAN + BOLD)))


# ----------------------------------------------------------------- the quote

QUOTE = ("I gazed into the abyss, and the abyss gazed back at me. "
         "Frankly, it's the most stable relationship I've ever had.")

BOX_W = min(50, TERM_W - 8)
BOX_PAD = (TERM_W - BOX_W) // 2
INNER_W = BOX_W - 8


def box_frame(lines, style=GRAY):
    """A dignified frame for an undignified thought."""
    top = " " * BOX_PAD + paint("╔" + "═" * (BOX_W - 2) + "╗", style)
    bottom = " " * BOX_PAD + paint("╚" + "═" * (BOX_W - 2) + "╝", style)
    rows = [top]
    for l in lines:
        rows.append(" " * BOX_PAD + paint("║", style) + "   " + l
                    + " " * (INNER_W - vlen(l)) + "   " + paint("║", style))
    rows.append(bottom)
    return rows


def present_quote():
    lines = textwrap.wrap(QUOTE, INNER_W)
    lines[0] = '"' + lines[0]
    lines[-1] += '"'
    padded = [""] + lines + [""]

    if TTY:
        for row in box_frame([""] * len(padded)):    # an empty stage. ominous.
            emit(row + "\n")
        wait(0.45)                                   # ...beat...
        emit(E(f"{len(padded) + 1}A"))               # climb inside the frame
        for i, l in enumerate(padded):
            if l:
                emit(E(f"{BOX_PAD + 5}G"))           # walk to the text column
                typewriter(l, BOLD + GOLD)
            if i < len(padded) - 1:
                emit(E("1B"))
        emit(E("2B") + "\r")                         # climb back out

        def flash(frame_style):                      # the frame gasps in gold
            rows = box_frame([paint(l, BOLD + GOLD) if l else "" for l in padded],
                             frame_style)
            emit(E(f"{len(padded) + 2}A"))
            for row in rows:
                emit(row + "\n")

        wait(0.25)
        flash(GOLD)                                   # applause!
        wait(0.30)
        flash(GRAY)                                   # composure. it's fine.
    else:
        for row in box_frame(padded):
            emit(row + "\n")


def attribution():
    emit("\n")
    name = "-- Woody Allen"
    edge = BOX_PAD + BOX_W                # line him up with the box's right edge
    emit(" " * max(0, edge - len(name)) + paint(name, BOLD + WHITE) + "\n")
    wait(0.35)
    say(center(paint("(his therapist declined to comment)", GRAY + ITALIC)))
    emit("\n")


# ---------------------------------------------------------------- the credits

CREDITS = [
    ("DIRECTED BY", "Existential Dread"),
    ("PRODUCED BY", "Unresolved Issues"),
    ("MUSIC", "Klezmer, But Sobbing"),
    ("SPECIAL THANKS", "My Analyst (still billing by the hour)"),
]


def roll_credits():
    width = max(len(a) + len(b) for a, b in CREDITS) + 10
    for label, value in CREDITS:
        dots = "." * max(3, width - len(label) - len(value) - 2)
        say(center(paint(f"{label} {dots} {value}", GRAY)))
        wait(0.35)


def the_end():
    emit("\n")
    word = "F I N ?"                    # even the ending needs a second opinion
    on = paint(word, BOLD + GOLD)
    off = " " * len(word)
    if TTY:
        emit(center(on))
        for i in range(6):
            wait(0.34)
            emit("\r" + center(off if i % 2 == 0 else on))
        emit("\n")
    else:
        say(center(on))
    say(center(paint("(french for 'the end'. my therapist hates it here.)",
                     GRAY + ITALIC)))


# ------------------------------------------------- post-credit plot twist --

GLASSES = [
    ".-----.       .-----.",
    "|  0  |       |  0  |",
    "'-----'       '-----'",
    "      \\_______/      ",
]


def post_credit_scene():
    emit("\n")
    wait(0.5)
    for row in GLASSES:
        say(center(paint(row, CYAN)))
    emit("\n")
    typed_center("plot twist: the abyss was his glasses the whole time.",
                 GRAY + ITALIC, 0.014)
    typed_center("he has been gazing, nervously, into himself.",
                 GRAY + ITALIC, 0.014)


# ------------------------------------------------------------------ curtain

def main():
    emit(E("2J") + E("H") + E("?25l"))   # house lights down, hide the stagehand
    try:
        opening_titles()
        scene_heading()
        play_abyss()
        emit("\n")
        typed_center("...it's staring back. okay. okay. say something profound.",
                     GRAY + ITALIC, 0.014)
        emit("\n")
        wait(0.4)
        present_quote()
        attribution()
        roll_credits()
        the_end()
        post_credit_scene()
        emit("\n")
        say(center(paint("(returning you now to your regularly scheduled dread)",
                          GRAY + ITALIC)))
    finally:
        emit(E("?25h"))                  # release the stagehand


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        say()
        say(paint("[you fled the abyss. it understood. frankly, it's relieved.]",
                  GRAY + ITALIC))
        emit(E("?25h"))