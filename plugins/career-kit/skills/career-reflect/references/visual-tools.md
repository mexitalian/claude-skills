# Visual and non-linear tools

Four tools that suit some moments better than a conversation does. They are optional. They never replace the conversation, and a run needs none of them.

## Rules for all of them
- **Offer, do not impose.** At most one tool per run, only when the moment fits (table below), and offer it in the question UI with room to type something else. Accept a no. Do not re-offer in the same run.
- **The person's words go in.** Fill nodes, cells and notes with what they said, not with polished text.
- **Copy the template, never overwrite.** Templates are in this skill's `assets/`. In the vault they live in `Career/` (names below). If the file already exists, open it and extend it; if the person wants a fresh one, save it under a new dated name.
- **Phone and desktop.** Mermaid trees and tables read fine on the phone. Hover tooltips work on desktop only. A Canvas can be opened on the phone but is fiddly to edit there: say so when offering it, and suggest the desktop or a talk-it-out version in chat.
- **Obsidian cannot calculate in tables or run Tasks queries for us.** Claude runs `scripts/option_grid.py` for the totals.
- **Credit.** Anything drawn from Hirschi's workbook or exercises carries "Based on the Whole-Life Career Design Framework developed by Andreas Hirschi", and the personal-use rule in `resources.md` still holds.
- **Design in Gestalt terms.** When the person asks why a tool looks the way it does, explain it with the named principles (the table's last column has the main ones).

## What to offer when

| Moment | Tool | Vault file | Gestalt reasons |
|---|---|---|---|
| Step 3 or 7 (non-negotiables, values), or a meander where areas of life keep clashing ("work vs family vs rest") | **Value circles canvas** | `Career/🔵 Value Circles - Career Coaching.canvas` (from `assets/value-circles.canvas`) | Common region: each life area is one box with its values inside. Proximity: values sit with their area. Similarity and figure-ground: green and red arrows stand out from the grey boxes. Closure: an arrow completes the link the eye was about to make. |
| Step 9 (options): at least two options and the person can rate | **Option grid** | `Career/📊 Option Grid - Career Coaching.md` (from `assets/option-grid.md`) | Proximity and common region: the four criteria groups. Similarity: the same 1-5 scale in every cell. Figure-ground: the bold score row and leading score. |
| Step 10 (an obstacle named), a revisit review, or choosing the coach type at the gate | **Decision trees** | `Career/🌳 Decision Trees - Career Coaching.md` (from `assets/decision-trees.md`) | Continuity: one path from question to action. Similarity: questions are diamonds, actions are boxes. Prägnanz: each tree is one simple route, not a list. |
| The person asks where they are in the workbook, or wants to see the whole path | **Chapter chart** | `Career/📚 Hirschi Workbook - Whole-Life Career Design.md` (the hub page; template `assets/chapter-chart.md`) | Continuity: the arrow path shows the order. Common region: tinted quadrants. Proximity: label next to dot. |

## How to run each

### Value circles canvas
1. Read `Career/Sources/Hirschi Exercises/03_Value_Circle_Exercise.pdf` if it is there, to follow its steps (areas, circle size, values, links, reflection, next step). Use your own words.
2. Copy `assets/value-circles.canvas` into `Career/` if it is not there. A canvas is JSON: `nodes` (type `group`, `text`) and `edges` (`fromNode`, `toNode`, `color` "1" red, "4" green, optional `label`). Edit by Python read-modify-write, give each new node a fresh 16-hex id, keep the file valid JSON.
3. Do the exercise in conversation first (areas, rough size, 3 to 6 values each, then which pairs help or clash), then write the person's answers into the nodes and edges. Delete the two example edges.
4. Finish with the reflection questions from the person's copy of the exercise, asked one at a time in your own words, and a dated next step as a task. The canvas itself carries no exercise text, so it can be shared.

### Option grid
1. Options: from step 9, always including "Stay as I am". Name them in the person's words (replace Option A, B, C in the header).
2. Weights 1 to 3 are theirs (ask: "which three matter most?" gets weight 3). Ratings 1 to 5 only on evidence; empty means unknown. Note the source for each option in the Evidence section.
3. After any change run `python3 scripts/option_grid.py PATH_TO_NOTE.md` (from this skill's folder). It rebuilds the Rated and Score rows; `--check` only prints. Back up the note first if the person has edited it.
4. Read the result with them: the leader, the ratings that feel wrong, which weight would flip the order, and what the Rated row says about evidence. A dealbreaker overrules the score. Then one dated test.

### Decision trees
1. Pick the tree: *adjust* (action, plan or goal) in a revisit; *obstacle* at step 10, once per named obstacle; *coach type* at the gate.
2. Walk it by asking the questions in plain conversation, not by showing the diagram first. Show the diagram afterwards, or when asked.
3. Write the end point into the brief (obstacle plus chosen strategy plus Plan B; the lever chosen; the coach type).

### Chapter chart
1. Use the hub page. The chart is a Mermaid `quadrantChart` plus a `%% path:` line and tooltip lines; the SVG is built from it by the quadrant-chart skill's script (`--layout folded`).
2. The placement of each chapter is a judgement about the emphasis of its content. Say so; do not present it as fact.
3. To show where the person is, add a note in the hub's table (a "We are here" mark in the Our runs column) rather than moving dots.

## Other non-linear forms, only on request
Mermaid mind map (landing a meander: topic in the middle, branches of what surfaced), Mermaid timeline or journey (skills timeline, career history), Obsidian Bases (a filterable table of session notes by mode and run), foldable callouts (`> [!note]-`) to keep long prompts out of the way. Offer them only if the person asks for something visual that the four tools above do not cover.
