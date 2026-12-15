"""Rebuild stack.svg, the single tech row, from the icons in the full-*.svg sheets."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# (label, source sheet, position in that sheet)
ICONS = [
    ("Python", "full-languages.svg", 0),
    ("C++", "full-languages.svg", 4),
    ("C", "full-languages.svg", 5),
    ("TypeScript", "full-languages.svg", 1),
    ("Swift", "full-languages.svg", 6),
    ("React", "full-frameworks.svg", 2),
    ("Docker", "full-platforms.svg", 2),
    ("Raspberry Pi", "full-platforms.svg", 5),
]


def icons(sheet):
    body = (ROOT / sheet).read_text().split(">", 1)[1]
    return re.findall(r"<svg\b.*?</svg>", body, re.S)


parts = []
for i, (_, sheet, pos) in enumerate(ICONS):
    tag, rest = icons(sheet)[pos].split(">", 1)
    parts.append(re.sub(r'\sx="[^"]*"', "", tag) + f' x="{i * 56}">' + rest)
label = ", ".join(name for name, _, _ in ICONS)
width = len(ICONS) * 56 - 8
(ROOT / "stack.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="48" viewBox="0 0 {width} 48" '
    f'role="img" aria-label="{label}"><title>{label}</title>{"".join(parts)}</svg>\n'
)
