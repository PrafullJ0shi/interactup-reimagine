"""Build index.html and immersion.html from data/*.json and the page templates in src/.

Run:  python scripts/build.py
Only the Python standard library is needed.
"""
import html, json, math, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "data/site.json").read_text(encoding="utf-8"))
ARCHIVE = json.loads((ROOT / "data/archive.json").read_text(encoding="utf-8"))
IMM = json.loads((ROOT / "data/immersion.json").read_text(encoding="utf-8"))
e = lambda s: html.escape(s, quote=True)


def ext(url, text, cls="go", label=None):
    al = f' aria-label="{e(label)}"' if label else ""
    return f'<a class="{cls}" href="{e(url)}" rel="noopener"{al}>{e(text)}</a>'


def dial():
    """Fig. 1: a 30-second dial, one tick per second, a numeral every five."""
    c, r = 140, 106
    out = []
    for s in range(30):
        a = math.radians(s * 12 - 90)
        major = s % 5 == 0
        r1 = r - (14 if major else 7)
        x1, y1 = c + r * math.cos(a), c + r * math.sin(a)
        x2, y2 = c + r1 * math.cos(a), c + r1 * math.sin(a)
        w = 1.5 if major else 1
        col = "var(--ink)" if major else "var(--quiet)"
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"/>')
        if major:
            tx, ty = c + (r + 18) * math.cos(a), c + (r + 18) * math.sin(a)
            out.append(f'<text x="{tx:.1f}" y="{ty + 4:.1f}" text-anchor="middle" font-family="var(--mono)" font-size="12" fill="var(--muted)">{s}</text>')
    return f'''<svg class="dial" viewBox="0 0 280 280" role="img" aria-labelledby="dial-title dial-desc">
<title id="dial-title">30-second speaker clock</title>
<desc id="dial-desc">A stopwatch face marked from 0 to 30 seconds. The hand shows how much of the 30 seconds has passed.</desc>
<circle cx="140" cy="140" r="106" fill="var(--paper)" stroke="var(--ink)" stroke-width="1"/>
{''.join(out)}
<text x="140" y="186" text-anchor="middle" font-family="var(--sans)" font-size="12" font-weight="600" letter-spacing="1" fill="var(--muted)">SECONDS</text>
<g class="hand" id="hand"><line x1="140" y1="156" x2="140" y2="44" stroke="var(--accent)" stroke-width="2"/></g>
<circle cx="140" cy="140" r="5" fill="var(--accent)"/>
</svg>'''


def ladder():
    """Fig. 2: certificate ladder as a state diagram (8 nodes, 8 arrows, accent on 2)."""
    levels = ["Gold 1", "Gold 2", "Silver 1", "Silver 2", "Bronze 1", "Bronze 2", "Newcomer"]
    X, W, H = 16, 144, 40
    arrows, nodes = [], []
    for i, name in enumerate(levels):
        y = 16 + i * 64
        idx = 5 - i  # Gold 1 = 5 ... Bronze 2 = 0, Newcomer = -1
        if i > 0:  # win arrow from this node up to the one above
            arrows.append(f'<line x1="88" y1="{y}" x2="88" y2="{y - 24 + 2}" stroke="var(--muted)" stroke-width="1" marker-end="url(#ar)"/>')
        sub = "Max level" if idx == 5 else ("Start" if idx == -1 else f"Level {idx + 1} of 6")
        nodes.append(f'<g class="lv" data-i="{idx}"><rect x="{X}" y="{y}" width="{W}" height="{H}"/>'
                     f'<text x="{X + 12}" y="{y + 18}" font-family="var(--sans)" font-size="13" font-weight="600">{name}</text>'
                     f'<text x="{X + 12}" y="{y + 32}" font-family="var(--mono)" font-size="10" opacity=".8">{sub}</text></g>')
    win_lbl = '<rect x="96" y="380" width="32" height="16" fill="var(--paper)"/><text x="100" y="392" font-family="var(--mono)" font-size="11" fill="var(--muted)">WIN</text>'
    # bracket over ranked levels (Bronze 2 .. Gold 1): y 16 .. 376
    bracket = '<path d="M168 16 H176 V376 H168" fill="none" stroke="var(--ink)" stroke-width="1"/>'
    loss = ('<line x1="176" y1="180" x2="230" y2="180" stroke="var(--muted)" stroke-width="1" marker-end="url(#ar)"/>'
            '<rect x="184" y="156" width="36" height="16" fill="var(--paper)"/><text x="186" y="168" font-family="var(--mono)" font-size="11" fill="var(--muted)">LOSS</text>')
    back = ('<line x1="232" y1="212" x2="178" y2="212" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#ara)"/>'
            '<rect x="186" y="220" width="32" height="16" fill="var(--paper)"/><text x="190" y="232" font-family="var(--mono)" font-size="11" fill="var(--accent)">WIN</text>')
    paused = ('<g class="pz"><rect x="232" y="168" width="80" height="56"/>'
              '<text x="244" y="190" font-family="var(--sans)" font-size="13" font-weight="600">Paused</text>'
              '<text x="244" y="206" font-family="var(--mono)" font-size="10">level kept</text>'
              '<text x="244" y="218" font-family="var(--mono)" font-size="10">streak 0</text></g>')
    return f'''<svg viewBox="0 0 320 472" role="img" aria-labelledby="ladder-title ladder-desc" id="ladder">
<title id="ladder-title">Certificate streak ladder</title>
<desc id="ladder-desc">Each win moves a member up one level, from Newcomer through Bronze 2, Bronze 1, Silver 2, Silver 1, Gold 2 to Gold 1. A loss at any ranked level pauses the streak without losing the level; the next win returns to that same level.</desc>
<defs>
<marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="var(--muted)"/></marker>
<marker id="ara" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="var(--accent)"/></marker>
</defs>
{''.join(arrows)}{bracket}{loss}{back}{win_lbl}
{''.join(nodes)}{paused}
<text x="16" y="464" font-family="var(--mono)" font-size="10" fill="var(--muted)">Bracket: any ranked level (Bronze 2 to Gold 1)</text>
</svg>'''


