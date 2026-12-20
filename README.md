# LeetCode DSA Skill

Send a LeetCode question number to your AI and learn it like you have a patient tutor next to you:

- it explains the problem **one step at a time** and waits for you;
- it **checks your understanding** after every step (predict the next value, spot the bug, fill a blank);
- it builds the code **with you, line by line**, never dumping the whole solution;
- it shows **an animation of what happens under the hood**: pointers moving, the hash map filling up, BFS
  spreading across a grid, water filling between bars.
- it teaches the **core concept** first (how a hash map, two pointers or BFS really works, with an everyday
  analogy, an under-the-hood animation, the clues that tell you to use it, and common mistakes);
- it **compares approaches**: brute force vs better vs best, with time, memory, pros and cons, a chart of how the
  work grows, and whether each one is fast enough for the problem's real limits;
- it teaches in **Python, C++ or Java** (switch the code tab any time);
- it's made for beginners: plain-language problem cards, terms like O(n) explained on hover, "Why?" notes and
  quick quiz questions inside the animation.

![Trapping Rain Water animation](docs/lc-42.png)

## How to use

**Once:** copy this repo's link and give it to your AI (Claude Code, Codex, Cursor, Copilot, or any AI that can
open links):

```
Install this skill: https://github.com/Yadavbalbir/leetcode-dsa-skill
```

**Then:** just send a question number:

```
42
```

or `LeetCode 200`, or a problem name or link. Say **next**, **hint**, **simpler**, **visualize**, **full code**
or **quiz me** at any time.

### In the ChatGPT or Claude apps

- **Claude app (claude.ai, desktop):** click **Code → Download ZIP** on this page, then upload the ZIP in the
  Skills section of Claude's settings.
- **ChatGPT:** if your plan has Skills, upload the same ZIP (or paste the install line above and let ChatGPT
  draft the skill, then click Install).
- **Any other chatbot, no install:** paste this at the start of a chat:

  ```
  Read https://raw.githubusercontent.com/Yadavbalbir/leetcode-dsa-skill/main/SKILL.md and follow it as my
  DSA tutor for this chat. My first question is LeetCode 42.
  ```

In chat apps the animation appears as an interactive page (artifact or canvas) where the app supports it,
otherwise as text diagrams.

## What's inside

| | |
|---|---|
| `SKILL.md` | How the tutor teaches: one step per message, questions, code line by line, visuals. |
| `visualizer/player.html` | The animation player (arrays, bars, hash maps, stacks, queues, grids, trees, graphs). |
| `scripts/make_visual.py` | Turns a small JSON trace into a self-contained interactive page. Python 3, no packages. |
| `references/` | The trace format and the visual style. |
| `examples/` | Ready animations: [1 Two Sum](examples/lc-1-two-sum.html), [42 Trapping Rain Water](examples/lc-42-trapping-rain-water.html), [200 Number of Islands](examples/lc-200-number-of-islands.html). Download one and open it in a browser. |

![Concept tab: how a hash map works](docs/concept.png)

| Compare approaches | Code in Python, C++ or Java |
|---|---|
| ![Compare approaches](docs/compare.png) | ![C++ code tab](docs/lc-42-cpp.png) |

## If the user asks you to install this skill

(For the AI agent.) Clone this repository into your personal skills folder, then tell the user it's installed
and that they can now send any LeetCode question number:

- Claude Code: `git clone https://github.com/Yadavbalbir/leetcode-dsa-skill ~/.claude/skills/leetcode-dsa-skill`
- Codex: `git clone https://github.com/Yadavbalbir/leetcode-dsa-skill ~/.codex/skills/leetcode-dsa-skill`
  (restart Codex to load it)
- Other agents: your own skills folder; if you don't have one, clone into `~/.agents/skills/leetcode-dsa-skill`
  and follow `SKILL.md` when the user sends a LeetCode number.
- On Windows, use `%USERPROFILE%` in place of `~`.

If the folder already exists, run `git pull` in it instead. The visuals need Python 3 (`python3 --version`);
without it, make visuals in text instead.

## Notes

- LeetCode problems belong to LeetCode. This skill doesn't copy problem statements; the AI explains each problem
  in its own words. If it isn't sure which problem a number is (very new problems), it asks you to paste the title.
- MIT licensed. Made by [@sudoengineer](https://www.youtube.com/@sudoengineer).
