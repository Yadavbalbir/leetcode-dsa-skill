# Writing a visual trace

You describe the animation as JSON; `scripts/make_visual.py` checks it and turns it into one interactive page.
You only write data, never HTML. The page has:

- a plain-language **problem card**;
- one **Concept tab per core idea** (opens first): the concept in one line, an everyday analogy, a small
  animation of how it works under the hood, how to spot it in a problem, the cost of each operation, common
  mistakes, and more problems that use it;
- one **tab per approach** (brute force → better → best), each with its own animation, plus a
  **Compare** tab: time and space side by side, pros and cons, a chart of how the work grows, and a verdict
  (fast / borderline / too slow) at the problem's real input limit;
- a **code panel with Python / C++ / Java tabs**, the current line highlighted in every language;
- beginner aids: a colour key, dotted terms that explain themselves on hover (O(n), hash map, BFS, ...),
  "Why?" notes, quick-check **quiz** questions inside the animation, and a "work done so far" counter.

```
python3 TOOL/scripts/make_visual.py lc-42.json      # writes lc-42.html next to it
```

Save traces in a folder `leetcode-visuals/` in the current directory, named `lc-<number>.json` (or
`lc-<number>-<step>.json` for a small visual made mid-lesson). If the script prints `FIX:`, fix those lines and
run it again. Full working examples: `examples/lc-1-two-sum.json` (2 approaches) and
`examples/lc-42-trapping-rain-water.json` (3 approaches).

## Shape

```json
{
  "number": 1, "title": "Two Sum", "difficulty": "Easy", "tags": ["Array", "Hash map"],
  "summary": "Find the **two positions** whose numbers add up to the target.",
  "input": "nums = [11, 2, 15, 7, 3], target = 9 → [1, 3]",
  "maxN": 10000,
  "approaches": [
    {
      "name": "Brute force", "idea": "Check **every pair** with two loops.",
      "time": "O(n^2)", "space": "O(1)", "opsLabel": "pair checks",
      "pros": ["Easiest to write"], "cons": ["Slow when n is large"],
      "code": { "python": ["..."], "cpp": ["..."], "java": ["..."] },
      "frames": [ { "caption": "...", "line": { "python": 4, "cpp": 4, "java": 4 }, "ops": 1, "nums": { "type": "array", "values": [11, 2, 15, 7, 3] } } ]
    },
    { "name": "Hash map", "best": true, "time": "O(n)", "space": "O(n)", "...": "..." }
  ]
}
```

Top level:

