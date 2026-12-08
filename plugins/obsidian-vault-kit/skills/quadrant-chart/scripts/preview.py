#!/usr/bin/env python3
"""Render the SVG charts of a note to PNG so you can look at them before delivering.

    preview.py NOTE.md OUT_PREFIX [CHART_INDEX POINT_INDEX]

Writes OUT_PREFIX-<chart>.png for every chart (resting state). With CHART_INDEX and POINT_INDEX it also
hovers that dot and writes OUT_PREFIX-hover.png. Needs playwright (chromium); without it, falls back to a
static render with rsvg-convert (no hover). Theme colours are stand-ins for Obsidian's CSS variables.
"""
import asyncio, re, subprocess, sys

THEME = ("background:#1c1c1c;--background-primary:#1c1c1c;--background-secondary:#262626;"
         "--background-modifier-hover:#2f2f2f;--background-modifier-border:#444;--text-normal:#ddd;"
         "--text-muted:#aaa;--text-faint:#777;--interactive-accent:#ffff4d")
HERE = __import__("os").path.dirname(__import__("os").path.abspath(__file__))


def main(note, prefix, chart=None, point=None):
    text = open(note, encoding="utf-8").read()
    svgs = re.findall(r"<svg\b.*?</svg>", text, re.S)
    if not svgs:
        sys.exit("no <svg> charts in the note")
    sys.path.insert(0, HERE)
    import quadrant_svg
    css = quadrant_svg.snippet()
    try:
        from playwright.async_api import async_playwright
    except ImportError:
        for i, s in enumerate(svgs):
            flat = re.sub(r"var\(--[a-z-]+,\s*([^)]+)\)", r"\1", s)
            open(f"{prefix}-{i}.svg", "w").write(flat)
            try:
                subprocess.run(["rsvg-convert", "-w", "900", f"{prefix}-{i}.svg", "-o", f"{prefix}-{i}.png"], check=True)
            except FileNotFoundError:
                sys.exit(f"neither playwright nor rsvg-convert is installed: wrote {prefix}-*.svg only, no PNG")
        print("playwright missing: static render only (tooltips hidden, as at rest)")
        return

    async def run():
        async with async_playwright() as p:
            b = await p.chromium.launch()
            pg = await b.new_page(viewport={"width": 700, "height": 560})
            for i, s in enumerate(svgs):
                await pg.set_content(f"<html><head><style>{css}</style></head><body style='margin:0;width:700px;{THEME}'>{s}</body></html>")
                await pg.screenshot(path=f"{prefix}-{i}.png")
                if chart == i and point is not None:
                    await pg.locator(f"g.cc-p{point}").hover()
                    await pg.wait_for_timeout(150)
                    await pg.screenshot(path=f"{prefix}-hover.png")
            await b.close()
    asyncio.run(run())


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) not in (2, 4):
        sys.exit(__doc__)
    main(a[0], a[1], *(int(x) for x in a[2:]))
