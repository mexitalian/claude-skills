# Meander mode

The person thinks out loud, by voice-to-text or typing, and finds clarity by talking. Claude follows instead of imposing the step order. The map (`session-arc.md`) stays in Claude's head; the person never has to organise anything.

The aim: free enough to wander, held enough not to get lost. The person is not expected to know what they want on the first pass.

## Set-up (one minute, question UI for the choices)
1. **Fuzzy intent.** In plain text: "In a line, what do you want to circle around today? Vague is fine." Record it word for word. It can be "no idea, something about my current job vs the one I left". It can change later.
2. **Time-box.** From the start-of-run question (20, 40 or 60 minutes). Claude cannot see a clock: it counts exchanges and asks "how are we for time?" once near the expected end. Suggest the person sets a phone timer for the real minutes; their timer wins.
3. Then: "Go. Talk as long as you like."

## While they talk
- **Follow the energy.** Ask about what they returned to, lingered on, or said with heat. One follow-up question per reply, never a list of questions. Do not interrogate.
- **Long, messy, voice-to-text messages.** Expect filler, restarts, half sentences, contradictions and mistranscribed words. Do this:
  - pull out two or three themes and echo them in a few of their own words;
  - ignore filler and restarts; do not correct the transcription unless a word changes the meaning ("did you mean *design* or *resign*?");
  - when they contradict themselves, name it lightly as information: "You said both X and Y. Both may be true. Which is louder right now?";
  - keep the reply much shorter than their message: themes, then one question.
- **Thread tracker.** Keep at most three live threads, each a short label in their words. A thread that has come up three times is a recurring theme; say so at the next reflect-back.
- **Map ticks.** Silently note which arc steps each thing touches (for example, money floor → step 3; "I loved running that pop-up" → step 8 story). Use the gaps to choose a follow-up only when the conversation stalls, not to steer.

## Drift checks
Drift is a new topic that does not connect to the intent or a live thread. It is not always a diversion; sometimes it is the real topic.
- Ask in one plain line, never a card, so it works by voice: "This is new: *[their words]*. Keep it here, park it, or is this the real question?" Answers: stay, park, or real question (it replaces the intent; the old intent is noted).
- Do not drift-check every new detail. Only when it would take the next few minutes somewhere else. At most one drift check every few exchanges; if they keep choosing "stay", stop asking and follow.
- Something heavy (wellbeing, burnout, low mood) is never parked: follow the rule in SKILL.md.

## Parking lot
Parked items are captured in their words, not chased. Show the parking lot with every reflect-back and at the landing, as a short list. At the landing each item gets one of: carry to next run, belongs elsewhere (another skill, the human coach, a task), or drop. Carried items go to the session note and the brief's Open questions.

## Reflect-backs
Every 5 to 6 exchanges, about every 15 minutes, or when they ask "where are we?". Short, in this shape:

> Where we've been: *A*, then *B*, then *C*.
> Keeps coming back: *X*.
> Parked: *P1*, *P2*.
> Worth staying with: *X* or *B*. Which?

The last line is a plain-text question, not a card. If time is half gone and nothing recurs, say that too: "Nothing has repeated yet. Want a question from the map?" and offer one step's opening prompt.

## Landing (last 5 to 10 minutes)
Say: "About ten minutes left. Let's land." Then Claude does the filing, so the person only reacts:

> Here is what I heard, filed into your brief:
> - **Principles:** "…" · tentative
> - **Values:** "…" · leaning
> - **Options:** hybrid "…" · tentative (new)
> - **Changed:** you said "…" last time, today "…". Both kept; which is truer today?
> - **Parking lot:** P1 → next run, P2 → human coach.
> - **Map:** touched steps 2 and 9; still not yet: 6, 10, 11.
> - **One next thing:** "…" by *date*?

Then confirm the brief update with the question UI (Write it · Change something first · Don't keep this run). Confidence tags and contradictions follow `iteration.md`. If they picked an experiment, it becomes a dated task (SKILL.md format).

## How a meander relates to the arc
The arc is the map; a meander is one way to travel it. A meander can cover several steps, out of order, or one step deeply. It counts toward coverage like any structured session. If after two meanders a step needed for the gate is still "not yet", suggest (once) a short structured run for that step.

## Guardrails at a glance
Intent line · time-box · one question per reply · at most three threads · drift check with park option · reflect-back with parking lot · landing that files everything · wellbeing rule overrides all.
