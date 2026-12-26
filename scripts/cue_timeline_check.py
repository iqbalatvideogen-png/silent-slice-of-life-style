#!/usr/bin/env python3
"""Validate a slice-of-life cue timeline (templates/cue-timeline.json).

Checks:
  - actions: prepare <= contact <= result <= settle, inside the duration
  - principal inactivity gaps between actions (default 2.5 s), with optional "hold_reason"
  - captions: max two lines, max --max-chars characters per line, reading time
    (>= 0.35 s per word and >= 1.6 s per card), no overlaps, keywords present in text
  - SFX: each SFX cue refers to an existing action and sits within 0.05 s of its contact
  - sound completeness: ambience and music present (silent shorts are not silent)

Usage:
  python3 cue_timeline_check.py timeline.json [--max-gap 2.5] [--max-chars 24]
Exit code 1 on errors.
"""
import argparse
import json
import sys


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("timeline")
    ap.add_argument("--max-gap", type=float, default=2.5)
    ap.add_argument("--max-chars", type=int, default=24, help="characters per caption line (9:16 at 72 px)")
    a = ap.parse_args()
    with open(a.timeline) as f:
        tl = json.load(f)
    E, Wn = [], []
    dur = float(tl.get("duration", 0))
    acts = {x["id"]: x for x in tl.get("actions", [])}
    if not acts:
        E.append("no actions: the story must be acted")
    spans = []
    for x in tl.get("actions", []):
        p, c, r, s = (float(x.get(k, -1)) for k in ("prepare", "contact", "result", "settle"))
        if not (0 <= p <= c <= r <= s <= dur):
            E.append(f"action {x['id']}: need 0 <= prepare <= contact <= result <= settle <= duration")
        if not x.get("what"):
            Wn.append(f"action {x['id']}: describe what is visible")
        spans.append((p, s, x["id"], x.get("hold_reason")))
    spans.sort()
    cur = 0.0
    for p, s, i, reason in spans:
        if p - cur > a.max_gap:
            msg = f"{p - cur:.2f}s without principal action before '{i}' ({cur:.2f}-{p:.2f})"
            (Wn if reason else E).append(msg + (f" [hold: {reason}]" if reason else ""))
        cur = max(cur, s)
    if dur - cur > a.max_gap + 1.0:
        Wn.append(f"{dur - cur:.2f}s after the last action: fine for an ending read, confirm intent")
    caps = sorted(tl.get("captions", []), key=lambda c: c["start"])
    for i, c in enumerate(caps):
        lines = c.get("lines", [])
        text = " ".join(lines)
        words = len(text.split())
        d = float(c["end"]) - float(c["start"])
        if not 1 <= len(lines) <= 2:
            E.append(f"caption '{text}': {len(lines)} lines (max two)")
        for ln in lines:
            if len(ln) > a.max_chars:
                E.append(f"caption line too long ({len(ln)} > {a.max_chars}): '{ln}'")
        need = max(1.6, 0.35 * words)
        if d < need:
            E.append(f"caption '{text}': {d:.2f}s on screen, needs >= {need:.2f}s")
        for k in c.get("keywords", []):
            if k not in text.split():
                E.append(f"caption '{text}': keyword '{k}' not found as a word")
        if i and float(c["start"]) < float(caps[i - 1]["end"]):
            E.append(f"caption '{text}' overlaps the previous caption")
        if float(c["end"]) > dur + 1e-6:
            E.append(f"caption '{text}' ends after the duration")
    for sfx in tl.get("sfx", []):
        cue = sfx.get("cue")
        if cue not in acts:
            E.append(f"sfx {sfx.get('name')}: cue '{cue}' is not an action id")
        elif abs(float(sfx["t"]) - float(acts[cue]["contact"])) > 0.05:
            Wn.append(f"sfx {sfx.get('name')} at {sfx['t']} is not on the contact time {acts[cue]['contact']} of '{cue}'")
    if not tl.get("ambience"):
        E.append("no ambience: a silent short still needs room tone or environment sound")
    if not tl.get("music"):
        Wn.append("no music marks: confirm the short is intentionally music-free")
    for e in E:
        print("ERROR ", e)
    for w in Wn:
        print("WARN  ", w)
    print("PASS" if not E else f"FAIL ({len(E)} errors)")
    sys.exit(1 if E else 0)


if __name__ == "__main__":
    main()
