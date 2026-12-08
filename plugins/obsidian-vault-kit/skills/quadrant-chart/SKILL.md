---
name: quadrant-chart
description: "Places items on two axes in an Obsidian or Markdown note: a Mermaid quadrantChart block as the source of truth and, if wanted, a hover-tooltip SVG generated from it by a bundled script. Use when the user asks for a 2x2, quadrant, positioning map or decision matrix, or to plot X against Y."
---

# Quadrant chart

A two-axis chart is a **Mermaid `quadrantChart` block**. It is the source of truth: axes, captions, coordinates and tooltip text all live in it, so any model can read it. The hover SVG is generated from that block by a script. Never hand-write the SVG: by hand it costs about 20 times more output and breaks easily.

## 1. Gather (ask in one round, offering choices the user can override with their own answer)

- **Axes:** a low end and a high end for each (`Reflective --> Practical`, `Whole-life --> Role-specific`). The y axis has its high end at the top. Captions for the four quadrants default to "A and B".
- **Items:** a table in the note or conversation, or nothing.
  - **A table exists:** ask which column is the name, which columns become the tooltip lines (at most three, with the label each should carry, for example "Why" and "Flyer"), and which column says where the item sits. If placement is words ("Practical, role-specific"), convert it to numbers and keep the words in the table.
  - **No table:** ask how to place the items: Claude proposes placements (default), or a 1 to 5 scoring question per axis for each item, or the user gives numbers. Tooltip text is one short line per label, drafted by Claude for the user to edit.
- Coordinates are 0 to 1. Keep points at least about 0.06 apart or their labels collide. Check every item's quadrant against any placement words in the table. When Claude judged the placement, say so in the note ("my judgement, a guide not a fact").
- Do not put positions in the tooltip: the axes already show them.

## 2. Ask which output (every time)

1. **Mermaid only:** cheapest, works on phone, no hover. Stop after step 3.
2. **SVG with hover, Mermaid visible above it.**
3. **SVG with hover, Mermaid folded below it as the source** (an Obsidian callout the reader can open).

Hover works on desktop only. SVG needs the Obsidian CSS snippet from the **obsidian-hover-snippet** skill; without it the dots show and every tooltip stays hidden.

## 3. Write the Mermaid block

```
quadrantChart
    title Short title
    x-axis Low --> High
    y-axis Low --> High
    quadrant-1 Top right caption
    quadrant-2 Top left caption
    quadrant-3 Bottom left caption
    quadrant-4 Bottom right caption
    Item one: [0.14, 0.10]
    Item two: [0.62, 0.71]
    %% Item one = Full name | Why: one short line | Flyer: another line
    %% Item two = Full name | Why: one short line | Flyer: another line
```

- The `%%` comment line gives the tooltip: key (must equal the point label), optional `= Full name` as the title, then one `| Label: text` per tooltip line.
- In tooltip text use no `;`, no `|`, no `{` or `}`. Point labels contain no colon. Umlauts are fine.
- At most 40 points per chart (the snippet covers 40).
- Always keep or write a table with the same fields next to the chart, so the phone shows the information too.

## 4. Build the SVG (output 2 or 3)

From this skill's folder: `python3 scripts/quadrant_svg.py NOTE.md [--layout visible|folded]`

- It finds every `quadrantChart` block in the note, rebuilds the SVG for it, and inserts one if missing. Rerun after any edit to a Mermaid block. Without `--layout` each chart keeps its layout, new ones are `visible`.
- The script needs Python 3.9+ (standard library only). If the note is on the user's computer and the script runs elsewhere, copy the note over, run the script on the copy, write it back only if the note has not changed meanwhile, and confirm that only the chart blocks changed.
- Preview before delivering: `python3 scripts/preview.py NOTE.md /tmp/pv CHART_INDEX POINT_INDEX` writes PNGs, including one with that dot hovered. It uses Playwright if installed, else a static render with `rsvg-convert`.
- Then run the **obsidian-hover-snippet** check for the vault. Tell the user the snippet must be enabled and that phones show no hover.

## Design defaults (Gestalt)

- Common region: tinted quadrants group what belongs together.
- Continuity: dashed midlines show where one quadrant becomes the next.
- Proximity: each label sits next to its dot and flips to the left near the right edge.
- Similarity: every dot looks the same, so only position carries meaning.
- Figure and ground: the tooltip is a bordered box lifted above the chart.

## Learned the hard way (Obsidian)

- Obsidian strips `<style>` and scripts from notes, so hover needs the CSS snippet.
- Native SVG `<title>` tooltips and `aria-label` on SVG shapes did not work for us. Do not use them.
- A raw HTML block must have no blank lines and no indented lines inside it. The script keeps to this.
- The chart text uses Obsidian CSS variables (with fallbacks), so it follows the theme.
