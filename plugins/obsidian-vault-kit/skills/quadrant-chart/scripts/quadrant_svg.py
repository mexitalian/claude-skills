#!/usr/bin/env python3
"""Two-axis quadrant charts: Mermaid is the source of truth, the SVG hover version is generated from it.

A chart is a Mermaid `quadrantChart` block. Optional tooltip text lives in comment lines inside the same block:

    %% Direction = Career-direction | Feels like: What should I do next? | Choose when: you feel stuck

  - `Direction` must match a point label. `= Full name` (optional) is the tooltip title.
  - every further `| Label: text` becomes one tooltip line, in that order.

Usage:
    quadrant_svg.py NOTE.md [--layout visible|folded]
                                            rebuild / insert the SVG for every quadrantChart block.
                                            visible: Mermaid, then SVG. folded: SVG, Mermaid folded below it.
                                            Without --layout each chart keeps its layout (new charts: visible).
    quadrant_svg.py --snippet OUT.css       write the generic hover stylesheet (once per vault)

Obsidian strips <style> from notes, so the :hover rule must come from the CSS snippet. Without it the
SVG still shows the dots, and every tooltip stays hidden.
"""
import html, re, sys, textwrap

VBW, VBH = 620, 500
X0, Y0, W, H, PAD = 70, 30, 500, 420, 30        # plot area, vertical padding for the points
TIP_W, TIP_PAD, TIP_LH, WRAP = 300, 10, 17, 44
MAX_POINTS = 40


def parse_mermaid(block):
    """quadrantChart text -> spec dict."""
    spec = {"title": "", "x": ["", ""], "y": ["", ""], "quad": {}, "points": []}
    tips = {}
    for raw in block.splitlines():
        line = raw.strip()
        if line.startswith("%%"):
            parts = [p.strip() for p in line[2:].split(" | ")]
            key, _, full = parts[0].partition(" = ")
            fields = [tuple(p.split(": ", 1)) for p in parts[1:] if ": " in p]
            tips[key.strip()] = (full.strip() or key.strip(), fields)
        elif line.startswith("title "):
            spec["title"] = line[6:]
        elif line.startswith(("x-axis ", "y-axis ")):
            lo, _, hi = line[7:].partition(" --> ")
            spec[line[0]] = [lo.strip(), hi.strip()]
        elif line.startswith("quadrant-"):
            n, _, txt = line[9:].partition(" ")
            spec["quad"][int(n)] = txt
        else:
            m = re.match(r"(.+?):\s*\[\s*([\d.]+)\s*,\s*([\d.]+)\s*\]$", line)
            if m:
                spec["points"].append({"name": m.group(1).strip(), "x": float(m.group(2)), "y": float(m.group(3))})
    for p in spec["points"]:
        p["title"], p["fields"] = tips.get(p["name"], (p["name"], []))
    return spec


def esc(s):
    return html.escape(s, quote=False)


def render_svg(spec):
    assert len(spec["points"]) <= MAX_POINTS, f"the snippet covers {MAX_POINTS} points per chart"
    mx, my = X0 + W / 2, Y0 + H / 2
    line_style = "stroke:var(--background-modifier-border, #bbb);stroke-width:1.5"
    o = [f'<svg class="cc-chart" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VBW} {VBH}" width="100%" '
         f'style="max-width:640px;font-family:var(--font-interface, sans-serif)" role="img">']
    # common region: four quadrant fills, diagonal pair shares a tint
    for fill, x, y in (("--background-secondary, #f2f2f2", X0, Y0), ("--background-modifier-hover, #e4e4e4", mx, Y0),
                       ("--background-modifier-hover, #e4e4e4", X0, my), ("--background-secondary, #f2f2f2", mx, my)):
        o.append(f'<rect x="{x}" y="{y}" width="{W/2}" height="{H/2}" style="fill:var({fill})"/>')
    o.append(f'<rect x="{X0}" y="{Y0}" width="{W}" height="{H}" style="fill:none;{line_style}"/>')
    o.append(f'<line x1="{mx}" y1="{Y0}" x2="{mx}" y2="{Y0+H}" style="{line_style};stroke-dasharray:5 5"/>')
    o.append(f'<line x1="{X0}" y1="{my}" x2="{X0+W}" y2="{my}" style="{line_style};stroke-dasharray:5 5"/>')
    # quadrant captions (Mermaid numbering: 1 top-right, 2 top-left, 3 bottom-left, 4 bottom-right)
    cap = "fill:var(--text-faint, #888);font-size:12px"
    q = spec["quad"]
    for n, x, y, anchor in ((2, X0 + 10, Y0 + 20, "start"), (1, X0 + W - 10, Y0 + 20, "end"),
                            (3, X0 + 10, Y0 + H - 10, "start"), (4, X0 + W - 10, Y0 + H - 10, "end")):
        if q.get(n):
            o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="{cap}">{esc(q[n])}</text>')
    # axis labels
    ax = "fill:var(--text-muted, #666);font-size:14px;font-weight:600"
    (xl, xh), (yl, yh) = spec["x"], spec["y"]
    o.append(f'<text x="{X0}" y="{Y0+H+26}" style="{ax}">&#8592; {esc(xl)}</text>')
    o.append(f'<text x="{X0+W}" y="{Y0+H+26}" text-anchor="end" style="{ax}">{esc(xh)} &#8594;</text>')
    o.append(f'<text transform="translate(26,{Y0+H}) rotate(-90)" style="{ax}">&#8592; {esc(yl)}</text>')
    o.append(f'<text transform="translate(26,{Y0}) rotate(-90)" text-anchor="end" style="{ax}">{esc(yh)} &#8594;</text>')
    # dots first, tooltips last so they paint on top of every dot
    tips = []
    for i, p in enumerate(spec["points"]):
        px, py = X0 + p["x"] * W, Y0 + PAD + (1 - p["y"]) * (H - 2 * PAD)
        flip = p["x"] > 0.78                                       # label to the left near the right edge
        o.append(f'<g class="cc-p{i}" style="cursor:default">')
        o.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="13" style="fill:transparent"/>')
        o.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="9" style="fill:var(--interactive-accent, #7b6cd9);'
                 f'stroke:var(--background-primary, #fff);stroke-width:2"/>')
        o.append(f'<text x="{px - 14 if flip else px + 14:.0f}" y="{py + 5:.0f}" text-anchor="{"end" if flip else "start"}" '
                 f'style="fill:var(--text-normal, #222);font-size:14px">{esc(p["name"])}</text>')
        o.append('</g>')
        if p["fields"]:
            tips.append(_tooltip(i, p, px, py))
    o.extend(tips)
    o.append('</svg>')
    return "\n".join(o)


