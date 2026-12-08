---
name: obsidian-hover-snippet
description: "Checks whether an Obsidian vault has the CSS snippet that hover tooltips need, installs it if missing, and explains how to switch it on. Use after quadrant-chart builds an SVG, or when chart tooltips never show or all show at once."
---

# Obsidian hover snippet

Obsidian strips `<style>` and scripts from the HTML in a note and keeps only `class` and inline `style=""`. A `:hover` rule cannot be written inline, so it has to come from a **CSS snippet**: a `.css` file in `<vault>/.obsidian/snippets/` that the user switches on in Settings. This skill checks for it, installs it if it is missing, and explains the switch.

The snippet in `assets/chart-hover.css` is written once per vault and covers every chart: it shows the tooltip box `.cc-tN` when the dot `.cc-pN` inside an `svg.cc-chart` is hovered, for N from 0 to 39.

## When to run

- Whenever the **quadrant-chart** skill produces an SVG (check first and stay silent when everything is fine).
- When the user says hover tooltips never appear or all appear at once.

## Steps

1. **Find the vault:** the folder that contains `.obsidian`. For a vault on the user's computer, run the commands below with the device shell.
2. **Check** (vault path = `V`):
   - Installed: `grep -l 'cc-chart .cc-p0:hover' "V"/.obsidian/snippets/*.css`. Judge by content, not by file name: a file with any name counts.
   - Enabled: `cat "V"/.obsidian/appearance.json`. The file's name without `.css` must be in `enabledCssSnippets`.
3. **Act:**
   - Installed and enabled: nothing to do.
   - Installed, not enabled: tell the user the enable steps below.
   - Not installed: ask once before installing it ("Add the hover snippet to this vault's `.obsidian/snippets`? It also syncs to the phone, harmlessly"). If yes, copy `assets/chart-hover.css` to `V/.obsidian/snippets/chart-hover.css` (create the folder if needed). Never overwrite an existing file. Then give the enable steps.
4. **Do not edit `appearance.json`:** a running Obsidian overwrites it. The user switches the snippet on.

## Enable steps (desktop)

Settings → Appearance → CSS snippets → press the reload icon → switch on `chart-hover` (or the existing snippet's name).

## If something looks wrong

- Tooltips never show: the snippet is missing or off. Check step 2 and the toggle.
- All tooltips show at once, or the chart has its own `<style>` block: the chart was built an older way. Rebuild it with the quadrant-chart script (the tooltips are hidden by inline style, and the snippet reveals them).
- Hover cannot work on phones. The snippet still syncs there and does no harm.

## Reusing the pattern for other hover visuals

Put hidden tooltip groups after the items they belong to, in the same SVG, hide them with inline `style="opacity:0;pointer-events:none"`, give item N the class `cc-pN` and its tooltip `cc-tN`, and put `cc-chart` on the SVG. The existing rules then work. For a different pattern, add its rules to the same snippet file, scoped by a class prefix so they cannot touch other notes.