def cycle():
    """Fig. 3: four-stage learning cycle (4 nodes, 4 arrows, accent on 1)."""
    N = [("Applied simulation", "Stage 1", 8, 8, True), ("Facilitated debrief", "Stage 2", 180, 8, False),
         ("360\u00b0 observation", "Stage 3", 180, 128, False), ("Faculty insights", "Stage 4", 8, 128, False)]
    arr = ['<line x1="156" y1="40" x2="178" y2="40" stroke="var(--muted)" marker-end="url(#cr)"/>',
           '<line x1="254" y1="72" x2="254" y2="126" stroke="var(--muted)" marker-end="url(#cr)"/>',
           '<line x1="180" y1="160" x2="158" y2="160" stroke="var(--muted)" marker-end="url(#cr)"/>',
           '<line x1="82" y1="128" x2="82" y2="74" stroke="var(--muted)" stroke-dasharray="5,4" marker-end="url(#cr)"/>',
           '<rect x="90" y="88" width="76" height="16" fill="var(--paper)"/><text x="94" y="100" font-family="var(--mono)" font-size="11" fill="var(--muted)">NEXT ROUND</text>']
    nodes = []
    for name, sub, x, y, acc in N:
        stroke = "var(--accent)" if acc else "var(--ink)"
        sw = "1.5" if acc else "1"
        nodes.append(f'<rect x="{x}" y="{y}" width="148" height="64" fill="var(--paper)" stroke="{stroke}" stroke-width="{sw}"/>'
                     f'<text x="{x + 12}" y="{y + 26}" font-family="var(--mono)" font-size="10" fill="{"var(--accent)" if acc else "var(--muted)"}">{sub.upper()}</text>'
                     f'<text x="{x + 12}" y="{y + 46}" font-family="var(--sans)" font-size="13" font-weight="600" fill="var(--ink)">{e(name)}</text>')
    return f'''<svg viewBox="0 0 336 200" role="img" aria-labelledby="cycle-title cycle-desc">
<title id="cycle-title">Four-stage experiential learning cycle</title>
<desc id="cycle-desc">Every module runs applied simulation, then facilitated debrief, then 360-degree observation, then faculty insights, and the next round starts again with a simulation.</desc>
<defs><marker id="cr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="var(--muted)"/></marker></defs>
{''.join(arr)}{''.join(nodes)}
</svg>'''


def initiatives_rows():
    rows = []
    for it in D["initiatives"]:
        rows.append(f'''<tr data-tags="{' '.join(it['tags'])}">
<th scope="row">{e(it['name'])}<details class="more"><summary>Details</summary><p>{e(it['details'])}</p></details></th>
<td data-label="What">{e(it['what'])}</td>
<td data-label="Meets" class="cad">{e(it['cadence'])}</td>
<td data-label="Cost" class="cost">{e(it['cost'])}</td>
<td class="go-cell">{ext(it['url'], it['verb'], label=f"{it['verb']}: {it['name']}")}</td>
</tr>''')
    return "\n".join(rows)


def chips():
    out = []
    for i, p in enumerate(D["priorities"]):
        chk = " checked" if i == 0 else ""
        out.append(f'<label><input type="radio" name="prio" value="{p["id"]}"{chk}><span>{e(p["label"])}</span></label>')
    return "\n".join(out)