def _tooltip(i, p, px, py):
    lines = [("b", p["title"])]
    for label, text in p["fields"]:
        lines += [("n", ln) for ln in textwrap.wrap(f"{label}: {text}", WRAP)]
    h = TIP_PAD * 2 + TIP_LH * len(lines) - 4
    tx = min(max(px - TIP_W / 2, 6), VBW - TIP_W - 6)
    ty = py - 16 - h
    if ty < 4:
        ty = py + 18                                               # not enough room above: open below the dot
    g = [f'<g class="cc-tip cc-t{i}" style="opacity:0;pointer-events:none">',
         f'<rect x="{tx:.0f}" y="{ty:.0f}" width="{TIP_W}" height="{h}" rx="6" '
         f'style="fill:var(--background-primary, #fff);stroke:var(--text-muted, #666);stroke-width:1"/>']
    for j, (kind, ln) in enumerate(lines):
        font = "font-weight:700;font-size:13px" if kind == "b" else "font-size:12px"
        g.append(f'<text x="{tx + TIP_PAD:.0f}" y="{ty + TIP_PAD + TIP_LH * j + 11:.0f}" '
                 f'style="fill:var(--text-normal, #222);{font}">{esc(ln)}</text>')
    g.append('</g>')
    return "\n".join(g)


def snippet():
    rules = ["/* Quadrant charts: show a dot's tooltip box on hover. Written once per vault, covers every chart. */"]
    rules += [f".cc-chart .cc-p{i}:hover ~ .cc-t{i} {{ opacity: 1 !important; }}" for i in range(MAX_POINTS)]
    return "\n".join(rules) + "\n"


HINT = "*Desktop: point at a dot for details (needs the hover CSS snippet enabled in Obsidian).*"
_HINT_RE = r"\*(?:Desktop: point at a dot|Hover version)[^\n]*\*"
CALLOUT_TITLE = "> [!abstract]- Chart source (Mermaid)"


def _unit(mermaid, svg, layout):
    """The text block for one chart. visible: Mermaid, then the SVG. folded: the SVG, then the Mermaid in a folded callout."""
    if layout == "visible":
        return f"```mermaid\n{mermaid}```\n\n{HINT}\n\n{svg}\n"
    body = "".join(("> " + ln).rstrip() + "\n" for ln in mermaid.splitlines())
    return f"{HINT}\n\n{svg}\n\n{CALLOUT_TITLE}\n> ```mermaid\n{body}> ```\n"


def update_note(text, layout=None):
    """Rebuild (or insert) the SVG for every quadrantChart block, in a plain or a folded-callout block.
    layout: "visible" | "folded" | None (keep what each chart already has; new charts get "visible").
    Returns (new text, number of charts)."""
    units = []                                                    # (start, end, mermaid, existing layout)
    for m in re.finditer(r"^```mermaid\n(.*?)^```\n", text, re.S | re.M):
        if "quadrantChart" not in m.group(1):
            continue
        after = re.match(rf"\n?(?:{_HINT_RE}\n+)?(<svg\b.*?</svg>\n?)", text[m.end():], re.S)
        units.append((m.start(), m.end() + (after.end() if after else 0), m.group(1), "visible"))
    for m in re.finditer(r"^> \[!abstract\]- Chart source[^\n]*\n((?:>[^\n]*\n?)+)", text, re.M):
        inner = "\n".join(ln[2:] if ln.startswith("> ") else "" for ln in m.group(1).splitlines()) + "\n"
        fence = re.search(r"```mermaid\n(.*?)```", inner, re.S)
        if not fence or "quadrantChart" not in fence.group(1):
            continue
        before = re.search(rf"(?:{_HINT_RE}\n+)?<svg\b(?:(?!<svg\b).)*?</svg>\n+\Z", text[:m.start()], re.S)
        units.append((before.start() if before else m.start(), m.end(), fence.group(1), "folded"))
    out, n = text, 0
    for start, end, mermaid, existing in sorted(units, reverse=True):
        svg = render_svg(parse_mermaid(mermaid))
        out = out[:start] + _unit(mermaid, svg, layout or existing) + out[end:]
        n += 1
    return out, n


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--snippet":
        open(sys.argv[2], "w", encoding="utf-8").write(snippet())
    elif len(sys.argv) in (2, 4) and (len(sys.argv) == 2 or sys.argv[2] == "--layout"):
        layout = sys.argv[3] if len(sys.argv) == 4 else None
        assert layout in (None, "visible", "folded"), "--layout visible|folded"
        src = open(sys.argv[1], encoding="utf-8").read()
        new, n = update_note(src, layout)
        open(sys.argv[1], "w", encoding="utf-8").write(new)
        print(f"{n} chart(s) rebuilt")
    else:
        sys.exit(__doc__)