- `summary`: the problem **in your own words** (never LeetCode's text), 1–3 sentences. `input`: the example,
  ideally with its answer (`→ 6`).
- `maxN`: the largest n from the problem's constraints (for example 10000 for `nums.length <= 10^4`). The
  Compare tab judges each approach at this size. If you aren't sure of the limit, leave it out (100,000 is used).
- `glossary` (optional): extra terms, `{"monotonic stack": "A stack kept in sorted order..."}`. Common terms are
  built in.
- `lang` (optional): the language tab shown first (`"python"`, `"cpp"` or `"java"`). Use the learner's language.

`concepts` (strongly recommended, 1–2 items): the core idea(s) the solution is built on, taught on their own before
any approach. Each concept:

```json
{
  "name": "Hash map",
  "oneLine": "A **hash map** finds any key in about **one step**, however many keys it holds.",
  "analogy": "A coat check: your token number tells the attendant exactly which hook to walk to.",
  "signals": ["\"Find a **pair** that adds up to…\"", "\"Have I **seen this before**?\""],
  "costs": [["Insert", "O(1)", "on average"], ["Look up", "O(1)", "on average"], ["Worst case", "O(n)", "every key collides"]],
  "mistakes": ["Using the same element twice", "Forgetting the extra O(n) memory"],
  "related": [{"number": 217, "title": "Contains Duplicate"}, {"number": 242, "title": "Valid Anagram"}],
  "frames": [ { "caption": "Inside, a hash map is just an **array of buckets**.", "buckets": { "type": "array", "values": ["·", "·", "·"] } } ]
}
```

- `frames` animate the **concept itself on a tiny example**, not the LeetCode problem: how a hash map puts keys in
  buckets and jumps to one, how two pointers discard an element each step on a sorted list, how BFS spreads in
  rings. 5–10 frames, no `line` (there's no code here), and one `quiz`. Contrast it with the naive way when that
  makes the point (a plain list searched one by one).
- `analogy`: something from everyday life, one or two sentences. `signals`: the words or shapes in a problem that
  should make the learner think of this concept. `related`: only problems you're sure of, by number and title.
- A problem built on two ideas gets two concepts (Trapping Rain Water: the water-level rule, then two pointers).

Each approach:

- `name`, `idea` (one sentence), `time` and `space` in Big-O (`"O(n^2)"`, `"O(n log n)"`, `"O(1)"`, ...),
  `pros` and `cons` (2 short items each), `best: true` on the recommended one (only one).
- `opsLabel`: what one unit of `ops` means ("pair checks", "loop steps", "cells visited").
- `code`: the **same algorithm** in each language, as lists of lines: `"python"`, `"cpp"`, `"java"`.
  Give all three unless the user only wants one. Write real, compilable LeetCode-style code
  (`class Solution` methods without the class wrapper is fine).
- `frames`: the animation for this approach (below). Give brute force fewer frames (6–14), the best approach
  the most care (10–25).

Order approaches from simplest to best. Two approaches is the minimum when a brute force exists; add the middle
one when it teaches something (for example prefix arrays before two pointers).

## Frames

- **Each frame only needs what changed.** Panels, `vars` and `ops` carry over until you send them again.
  `caption`, `line`, `phase`, `why` and `quiz` do not carry over.
- `caption`: one or two short sentences saying what happens *and why*. `**word**` gets a yellow marker,
  `` `code` `` a code style. Use the same words you use in the chat.
- `line`: the line running in this frame, **per language**: `{"python": 7, "cpp": 8, "java": 8}`. Count lines from
  1 in each language's own list; they often differ (closing braces, declarations). A plain number is only allowed
  when the approach has a single language. Leave `line` out when no code applies.
- `vars`: shown as chips; values that changed flash yellow.
- `ops`: the running total of work so far (comparisons, lookups, loop steps). It powers the "work done" meter
  and the "On this example" line in Compare, so count honestly.
- `result`: shown in the Answer box (set it in the last frame).
- `phase`: a small tag on the caption (Idea, Scan, Found, Answer). Use it at 3–5 turning points.
- `why`: a "Why?" note the learner can open: the reasoning behind this step, in 1–2 sentences.
- `quiz`: `{"q": "x = 7, target = 9. What do we look up?", "options": ["7", "2", "9"], "answer": 1, "explain": "9 − 7 = 2."}`
  (`answer` is a 0-based index). The question must be answerable from what's on screen. Autoplay pauses on it.
  Use 1–3 per approach, at the moments that matter.
- Any other key is a **panel**, shown in the order it first appears (or set `"panels": [...]` on the approach).
  The key is just an id; `name` and `label` set the title.

## Panel types

| type | fields | use for |
|---|---|---|
| `array` | `values`, `pointers` {name: index}, `states`, `links` | arrays, strings (one char per cell), two pointers, sliding window |
| `bars` | `values`, `water` (optional, same length), `pointers`, `states` | heights: rain water, histograms, stock prices |
| `map` | `entries` [[key, value], ...], `highlight` [keys] | hash maps, counters, sets (use value `"✓"`) |
| `stack` / `queue` / `list` | `items` (bottom→top, or front→back) | stacks, BFS queues, results being built |
| `grid` | `values` (rows), `states` {"r,c;r,c": state} | matrices, islands, DP tables |
| `graph` | `nodes` [{id, label, x, y}], `edges` [[a, b]], `states` {id: state}, `edgeStates` {"a-b": state} | trees, graphs, linked lists |

`states` keys for arrays and bars are indices: `"3"`, a range `"2-5"`, or a list `"0,4"`.
State names: `active` (blue, the current element), `compare` (yellow), `window` (light blue range),
`done` (greyed out), `found` (green, the answer), `bad` (red, rejected). The colour key shows only the states
you use.

`links`: `[[i, j, "7 + 2 = 9"]]` draws a dashed arc under two array cells with a label, for the "aha" pair.
Pointers on the same cell merge into one tag (`l = r`).

For `graph`, x and y are 0 to 100 (left→right, top→bottom). For a binary tree, put the root at x 50, y 10,
children at y 40 and 70, spreading x by half each level (25/75, then 12/37/62/87). For a linked list,
y 30 and x every 15.

## What makes a good visual

- Use the problem's own example, every value true. Compute the frames with a small script when the trace is long,
  rather than by hand.
- One change per frame. The caption explains that change, the highlight shows it, the code line matches it in
  every language.
- Brute force should *show* its waste (the same cells scanned again and again, `ops` climbing fast); the best
  approach should show the insight (the moment the map lookup hits, the pointer that skips work).
- End each approach on the answer with `result` set and the winning cells `found`.

## Page options

- The learner can press **0** for the first concept, **1–9** to switch approaches, **C** for Compare, **T** for the dark theme, ← → and Space
  to step and play.
- URL options: `?lang=cpp`, `?approach=2`, `?view=compare`, `?theme=midnight`, `?autoplay` (good for screen
  recordings).
- Old single-solution traces (`code` + `frames` at the top level) still work.
