"""Tests for quadrant-chart's quadrant_svg.py and its pairing with obsidian-hover-snippet."""
import os
import re
import subprocess
import sys

import pytest

from conftest import SKILLS, read, write

SCRIPT = os.path.join(SKILLS, "quadrant-chart", "scripts", "quadrant_svg.py")
SNIPPET = os.path.join(SKILLS, "obsidian-hover-snippet", "assets", "chart-hover.css")
sys.path.insert(0, os.path.dirname(SCRIPT))
import quadrant_svg as q  # noqa: E402

CHART = """quadrantChart
    title Ways to plan
    x-axis Reflective --> Practical
    y-axis Whole-life --> Role-specific
    quadrant-1 Practical and role-specific
    quadrant-2 Reflective and role-specific
    quadrant-3 Reflective and whole-life
    quadrant-4 Practical and whole-life
    Journal: [0.14, 0.10]
    Kanban: [0.90, 0.71]
    %% Journal = Daily journal | Why: slows the day down | Cost: ten minutes
"""
NOTE = "# Planning\n\nIntro.\n\n```mermaid\n" + CHART + "```\n\nAfter the chart.\n"


def cli(*args):
    p = subprocess.run([sys.executable, "-I", SCRIPT, *args], capture_output=True, text=True, encoding="utf-8")
    return p.returncode, p.stdout + p.stderr


def test_parse_reads_axes_quadrants_points_and_tooltips():
    spec = q.parse_mermaid(CHART)
    assert spec["title"] == "Ways to plan"
    assert spec["x"] == ["Reflective", "Practical"] and spec["y"] == ["Whole-life", "Role-specific"]
    assert spec["quad"][1] == "Practical and role-specific" and len(spec["quad"]) == 4
    journal, kanban = spec["points"]
    assert (journal["x"], journal["y"]) == (0.14, 0.10)
    assert journal["title"] == "Daily journal"
    assert journal["fields"] == [("Why", "slows the day down"), ("Cost", "ten minutes")]
    assert kanban["title"] == "Kanban" and kanban["fields"] == []


def test_svg_matches_the_snippet_classes_and_hides_tooltips_inline():
    svg = q.render_svg(q.parse_mermaid(CHART))
    assert svg.startswith('<svg class="cc-chart"')
    assert 'class="cc-p0"' in svg and 'class="cc-p1"' in svg
    assert 'class="cc-tip cc-t0" style="opacity:0;pointer-events:none"' in svg
    assert "cc-t1" not in svg  # no tooltip lines, no tooltip box
    assert "<style" not in svg and "<script" not in svg  # Obsidian strips both
    # tooltips come after every dot, so they paint on top and the ~ sibling selector reaches them
    assert svg.index("cc-t0") > svg.rindex('class="cc-p')


def test_svg_is_a_valid_raw_html_block():
    """Obsidian ends a raw HTML block at a blank line, and an indented line turns into code."""
    svg = q.render_svg(q.parse_mermaid(CHART))
    assert all(line and not line[0].isspace() for line in svg.splitlines())


def test_text_is_escaped():
    svg = q.render_svg(q.parse_mermaid(CHART.replace("Journal: [", "R&D <lab>: [").replace("%% Journal", "%% R&D <lab>")))
    assert "R&amp;D &lt;lab&gt;" in svg and "<lab>" not in svg


def test_too_many_points_is_refused():
    pts = "".join("    P%d: [0.5, 0.5]\n" % i for i in range(q.MAX_POINTS + 1))
    with pytest.raises(AssertionError):
        q.render_svg(q.parse_mermaid("quadrantChart\n" + pts))


def test_insert_then_rebuild_is_stable():
    once, n = q.update_note(NOTE)
    assert n == 1 and once.count("<svg") == 1
    assert once.startswith("# Planning\n\nIntro.\n\n```mermaid\n") and once.endswith("\nAfter the chart.\n")
    twice, _ = q.update_note(once)
    assert twice == once


def test_folded_layout_round_trips():
    folded, _ = q.update_note(NOTE, "folded")
    assert folded.count("<svg") == 1 and q.CALLOUT_TITLE in folded
    assert folded.index("<svg") < folded.index(q.CALLOUT_TITLE)
    assert q.update_note(folded)[0] == folded  # keeps its layout
    back, _ = q.update_note(folded, "visible")
    assert back == q.update_note(NOTE)[0]


def test_edited_mermaid_rebuilds_the_svg():
    once, _ = q.update_note(NOTE)
    edited, _ = q.update_note(once.replace("Kanban: [0.90, 0.71]", "Kanban: [0.30, 0.71]"))
    assert edited.count("<svg") == 1 and edited != once


def test_other_mermaid_blocks_are_left_alone():
    note = "```mermaid\nflowchart LR\n  A --> B\n```\n\n" + NOTE
    out, n = q.update_note(note)
    assert n == 1 and out.startswith("```mermaid\nflowchart LR\n  A --> B\n```\n\n")


def test_cli_rebuilds_a_note(tmp_path):
    path = str(tmp_path / "Note.md")
    write(path, NOTE)
    code, out = cli(path, "--layout", "folded")
    assert code == 0 and "1 chart(s) rebuilt" in out
    assert q.CALLOUT_TITLE in read(path)


def test_cli_snippet_matches_the_hover_skill_asset(tmp_path):
    """The two skills must agree, or tooltips never show."""
    out = str(tmp_path / "chart-hover.css")
    assert cli("--snippet", out)[0] == 0
    assert read(out) == read(SNIPPET)
    assert len(re.findall(r"\.cc-p\d+:hover ~ \.cc-t\d+", read(SNIPPET))) == q.MAX_POINTS
