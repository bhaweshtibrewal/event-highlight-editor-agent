#!/usr/bin/env python3
"""Snap a highlight plan to a music beat grid and enforce consent for close-ups.

plan.csv columns: clip, seconds, kind (title|shot|close|crowd|end), people (semicolon list), consent (yes|no|n/a)

Usage: beat_plan.py plan.csv --bpm 100 --min 85 --max 95 [--title-max 5] [--out snapped.csv]
"""
import argparse
import csv
import sys


def beats_for(seconds, bpm):
    return max(1, round(seconds * bpm / 60.0))


def snap(rows, bpm, title_max=5.0):
    beat = 60.0 / bpm
    out, dropped = [], []
    for r in rows:
        kind = (r.get("kind") or "shot").strip().lower()
        people = [p for p in (r.get("people") or "").split(";") if p.strip()]
        consent = (r.get("consent") or "n/a").strip().lower()
        if kind == "close" and people and consent != "yes":
            dropped.append((r.get("clip", ""), "close-up without consent"))
            continue
        n = beats_for(float(r.get("seconds") or 0), bpm)
        if kind == "title":
            n = min(n, max(1, int(title_max / beat)))
        out.append({"clip": r.get("clip", ""), "kind": kind, "beats": n, "seconds": round(n * beat, 3)})
    t = 0.0
    for o in out:
        o["start"] = round(t, 3)
        t += o["seconds"]
    return out, dropped, round(t, 3)


def check_total(total, lo, hi):
    if total < lo:
        return f"short by {round(lo - total, 2)} s"
    if total > hi:
        return f"long by {round(total - hi, 2)} s"
    return "ok"


# Self-setup: project facts from .crew/ (a flag you type wins, then the saved key, then the built-in default).
CREW_SLUG = "event-highlight-editor-agent"
CREW_KEYS = {'min_seconds': ('--min', None), 'max_seconds': ('--max', None), 'title_max_seconds': ('--title-max', None)}


def _read_crew_keys(path):
    """Read `key: value` lines above the first `## ` heading of a .crew/ file. Missing file: no keys."""
    import re as _re
    keys = {}
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return keys
    for line in text.splitlines():
        if line.startswith("## "):
            break
        m = _re.match(r"^\s*(?:[-*]\s+)?([A-Za-z0-9_]+):\s*(.+?)\s*$", line)
        if m:
            keys[m.group(1).lower()] = m.group(2)
    return keys


def _with_crew_profile(argv):
    """Take out --profile PATH (default .crew/profile.md) and fill flags the user did not type from the saved keys."""
    import os as _os
    path, rest, i = _os.path.join(".crew", "profile.md"), [], 0
    while i < len(argv):
        a = argv[i]
        if a == "--profile" and i + 1 < len(argv):
            path, i = argv[i + 1], i + 2
            continue
        if a.startswith("--profile="):
            path, i = a.split("=", 1)[1], i + 1
            continue
        rest.append(a)
        i += 1
    keys = _read_crew_keys(path)
    keys.update(_read_crew_keys(_os.path.join(_os.path.dirname(path) or ".", CREW_SLUG + ".md")))
    for key, (flag, sub) in CREW_KEYS.items():
        subs = (sub,) if isinstance(sub, str) else tuple(sub or ())
        if key not in keys or (subs and not any(x in rest for x in subs)) or "-h" in rest or "--help" in rest:
            continue
        if any(x == flag or x.startswith(flag + "=") for x in rest):
            continue
        rest += [flag, keys[key]]
    return rest


def main(argv=None):
    argv = _with_crew_profile(sys.argv[1:] if argv is None else list(argv))
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--bpm", type=float, required=True)
    ap.add_argument("--min", type=float, required=True)
    ap.add_argument("--max", type=float, required=True)
    ap.add_argument("--title-max", type=float, default=5.0)
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    with open(a.plan, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    out, dropped, total = snap(rows, a.bpm, a.title_max)
    for clip, why in dropped:
        print(f"dropped {clip}: {why}")
    if a.out:
        with open(a.out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["clip", "kind", "start", "beats", "seconds"])
            w.writeheader()
            w.writerows(out)
    state = check_total(total, a.min, a.max)
    print(f"total {total} s over {sum(o['beats'] for o in out)} beats: {state}")
    return 0 if state == "ok" else 1


if __name__ == "__main__":
    sys.exit(main())
