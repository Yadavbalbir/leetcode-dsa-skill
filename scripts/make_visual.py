#!/usr/bin/env python3
"""Turn a trace JSON into one self-contained, interactive HTML page.  Standard library only.
Usage: python3 make_visual.py <trace.json> [out.html]
Format of the trace: references/visual-trace.md"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PLAYER = os.path.join(HERE, "..", "visualizer", "player.html")
TYPES = {"array", "bars", "map", "stack", "queue", "list", "grid", "graph"}

def check(t):
    errs = []
    if not t.get("title"): errs.append("missing 'title'")
    frames = t.get("frames")
    if not isinstance(frames, list) or not frames: return errs + ["'frames' must be a non-empty list"]
    n_lines = len(t.get("code", {}).get("lines", []))
    state = {}
    for i, f in enumerate(frames, 1):
        if not f.get("caption"): errs.append(f"frame {i}: missing 'caption'")
        if "line" in f and not (1 <= f["line"] <= max(n_lines, 1)): errs.append(f"frame {i}: 'line' {f['line']} is outside the code (1..{n_lines})")
        for k, v in f.items():
            if k in ("caption", "line", "vars", "result", "phase"): continue
            if not isinstance(v, dict) or v.get("type") not in TYPES:
                errs.append(f"frame {i}: panel '{k}' needs a 'type' from {sorted(TYPES)}"); continue
            ty = v["type"]
            if ty in ("array", "bars") and not isinstance(v.get("values"), list): errs.append(f"frame {i}: '{k}' needs 'values' (a list)")
            if ty == "bars" and v.get("water") is not None and len(v["water"]) != len(v.get("values", [])): errs.append(f"frame {i}: '{k}' water and values must be the same length")
            if ty == "map" and not isinstance(v.get("entries"), list): errs.append(f"frame {i}: '{k}' needs 'entries' (a list of [key, value])")
            if ty in ("stack", "queue", "list") and not isinstance(v.get("items"), list): errs.append(f"frame {i}: '{k}' needs 'items' (a list)")
            if ty == "grid" and not (isinstance(v.get("values"), list) and v["values"] and isinstance(v["values"][0], list)): errs.append(f"frame {i}: '{k}' needs 'values' (a list of rows)")
            if ty == "graph":
                ids = {str(n.get("id")) for n in v.get("nodes", [])}
                if not ids: errs.append(f"frame {i}: '{k}' needs 'nodes' with id, x (0-100), y (0-100)")
                for e in v.get("edges", []):
                    if str(e[0]) not in ids or str(e[1]) not in ids: errs.append(f"frame {i}: '{k}' edge {e} uses an unknown node")
            if ty in ("array", "bars"):
                for p, idx in (v.get("pointers") or {}).items():
                    if idx is not None and not (-1 <= idx <= len(v.get("values", []))): errs.append(f"frame {i}: pointer '{p}'={idx} is outside '{k}'")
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
    print(f"OK: {os.path.abspath(out)} ({len(trace['frames'])} steps)")

if __name__ == "__main__":
    main()
