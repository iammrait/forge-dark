#!/usr/bin/env python3
"""Generate Forge Dark demo screenshots (1200x720)."""
from __future__ import annotations

import math
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
BG = "#0d1117"
GUTTER = "#010409"
LINE_HL = "#161b22"
GUTTER_FG = "#6e7681"
TEXT = "#e6edf3"
MUTED = "#8b949e"
KEYWORD = "#ff7b72"
STRING = "#a5d6ff"
FUNC = "#d2a8ff"
TYPE = "#ffa657"
NUMBER = "#79c0ff"
COMMENT = "#8b949e"
OP = "#ff7b72"
TAG = "#7ee787"
ATTR = "#79c0ff"
LINK = "#58a6ff"
BORDER = "#30363d"

W, H = 1200, 720
GUTTER_W = 56
LINE_H = 28
FONT_SIZE = 17


def fonts(size: int):
    d = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
    out = {}
    for kind, names in {
        "regular": ["consola.ttf", "CascadiaMono.ttf"],
        "bold": ["consolab.ttf"],
        "italic": ["consolai.ttf"],
    }.items():
        path = next((d / n for n in names if (d / n).is_file()), None)
        out[kind] = ImageFont.truetype(str(path), size) if path else ImageFont.load_default()
    return out


def pick(fs, bold=False, italic=False):
    if bold:
        return fs["bold"]
    if italic:
        return fs["italic"]
    return fs["regular"]


def tw(draw, text, font):
    return float(draw.textlength(text, font=font)) if hasattr(draw, "textlength") else 40.0


def draw_segs(draw, fs, x, y, segs):
    cx = x
    for text, color, bold, italic in segs:
        f = pick(fs, bold, italic)
        draw.text((cx, y), text, fill=color, font=f)
        cx += tw(draw, text, f)


def canvas(hl: int | None, n: int):
    im = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(im)
    draw.rectangle([0, 0, GUTTER_W - 1, H - 1], fill=GUTTER)
    draw.line([(GUTTER_W, 0), (GUTTER_W, H)], fill=BORDER)
    fs = fonts(FONT_SIZE)
    top = 48
    for i in range(n):
        y = top + i * LINE_H
        if hl is not None and i == hl:
            draw.rectangle([GUTTER_W, y - 2, W - 1, y + LINE_H - 4], fill=LINE_HL)
        num = str(i + 1).rjust(3)
        f = pick(fs)
        draw.text((GUTTER_W - 12 - tw(draw, num, f), y), num, fill=GUTTER_FG, font=f)
    return im, draw, fs, top


def title_bar(draw, label):
    try:
        f = ImageFont.truetype(str(Path(os.environ["WINDIR"]) / "Fonts" / "segoeui.ttf"), 13)
    except Exception:
        f = ImageFont.load_default()
    draw.text((14, 14), label, fill=MUTED, font=f)


