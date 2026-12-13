#!/usr/bin/env python3
"""Draw the banner and the "chip to robot" strip on this profile page.

They follow the Kokeb Labs organization pages (kokeb-labs/.github, brand/profile_art.py): the same colours, star
and mark, in a light and a dark version, so this page and the organization pages look like one family.

    python3 tools/profile_art.py            write assets/profile/*.svg
    python3 tools/profile_art.py --check    exit 1 if a file in assets/profile/ differs from what would be written

Standard library only.
"""

from __future__ import annotations

import argparse
import random
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
MARKS = ROOT / "assets" / "brand"
OUT = ROOT / "assets" / "profile"
FONT = "Inter, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"

# Colour tokens of the Kokeb Labs brand.
NIGHT, INK, STAR, COPPER, TEAL, PAPER, MIST = (
    "#0E1726", "#1B2A41", "#F4B942", "#D9773B", "#2BB3A3", "#FAF7F0", "#C9D3E0")

THEMES = {
    "light": {"bg": PAPER, "edge": "#E7DFD0", "title": NIGHT, "text": INK, "muted": "#5B6678",
              "accent": "#9A4A17", "line": "#B9C2CF", "dot": "#8C97A8", "node": NIGHT, "mark": "mark.svg",
              "here": COPPER, "glow": "#F3E3D3"},
    "dark": {"bg": NIGHT, "edge": INK, "title": PAPER, "text": MIST, "muted": "#8E9BB0",
             "accent": STAR, "line": "#33445E", "dot": "#56677F", "node": STAR, "mark": "mark-dark.svg",
             "here": COPPER, "glow": "#1F2D44"},
}

NAME = "Nebiyu Tadesse"
TAGLINE = "I build robots and the embedded systems inside them."

# The strip: the path a project travels through the Kokeb Labs organizations, left to right.
STEPS = [
    ("Drivers", ["Talk to", "the chip"]),
    ("Boards", ["Carry it on", "open hardware"]),
    ("Platform", ["Run the device", "and its fleet"]),
    ("HIL", ["Prove it on", "real hardware"]),
    ("Robotics", ["Put it", "in motion"]),
]


def star_path(cx: float, cy: float, r: float, pinch: float = 0.16) -> str:
    """A four-point star like the mark's, with curved sides."""
    k = r * pinch
    return (f"M{cx:.1f},{cy - r:.1f} Q{cx + k:.1f},{cy - k:.1f} {cx + r:.1f},{cy:.1f} "
            f"Q{cx + k:.1f},{cy + k:.1f} {cx:.1f},{cy + r:.1f} Q{cx - k:.1f},{cy + k:.1f} {cx - r:.1f},{cy:.1f} "
            f"Q{cx - k:.1f},{cy - k:.1f} {cx:.1f},{cy - r:.1f} Z")


def mark(theme: dict, x: float, y: float, size: float) -> str:
    """The Kokeb Labs mark from assets/brand/, placed at (x, y) and scaled to `size` pixels."""
    svg = (MARKS / theme["mark"]).read_text(encoding="utf-8")
    inner = re.search(r"<g[^>]*>(.*)</g>", svg, re.S).group(1)
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({size / 512:.4f})">{inner}</g>'


def starfield(t: dict, w: int, h: int, seed: int, count: int, keep_out: tuple[float, float, float, float]) -> str:
    """A quiet field of small stars, the same every run, kept clear of the text area."""
    rnd = random.Random(seed)
    parts = []
    x0, y0, x1, y1 = keep_out
    placed = 0
    while placed < count:
        x, y = rnd.uniform(20, w - 20), rnd.uniform(16, h - 16)
        if x0 <= x <= x1 and y0 <= y <= y1:
            continue
        placed += 1
        r = rnd.choice([1.2, 1.6, 2.0, 2.4])
        op = rnd.choice([0.35, 0.5, 0.65])
        if rnd.random() < 0.18:
            parts.append(f'<path d="{star_path(x, y, r * 3.2)}" fill="{t["accent"]}" opacity="{op}"/>')
        else:
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{t["dot"]}" opacity="{op}"/>')
    return "".join(parts)


def svg_open(w: int, h: int, label: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}"><title>{escape(label)}</title>')


def card(t: dict, w: int, h: int) -> str:
    return (f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="22" fill="{t["bg"]}" stroke="{t["edge"]}" '
            'stroke-width="2"/>')


