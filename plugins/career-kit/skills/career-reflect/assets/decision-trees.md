# 🌳 Decision Trees: Career Coaching

> [!abstract] Three small trees
> Follow a tree top to bottom, answering yes or no. Each ends on something to do, not on a verdict. They are my plain-language versions of ideas from Hirschi's workbook ([[📚 Hirschi Workbook - Whole-Life Career Design]]), written as a thinking aid and not as his own wording. Where his text matters, page numbers point to [[Hirschi_2026_Workbook_Whole-Life_Career_Design.pdf|the workbook]] (personal use only).
> Mermaid trees show on phone and desktop. In dark themes the colours follow the theme.

---

## 1. After a review: what do I adjust?

*Use after an experiment, or at the start of a later run ("what has changed?"). Workbook: adjusting action, plan or goal, pp. 51-53.*

```mermaid
flowchart TD
    S(["I looked back at what I tried"]) --> Q1{"Did I actually<br/>do the steps?"}
    Q1 -- "No or only part" --> A1["<b>Adjust the action</b><br/>Make the step smaller, move it<br/>to a fixed time and place,<br/>remove one blocker"]
    Q1 -- Yes --> Q2{"Did it give me<br/>the information or result<br/>I hoped for?"}
    Q2 -- No --> A2["<b>Adjust the plan</b><br/>Try another route to the<br/>same goal: another person,<br/>another test, another order"]
    Q2 -- Yes --> Q3{"Does the goal still<br/>fit what matters to me<br/>and the life around it?"}
    Q3 -- No --> A3["<b>Adjust the goal</b><br/>Name what changed.<br/>Back to values and options"]
    Q3 -- Yes --> A4["<b>Keep going</b><br/>Set the next review date"]
    A1 --> D(["Write it in the Direction Brief<br/>and set a date"])
    A2 --> D
    A3 --> D
    A4 --> D
```

---

## 2. An obstacle: which strategy?

*Use when something is named as "in the way". Workbook: obstacle strategies, pp. 40-41, and the if-then plans, pp. 46-47.*

```mermaid
flowchart TD
    O(["Something is in my way"]) --> Q1{"Is it real,<br/>or a fear I could<br/>test cheaply?"}
    Q1 -- "A fear, untested" --> T["<b>Test it</b><br/>One small, dated experiment.<br/>Then come back to this tree"]
    Q1 -- Real --> Q2{"Can I stop it<br/>from happening?"}
    Q2 -- Yes --> P["<b>Prevent it</b><br/>Act early on the cause"]
    Q2 -- No --> Q3{"Is there a way<br/>around it to the<br/>same goal?"}
    Q3 -- Yes --> W["<b>Workaround</b><br/>Same goal, different path"]
    Q3 -- No --> Q4{"Is someone or something<br/>on my side that<br/>can help?"}
    Q4 -- Yes --> R["<b>Use a resource</b><br/>A person, a place, a tool, time"]
    Q4 -- No --> I["<b>If-then plan</b><br/>If it happens, then I will ...<br/>decide now, when calm"]
    P --> Z(["Write the choice next to the obstacle<br/>and a Plan B"])
    W --> Z
    R --> Z
    I --> Z
    T --> Z
```

---

## 3. Which kind of coach for what I need now?

*Use before the first call with a coaching provider. Source: section 4 of [[🧭 Reference - Career Coaching Landscape]].*

```mermaid
flowchart TD
    N(["My loudest need right now"]) --> Q1{"Do I know what<br/>I want to do?"}
    Q1 -- No --> A["<b>Career-direction or holistic coach</b><br/>Add some transition support"]
    Q1 -- Yes --> Q2{"Do I know how<br/>to get there?"}
    Q2 -- No --> B["<b>Transition or retraining coach</b>"]
    Q2 -- Yes --> Q3{"Where does it<br/>get stuck?"}
    Q3 -- "Applying, no replies" --> C["<b>Job-search or application specialist</b>"]
    Q3 -- "Interviews go badly" --> D["<b>Interview coaching</b>"]
    Q3 -- "A missing skill" --> E["<b>Skills coaching</b><br/>Maybe with a course or mentor"]
    A --> W{"Is the uncertainty heavy:<br/>burnout, confidence,<br/>identity, family limits?"}
    W -- Yes --> H["Pick a coach who works <b>explicitly holistically</b><br/>and knows where to refer for wellbeing"]
    W -- No --> OK["Direction coach is enough"]
```

*If the coaching is voucher-funded (for example AVGS in Germany): the voucher names one goal, and the provider and measure must be approved for it.*

---

## How these were made

Edit the text in the nodes directly. Questions end in `?` inside `{ }`, actions inside `[ ]`. If a tree stops rendering, a likely cause is a quote mark or bracket inside a node's text.