def typescript():
    lines = [
        [("import ", KEYWORD, False, False), ("{ ", TEXT, False, False), ("shipPR", FUNC, False, False), (" } ", TEXT, False, False), ("from ", KEYWORD, False, False), ('"', STRING, False, False), ("./forge", STRING, False, False), ('"', STRING, False, False), (";", TEXT, False, False)],
        [],
        [("export ", KEYWORD, False, False), ("async ", KEYWORD, False, False), ("function ", KEYWORD, False, False), ("reviewDiff", FUNC, False, False), ("(", TEXT, False, False), ("path", TYPE, False, True), (": ", TEXT, False, False), ("string", TYPE, False, False), ("): ", TEXT, False, False), ("Promise", TYPE, False, False), ("<", OP, False, False), ("boolean", TYPE, False, False), ("> ", TEXT, False, False), ("{", TEXT, False, False)],
        [("  ", TEXT, False, False), ("const ", KEYWORD, False, False), ("depth ", TEXT, False, False), ("= ", OP, False, False), ("3", NUMBER, False, False), (";", TEXT, False, False), ("  ", TEXT, False, False), ("// forge floor", COMMENT, False, True)],
        [("  ", TEXT, False, False), ("if ", KEYWORD, False, False), ("(", TEXT, False, False), ("!path", TEXT, False, False), (".", OP, False, False), ("length", TEXT, False, False), (") ", TEXT, False, False), ("return ", KEYWORD, False, False), ("false", KEYWORD, False, False), (";", TEXT, False, False)],
        [("  ", TEXT, False, False), ("return ", KEYWORD, False, False), ("shipPR", FUNC, False, False), ("(", TEXT, False, False), ("path", TYPE, False, True), (");", TEXT, False, False)],
        [("}", TEXT, False, False)],
    ]
    im, draw, fs, top = canvas(3, 12)
    title_bar(draw, "TypeScript — Forge Dark")
    x0 = float(GUTTER_W + 14)
    for i, segs in enumerate(lines):
        if segs:
            draw_segs(draw, fs, x0, float(top + i * LINE_H), segs)
    im.save(ROOT / "typescript.png")


def markdown():
    lines = [
        [("# ", KEYWORD, False, False), ("Forge Dark notes", TEXT, True, False)],
        [("Soft ", TEXT, False, False), ("*steel*", TYPE, False, True), (" and ", TEXT, False, False), ("**clear diffs**", TEXT, True, False), (".", TEXT, False, False)],
        [("See ", TEXT, False, False), ("[homepage]", LINK, False, False), ("(", TEXT, False, False), ("https://mrait.ca/forge-dark", LINK, False, False), (")", TEXT, False, False)],
        [],
        [("```", FUNC, False, False), ("ts", STRING, False, False)],
        [("const ", KEYWORD, False, False), ("theme ", TEXT, False, False), ("= ", OP, False, False), ('"', STRING, False, False), ("forge-dark", STRING, False, False), ('"', STRING, False, False), (";", TEXT, False, False)],
        [("```", FUNC, False, False)],
    ]
    im, draw, fs, top = canvas(None, 12)
    title_bar(draw, "Markdown — Forge Dark")
    x0 = float(GUTTER_W + 14)
    for i, segs in enumerate(lines):
        if segs:
            draw_segs(draw, fs, x0, float(top + i * LINE_H), segs)
    im.save(ROOT / "markdown.png")


def html():
    lines = [
        [("<", MUTED, False, False), ("section", TAG, False, False), (" ", TEXT, False, False), ("class", ATTR, False, False), ('="', MUTED, False, False), ("forge", STRING, False, False), ('"', MUTED, False, False), (">", MUTED, False, False)],
        [("  ", TEXT, False, False), ("<", MUTED, False, False), ("h1", TAG, False, False), (">", MUTED, False, False), ("Ship at night", TEXT, False, False), ("</", MUTED, False, False), ("h1", TAG, False, False), (">", MUTED, False, False)],
        [("  ", TEXT, False, False), ("<", MUTED, False, False), ("p", TAG, False, False), (" ", TEXT, False, False), ("id", ATTR, False, False), ('="', MUTED, False, False), ("lane", STRING, False, False), ('"', MUTED, False, False), (">", MUTED, False, False), ("PR-ready dark chrome.", TEXT, False, False), ("</", MUTED, False, False), ("p", TAG, False, False), (">", MUTED, False, False)],
        [("</", MUTED, False, False), ("section", TAG, False, False), (">", MUTED, False, False)],
    ]
    im, draw, fs, top = canvas(1, 10)
    title_bar(draw, "HTML — Forge Dark")
    x0 = float(GUTTER_W + 14)
    for i, segs in enumerate(lines):
        draw_segs(draw, fs, x0, float(top + i * LINE_H), segs)
    im.save(ROOT / "html.png")


def main():
    typescript()
    markdown()
    html()
    print(f"Wrote PNGs to {ROOT}")


if __name__ == "__main__":
    main()
