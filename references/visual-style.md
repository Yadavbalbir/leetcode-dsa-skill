# Visuals in a chat app (artifact, canvas or HTML preview)

When you can't run this skill's script, build one self-contained interactive HTML page (or React component)
yourself, in this style, so it looks the same everywhere:

- **Look:** off-white paper background `#f4f1ea` with a faint dot grid; ink `#111827`; accent blue `#2f5bff`;
  highlighter yellow `#ffcf3f`; green `#16a34a` for the answer. Font: Space Grotesk for text,
  JetBrains Mono for numbers and code (fallbacks: system-ui, monospace).
- **Cards:** white, 1.5px dark border, 16px radius, a hard 4px offset shadow in ink.
- **Top:** a black pill "LeetCode N", the title, a difficulty chip, the pattern chip in blue.
- **Left:** the data structure (array cells with index labels and pointer tags that slide; bars for heights;
  key → value chips for a hash map; a grid; circles and lines for trees and graphs).
- **Right:** the code in a dark card with the current line highlighted, and a small variables table.
- **Bottom bar:** one caption per step (key words on a yellow marker) and ← / Play / → buttons; arrow keys and
  Space work too.
- Animate changes with short CSS transitions (0.3 to 0.5 s). One change per step. Use the problem's own example,
  with every value true. 8 to 25 steps.

## Approaches, languages and beginner aids

Match the player's v2 layout when you build an artifact by hand:

- A "The problem" card (your own words + the example and answer).
- One tab per approach (brute force → best, the best marked ★ Recommended) and a **Compare** tab: a card per
  approach (idea, Time and Space chips coloured green/yellow/red, ✓ pros, ✗ cons), a log-scale line chart of
  work vs n with a dashed "≈ 1 second (10⁸ steps)" line, and a table of each approach at the problem's max n
  with a verdict chip: Fast ✓ (≤ 10⁷), Borderline ⚠ (≤ 10⁹), Too slow ✗.
- A code card with Python / C++ / Java tabs and a Copy button; the highlighted line follows the step in every
  language.
- Under the caption: an optional "Why?" toggle and a "Quick check" quiz with option buttons that turn green or
  red and show a one-line explanation. A small colour key (Current, Comparing, Done, Answer) under the panels.

## Concept tab

Before the approach tabs, add a yellow-accented "Concept" tab per core idea: a "Core concept" badge and title, the
idea in one sentence, a dashed "Think of it like" analogy box, a small animation of the concept on a toy example
(no code), and side cards: "Spot it in a problem" (→ bullets), "Cost of each operation" (operation, Big-O chip,
note), "Common mistakes" (✗ bullets), "Same concept, more practice" (problem number chips), and a "Now see it in
the solution" button.
