#!/usr/bin/env python3
"""Turn a trace JSON into one self-contained, interactive HTML page.  Standard library only.
Usage: python3 make_visual.py <trace.json> [out.html]
Format of the trace: references/visual-trace.md"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PLAYER = os.path.join(HERE, "..", "visualizer", "player.html")
TYPES = {"array", "bars", "map", "stack", "queue", "list", "grid", "graph"}
META = {"caption", "line", "vars", "result", "phase", "quiz", "why", "ops"}
ALIAS = {"c++": "cpp", "cplusplus": "cpp", "py": "python", "python3": "python", "js": "javascript", "ts": "typescript"}
norm = lambda k: ALIAS.get(str(k).lower(), str(k).lower())

def code_of(c):
    if not c: return {}
    if isinstance(c.get("lines"), list): return {norm(c.get("lang", "python")): c["lines"]}
    return {norm(k): v for k, v in c.items() if isinstance(v, list)}

def check_frames(frames, code, where):
    errs = []
    if not isinstance(frames, list) or not frames: return [f"{where}: 'frames' must be a non-empty list"]
    for i, f in enumerate(frames, 1):
        at = f"{where} frame {i}"
        if not f.get("caption"): errs.append(f"{at}: missing 'caption'")
        line = f.get("line")
        if line is not None:
            pairs = [(k, line) for k in code] if isinstance(line, int) else [(norm(k), v) for k, v in line.items()] if isinstance(line, dict) else None
            if pairs is None: errs.append(f"{at}: 'line' must be a number or {{\"python\": n, \"cpp\": n, \"java\": n}}")
            else:
                if isinstance(line, int) and len(code) > 1: errs.append(f"{at}: several languages, so 'line' must be an object per language, e.g. {{\"python\": 4, \"cpp\": 5, \"java\": 5}}")
                for k, v in pairs:
                    if k not in code: errs.append(f"{at}: 'line' names language '{k}' but the code has no '{k}'")
                    elif not isinstance(v, int) or not 1 <= v <= len(code[k]): errs.append(f"{at}: {k} line {v} is outside the {k} code (1..{len(code[k])})")
        q = f.get("quiz")
        if q is not None:
            if not (isinstance(q, dict) and q.get("q") and isinstance(q.get("options"), list) and len(q["options"]) >= 2 and isinstance(q.get("answer"), int) and 0 <= q["answer"] < len(q["options"])):
                errs.append(f"{at}: 'quiz' needs 'q', 'options' (2+), and 'answer' (0-based index into options)")
        for k, v in f.items():
            if k in META: continue
            if not isinstance(v, dict) or v.get("type") not in TYPES:
                errs.append(f"{at}: panel '{k}' needs a 'type' from {sorted(TYPES)}"); continue
            ty = v["type"]
            if ty in ("array", "bars") and not isinstance(v.get("values"), list): errs.append(f"{at}: '{k}' needs 'values' (a list)")
            if ty == "bars" and v.get("water") is not None and len(v["water"]) != len(v.get("values", [])): errs.append(f"{at}: '{k}' water and values must be the same length")
            if ty == "map" and not isinstance(v.get("entries"), list): errs.append(f"{at}: '{k}' needs 'entries' (a list of [key, value])")
            if ty in ("stack", "queue", "list") and not isinstance(v.get("items"), list): errs.append(f"{at}: '{k}' needs 'items' (a list)")
            if ty == "grid" and not (isinstance(v.get("values"), list) and v["values"] and isinstance(v["values"][0], list)): errs.append(f"{at}: '{k}' needs 'values' (a list of rows)")
            if ty == "graph":
                ids = {str(n.get("id")) for n in v.get("nodes", [])}
                if not ids: errs.append(f"{at}: '{k}' needs 'nodes' with id, x (0-100), y (0-100)")
                for e in v.get("edges", []):
                    if str(e[0]) not in ids or str(e[1]) not in ids: errs.append(f"{at}: '{k}' edge {e} uses an unknown node")
            if ty in ("array", "bars"):
                n = len(v.get("values", []))
                for p, idx in (v.get("pointers") or {}).items():
                    if idx is not None and not (-1 <= idx <= n): errs.append(f"{at}: pointer '{p}'={idx} is outside '{k}'")
                for link in v.get("links") or []:
                    if not (isinstance(link, list) and len(link) >= 2 and all(isinstance(x, int) and 0 <= x < n for x in link[:2])): errs.append(f"{at}: '{k}' link {link} needs two valid indexes")
    return errs

def check(t):
    errs = []
    if not t.get("title"): errs.append("missing 'title'")
    apps = t.get("approaches")
    if apps is None: apps = [{"name": "Solution", "code": t.get("code"), "frames": t.get("frames")}]
    if not isinstance(apps, list) or not apps: return errs + ["'approaches' must be a non-empty list"]
    if sum(1 for a in apps if a.get("best")) > 1: errs.append("only one approach can have \"best\": true")
    langs = []
    for i, a in enumerate(apps, 1):
        where = f"approach {i} ({a.get('name', '?')})"
        if not a.get("name"): errs.append(f"approach {i}: missing 'name'")
        if len(apps) > 1 and not a.get("time"): errs.append(f"{where}: add 'time' (e.g. \"O(n^2)\") so the Compare view can show the tradeoff")
        code = code_of(a.get("code"))
        langs.append(set(code))
        errs += check_frames(a.get("frames"), code, where)
    concepts = t.get("concepts", [])
    if not isinstance(concepts, list): errs.append("'concepts' must be a list")
    else:
        for i, c in enumerate(concepts, 1):
            where = f"concept {i} ({c.get('name', '?')})"
            if not c.get("name"): errs.append(f"concept {i}: missing 'name'")
            if not c.get("oneLine"): errs.append(f"{where}: add 'oneLine', the concept in one plain sentence")
            for key in ("signals", "mistakes"):
                if key in c and not isinstance(c[key], list): errs.append(f"{where}: '{key}' must be a list of short strings")
            for row in c.get("costs", []):
                if not (isinstance(row, list) and len(row) >= 2): errs.append(f"{where}: each 'costs' row is [\"operation\", \"O(...)\", \"note\"]")
            for r in c.get("related", []):
                if not (isinstance(r, dict) and r.get("title")): errs.append(f"{where}: each 'related' item is {{\"number\": 217, \"title\": \"Contains Duplicate\"}}")
            if c.get("frames"): errs += check_frames(c["frames"], {}, where)
    if len({frozenset(s) for s in langs}) > 1: print("NOTE: approaches don't all have the same languages; the missing ones show a notice.")
    return errs

def main():
    if len(sys.argv) not in (2, 3): sys.exit("Usage: python3 make_visual.py <trace.json> [out.html]")
    src = sys.argv[1]
    try: trace = json.load(open(src, encoding="utf-8"))
    except json.JSONDecodeError as e: sys.exit(f"Not valid JSON: {e}")
    errs = check(trace)
    if errs:
        print("FIX:"); print("\n".join("- " + e for e in errs[:25])); sys.exit(1)
    out = sys.argv[2] if len(sys.argv) == 3 else os.path.splitext(src)[0] + ".html"
    data = json.dumps(trace, ensure_ascii=False).replace("</", "<\\/")
    html = open(PLAYER, encoding="utf-8").read().replace("/*__TRACE__*/", data)
    open(out, "w", encoding="utf-8").write(html)
    apps = trace.get("approaches") or [trace]
    cs = trace.get("concepts") or []
    print(f"OK: {os.path.abspath(out)} ({len(cs)} concept{'s' if len(cs) != 1 else ''}, {len(apps)} approach{'es' if len(apps) > 1 else ''}, {sum(len(a['frames']) for a in apps + cs if a.get('frames'))} steps)")

if __name__ == "__main__":
    main()
