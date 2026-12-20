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
