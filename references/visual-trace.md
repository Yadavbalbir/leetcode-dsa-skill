# Writing a visual trace

You describe the animation as JSON; `scripts/make_visual.py` turns it into an interactive page
(step buttons, captions, highlighted code, moving data structures). You only write data, never HTML.

```
python3 TOOL/scripts/make_visual.py lc-42.json      # writes lc-42.html next to it
```

Save traces in a folder `leetcode-visuals/` in the current directory, named `lc-<number>-<step>.json`
(for example `lc-42-insight.json`, `lc-42-dryrun.json`). If the script prints `FIX:`, fix those and run it again.

## Shape

```json
{
  "number": 1, "title": "Two Sum", "difficulty": "Easy",
  "tags": ["Hash map"], "input": "nums = [2,7,11,15], target = 9",
  "code": { "lang": "python", "lines": ["def twoSum(nums, target):", "    seen = {}", "..."] },
  "frames": [
    { "caption": "Start with an **empty** hash map.", "line": 2,
      "nums": { "type": "array", "values": [2,7,11,15] },
      "seen": { "type": "map", "name": "seen", "entries": [] },
      "vars": { "target": 9 } },
    { "caption": "i = 0: we need `9 - 2 = 7`. Not in the map yet.", "line": 4,
      "nums": { "type": "array", "values": [2,7,11,15], "pointers": { "i": 0 }, "states": { "0": "active" } },
      "vars": { "target": 9, "need": 7 } }
  ]
}
```

- **Each frame only needs what changed.** Panels and `vars` carry over from the previous frame until you
  send them again. `caption` and `line` do not carry over.
- `caption`: one or two short sentences saying what happens *and why*. `**word**` gets a yellow marker,
  `` `code` `` a code style. Use the same words you use in the chat.
- `line`: the 1-based line of `code.lines` that runs in this frame (highlighted). Leave it out when no code applies
  (for example while solving by hand, before the code exists; you can also leave out `code`).
- `vars`: shown as a table; values that changed flash yellow.
- `result`: shown in the Answer box (set it in the last frame).
- Any other key is a **panel**, shown in the order it first appears (or set `"panels": [...]` at the top level).
  The key is just an id; `name` and `label` set the title.

## Panel types

| type | fields | use for |
|---|---|---|
| `array` | `values`, `pointers` {name: index}, `states` | arrays, strings (one char per cell), two pointers, sliding window |
| `bars` | `values`, `water` (optional, same length), `pointers`, `states` | heights: rain water, histograms, stock prices |
| `map` | `entries` [[key, value], ...], `highlight` [keys] | hash maps, counters, sets (use value `"✓"`) |
| `stack` / `queue` / `list` | `items` (bottom→top, or front→back) | stacks, BFS queues, results being built |
| `grid` | `values` (rows), `states` {"r,c;r,c": state} | matrices, islands, DP tables |
| `graph` | `nodes` [{id, label, x, y}], `edges` [[a, b]], `states` {id: state}, `edgeStates` {"a-b": state} | trees, graphs, linked lists |

`states` keys for arrays and bars are indices: `"3"`, a range `"2-5"`, or a list `"0,4"`.
State names: `active` (blue, the current element), `compare` (yellow), `window` (light blue range),
`done` (greyed out), `found` (green, the answer), `bad` (red, rejected).

For `graph`, x and y are 0 to 100 (left→right, top→bottom). For a binary tree, put the root at x 50, y 10,
children at y 40 and 70, spreading x by half each level (25/75, then 12/37/62/87). For a linked list,
y 30 and x every 15.

## What makes a good visual

- Use the problem's own example, every value true. 8 to 25 frames.
- One change per frame. The caption explains that change, the highlight shows it, the code line matches it.
- Show the moment that matters: when the key insight kicks in, put it in the caption with `**`.
- End on the answer with `result` set and the winning cells `found`.

## Extras that make a visual pop

- `"phase": "Brute force"` on a frame puts a small tag on the caption (e.g. Idea, Scan, Found, Answer). Use it
  at the 3–5 moments where the algorithm changes gear.
- `"links": [[i, j, "7 + 2 = 9"]]` on an `array` panel draws a dashed arc under two cells with a label: use it
  for the "aha" pair (two sum, palindrome ends, a swap).
- `"theme": "midnight"` at the top level gives a dark version (the user can also press **T**, or open the page
  with `?theme=midnight`). Default is the light Paper theme.
- `?autoplay` in the URL starts playing at once (good for screen recordings); the last frame with a `result`
  ends with a small confetti burst.