def banner(theme_name: str) -> str:
    t = THEMES[theme_name]
    w, h = 1280, 320
    out = [svg_open(w, h, f"{NAME}, founder of Kokeb Labs. {TAGLINE}"), card(t, w, h)]
    out.append(starfield(t, w, h, seed=sum(map(ord, NAME)), count=46, keep_out=(40, 40, 1010, 290)))
    out.append(f'<path d="{star_path(1182, 168, 176, 0.14)}" fill="none" stroke="{t["accent"]}" stroke-width="2" '
               'opacity="0.24"/>')
    out.append(f'<path d="{star_path(1182, 168, 106, 0.14)}" fill="none" stroke="{t["here"]}" stroke-width="2" '
               'opacity="0.3"/>')
    out.append(mark(t, 64, 70, 180))
    tx = 278
    out.append(f'<text x="{tx + 2}" y="112" font-family="{FONT}" font-size="20" font-weight="600" '
               f'fill="{t["accent"]}" letter-spacing="5">FOUNDER · KOKEB LABS</text>')
    out.append(f'<text x="{tx}" y="186" font-family="{FONT}" font-size="72" font-weight="700" '
               f'fill="{t["title"]}" letter-spacing="-1">{escape(NAME)}</text>')
    out.append(f'<text x="{tx + 2}" y="232" font-family="{FONT}" font-size="25" fill="{t["text"]}">'
               f'{escape(TAGLINE)}</text>')
    out.append("</svg>")
    return "".join(out) + "\n"


def strip(theme_name: str) -> str:
    t = THEMES[theme_name]
    w, h = 1280, 430
    names = ", ".join(s for s, _ in STEPS)
    label = (f"How a project travels through Kokeb Labs, from a chip to a robot: {names}, "
             "all built on the standard and shared tools of Kokeb Labs.")
    out = [svg_open(w, h, label), card(t, w, h)]
    out.append(starfield(t, w, h, seed=11, count=22, keep_out=(60, 40, 1220, 400)))
    out.append(f'<text x="{w / 2}" y="66" text-anchor="middle" font-family="{FONT}" font-size="20" '
               f'font-weight="600" fill="{t["accent"]}" letter-spacing="5">FROM A CHIP TO A ROBOT</text>')
    x0, x1, y = 160, 1120, 150
    step = (x1 - x0) / (len(STEPS) - 1)
    out.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{t["line"]}" stroke-width="2" '
               'stroke-dasharray="2 10" stroke-linecap="round"/>')
    for i, (name, caption) in enumerate(STEPS):
        x = x0 + i * step
        last = i == len(STEPS) - 1
        out.append(f'<circle cx="{x:.1f}" cy="{y}" r="44" fill="{t["glow"]}" opacity="0.7"/>')
        out.append(f'<path d="{star_path(x, y, 28)}" fill="{t["here"] if last else t["node"]}"/>')
        out.append(f'<text x="{x:.1f}" y="{y + 82}" text-anchor="middle" font-family="{FONT}" font-size="28" '
                   f'font-weight="700" fill="{t["title"]}">{escape(name)}</text>')
        for j, line in enumerate(caption):
            out.append(f'<text x="{x:.1f}" y="{y + 112 + j * 24}" text-anchor="middle" font-family="{FONT}" '
                       f'font-size="20" fill="{t["muted"]}">{escape(line)}</text>')
    # The home organization runs under every step: one standard and the shared tools.
    by = 368
    out.append(f'<rect x="{x0 - 70}" y="{by - 30}" width="{x1 - x0 + 140}" height="52" rx="26" '
               f'fill="{t["glow"]}" opacity="0.8"/>')
    out.append(mark(t, x0 - 52, by - 26, 44))
    out.append(f'<text x="{w / 2}" y="{by + 4}" text-anchor="middle" font-family="{FONT}" font-size="21" '
               f'fill="{t["text"]}">Kokeb Labs: one engineering standard and shared tools under every step</text>')
    out.append("</svg>")
    return "".join(out) + "\n"


def files() -> dict[str, str]:
    result = {}
    for theme in THEMES:
        suffix = "" if theme == "light" else ".dark"
        result[f"banner{suffix}.svg"] = banner(theme)
        result[f"chip-to-robot{suffix}.svg"] = strip(theme)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="fail if assets/profile/ is not up to date")
    args = parser.parse_args()
    wanted = files()
    if args.check:
        stale = [n for n, text in wanted.items()
                 if not (OUT / n).exists() or (OUT / n).read_text(encoding="utf-8") != text]
        for name in stale:
            print(f"assets/profile/{name} is out of date; run python3 tools/profile_art.py", file=sys.stderr)
        return 1 if stale else 0
    OUT.mkdir(parents=True, exist_ok=True)
    for name, text in wanted.items():
        (OUT / name).write_text(text, encoding="utf-8")
    print(f"wrote {len(wanted)} files to assets/profile/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
