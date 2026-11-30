#!/usr/bin/env python3
"""Move the fixed words (original seconds) onto the assembled cut (edit seconds) -> build/words.cut.json.

    python cut_words.py <project> <words.roman.json>

assemble.py writes build/edl_map.json (each piece: original a..b at edit start). Every word belongs to the ONE piece
it overlaps most (Whisper stretches words over pauses, so a boundary word can touch two pieces); a word that
overlaps a piece by less than min(0.1 s, half its length) is a tail from a dropped take and is left out. This saves
re-transcribing the cut voice and keeps the Roman Urdu spelling.
"""
import json
import os
import sys


def main(project, words_path):
    edl = json.load(open(os.path.join(project, "build", "edl_map.json"), encoding="utf-8"))
    d = json.load(open(words_path, encoding="utf-8"))
    out = []
    for w in (w for s in d["segments"] for w in s.get("words", [])):
        best, bo = None, 0.0
        for p in edl:
            o = min(w["end"], p["b"]) - max(w["start"], p["a"])
            if o > bo:
                bo, best = o, p
        if best is None or bo < min(0.1, 0.5 * (w["end"] - w["start"])):
            continue
        s = best["start"] + max(w["start"], best["a"]) - best["a"]
        e = best["start"] + min(w["end"], best["b"]) - best["a"]
        out.append({"word": w["word"].strip(), "start": round(s, 3), "end": round(e, 3)})
    dst = os.path.join(project, "build", "words.cut.json")
    json.dump({"segments": [{"words": out}]}, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(f"{len(out)} words -> {dst}")
    print(" ".join(x["word"] for x in out))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
