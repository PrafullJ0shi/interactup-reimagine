"""Generate the streak-ladder state diagram (SVG) and its standalone review page.

Run:  python scripts/build_diagram.py
Writes docs/diagrams/streak-ladder.html and prints the inline SVG for index.html.
"""
from pathlib import Path

PAPER, INK, MUTED, SOFT = "#FBFAF6", "#1C1D21", "#4A4D55", "#62656D"
RULE_SOLID, ACCENT, TINT = "#8E8A80", "#A4321C", "rgba(164,50,28,0.07)"
SANS = "'IBM Plex Sans', system-ui, sans-serif"


def node(x, y, w, h, name, sub, focal=False):
    stroke = ACCENT if focal else INK
    fill = TINT if focal else PAPER
    cx = x + w // 2
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{PAPER}"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1"/>'
        f'<text x="{cx}" y="{y + 25}" fill="{INK}" font-size="15" font-weight="600" font-family="{SANS}" text-anchor="middle">{name}</text>'
        f'<text x="{cx}" y="{y + 43}" fill="{SOFT}" font-size="12" font-family="{SANS}" text-anchor="middle">{sub}</text>'
    )


def label(x, y, text, anchor="middle", color=SOFT):
    w = int(len(text) * 11 * 0.62) + 8
    rx = x - w // 2 if anchor == "middle" else (x - 4 if anchor == "start" else x - w + 4)
    return (
        f'<rect x="{rx}" y="{y - 11}" width="{w}" height="15" rx="2" fill="{PAPER}"/>'
        f'<text x="{x}" y="{y}" fill="{color}" font-size="11" font-family="{SANS}" text-anchor="{anchor}" letter-spacing="0.06em">{text}</text>'
    )


def svg(slug="streak-ladder"):
    W, H = 960, 320
    parts = [
        f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="{slug}-title {slug}-desc" '
        f'style="min-width:{W}px;max-width:none" xmlns="http://www.w3.org/2000/svg">',
        f'<title id="{slug}-title">InteractUp certificate streak ladder</title>',
        f'<desc id="{slug}-desc">Each win moves a member up one level from Newcomer through Bronze, Silver and Gold; '
        f'a loss pauses the streak but keeps the level, and the next win reclaims it.</desc>',
        '<defs>'
        f'<marker id="sl-arrow" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{MUTED}"/></marker>'
        f'<marker id="sl-arrow-accent" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{ACCENT}"/></marker>'
        '</defs>',
        f'<rect width="100%" height="100%" fill="{PAPER}"/>',
        # Region: ranked levels (painted first)
        f'<rect x="272" y="32" width="656" height="136" rx="6" fill="none" stroke="{RULE_SOLID}" stroke-width="1" stroke-dasharray="5,4"/>',
        f'<rect x="282" y="25" width="208" height="15" fill="{PAPER}"/>',
        f'<text x="288" y="37" fill="{SOFT}" font-size="11" font-weight="600" font-family="{SANS}" letter-spacing="0.08em">RANKED: LEVEL IS NEVER LOST</text>',
        # Arrows (before boxes)
        f'<line x1="46" y1="100" x2="70" y2="100" stroke="{MUTED}" stroke-width="1.2" marker-end="url(#sl-arrow)"/>',
        f'<line x1="216" y1="100" x2="294" y2="100" stroke="{MUTED}" stroke-width="1.2" marker-end="url(#sl-arrow)"/>',
        label(255, 88, "WIN"),
        f'<line x1="448" y1="100" x2="522" y2="100" stroke="{MUTED}" stroke-width="1.2" marker-end="url(#sl-arrow)"/>',
        label(486, 88, "WIN"),
        f'<line x1="676" y1="100" x2="750" y2="100" stroke="{MUTED}" stroke-width="1.2" marker-end="url(#sl-arrow)"/>',
        label(714, 88, "WIN"),
        # Loss -> paused, win -> reclaim (vertical, offset 56px apart)
        f'<line x1="572" y1="168" x2="572" y2="238" stroke="{ACCENT}" stroke-width="1.2" marker-end="url(#sl-arrow-accent)"/>',
        label(562, 206, "LOSS", anchor="end", color=ACCENT),
        f'<line x1="628" y1="240" x2="628" y2="170" stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="5,4" marker-end="url(#sl-arrow)"/>',
        label(638, 206, "NEXT WIN", anchor="start"),
        # Start dot
        f'<circle cx="40" cy="100" r="6" fill="{INK}"/>',
        # Nodes
        node(72, 72, 144, 56, "Newcomer", "loss: no change"),
        node(296, 72, 152, 56, "Bronze", "level 2, then 1"),
        node(524, 72, 152, 56, "Silver", "level 2, then 1"),
        node(752, 72, 152, 56, "Gold", "level 2, then 1 (max)"),
        node(500, 240, 200, 56, "Streak paused", "streak 0, level kept", focal=True),
        "</svg>",
    ]
    return "".join(parts)


PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Streak ladder diagram</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600&display=swap">
<style>
body{{margin:0;background:{paper};color:{ink};font-family:'IBM Plex Sans',system-ui,sans-serif;padding:32px}}
.wrap{{overflow-x:auto}}
</style></head><body>
<h1 style="font-size:20px;font-weight:600;margin:0 0 16px">Certificate streak ladder</h1>
<div class="wrap">{svg}</div>
</body></html>
"""

if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    s = svg()
    (root / "docs" / "diagrams" / "streak-ladder.html").write_text(PAGE.format(svg=s, paper=PAPER, ink=INK), encoding="utf-8")
    (root / "docs" / "diagrams" / "streak-ladder.svg.txt").write_text(s, encoding="utf-8")
    print(f"wrote docs/diagrams/streak-ladder.html ({len(s)} bytes of SVG)")