def order(items):
    out = []
    for n in items:
        when = n.get("when") or n.get("kind")
        act = ext(n["url"], n["act"], label=f'{n["act"]}: {n["title"]}') if n.get("url") else '<span class="muted">Notice only</span>'
        out.append(f'<li><span class="when">{e(when)}</span><div><h3>{e(n["title"])}</h3><p>{e(n["text"])}</p></div><span class="act">{act}</span></li>')
    return "\n".join(out)


def plates():
    out = []
    for i, p in enumerate(D["plates"], 1):
        out.append(f'<figure><img src="assets/img/{p["img"]}" width="480" height="600" loading="lazy" decoding="async" alt="{e(p["alt"])}">'
                   f'<figcaption><b>Plate {i}.</b> {e(p["title"])}. <span class="mono">{e(p["tag"])}</span></figcaption></figure>')
    return "\n".join(out)


def archive():
    out = []
    for a in ARCHIVE:
        kind = "video" if a["type"] == "video" else "poster"
        out.append(f'<li><span class="k">{e(a["tag"])} \u00b7 {kind}</span>{ext(a["url"], a["title"], cls="")}</li>')
    return "\n".join(out)


def portal():
    return "\n".join(f'<tr><th scope="row">{e(p["name"])}</th><td data-label="For">{e(p["for"])}</td>'
                     f'<td class="go-cell">{ext(p["url"], p["act"], label=p["act"] + ": " + p["name"])}</td></tr>' for p in D["portal"])


def initiative_options():
    return "\n".join(f'<option>{e(i["name"])}</option>' for i in D["initiatives"])


def games():
    cat = {"strategy": "Strategy & logic", "technical": "Technical & market", "leadership": "Leadership & ethics"}
    return "\n".join(f'<tr data-cat="{g["cat"]}"><th scope="row">{e(g["title"])}</th><td data-label="Focus">{e(g["focus"])}</td>'
                     f'<td data-label="Track" class="cad">{cat[g["cat"]]}</td><td data-label="Best for">{e(g["fit"])}</td>'
                     f'<td data-label="Brief">{e(g["desc"])}</td></tr>' for g in IMM["mindGames"])


def places():
    allp = IMM["featuredMonuments"] + IMM["moreDelhiPlaces"]
    return "\n".join(f'<li><span class="k">{e(p["tag"])}</span><b>{e(p["name"])}</b>. {e(p["desc"])}</li>' for p in allp)


def days():
    keys = [("1", "Day 1"), ("2", "Day 2"), ("3", "Day 3"), ("ext", "Days 3 to 7+")]
    tabs, panels = [], []
    for n, (k, lbl) in enumerate(keys):
        sel = "true" if n == 0 else "false"
        tabs.append(f'<button role="tab" id="tab-{k}" aria-controls="day-{k}" aria-selected="{sel}" tabindex="{0 if n == 0 else -1}">{lbl}</button>')
        d = IMM["itineraryData"][k]
        title = d["title"].replace(" \u2014 ", ": ")
        items = "".join(f"<li>{e(x)}</li>" for x in d["items"])
        hid = "" if n == 0 else " hidden"
        panels.append(f'<div role="tabpanel" id="day-{k}" aria-labelledby="tab-{k}" tabindex="0"{hid}><h3>{e(title)}</h3><ul class="rules">{items}</ul></div>')
    return f'<div role="tablist" aria-label="Programme days">{"".join(tabs)}</div>{"".join(panels)}'


SUBS = {
    "{{DIAL}}": dial, "{{LADDER}}": ladder, "{{CYCLE}}": cycle, "{{INITIATIVES}}": initiatives_rows,
    "{{CHIPS}}": chips, "{{COMPETITIONS}}": lambda: order(D["competitions"]), "{{NOTICES}}": lambda: order(D["notices"]),
    "{{PLATES}}": plates, "{{ARCHIVE}}": archive, "{{ARCHIVE_COUNT}}": lambda: str(len(ARCHIVE)),
    "{{PORTAL}}": portal, "{{OPTIONS}}": initiative_options, "{{GAMES}}": games, "{{PLACES}}": places, "{{DAYS}}": days,
    "{{WA}}": lambda: D["whatsapp"],
}

for page in ("index.html", "immersion.html"):
    src = (ROOT / "src" / page).read_text(encoding="utf-8")
    shared = (ROOT / "src/_head.html").read_text(encoding="utf-8")
    foot = (ROOT / "src/_foot.html").read_text(encoding="utf-8")
    src = src.replace("{{HEAD}}", shared).replace("{{FOOT}}", foot)
    for k, fn in SUBS.items():
        if k in src:
            src = src.replace(k, fn())
    (ROOT / page).write_text(src, encoding="utf-8")
    print("built", page, len(src.encode()), "bytes")
