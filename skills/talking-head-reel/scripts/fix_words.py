#!/usr/bin/env python3
"""Rewrite a Whisper transcript word by word (Roman Urdu, product names, misheard words), keeping every timing.

Whisper writes spoken Urdu in Devanagari (it reports "hi"), splits "e-commerce" into "e" + "-commerce" and mishears
product names. Captions must be in the script the audience reads (usually Roman Urdu), so Claude writes one
replacement per word and this script swaps them in, timings untouched.

    python fix_words.py dump  build/words.whisper.json                     # numbered table: index, times, word
    python fix_words.py apply build/words.whisper.json build/roman.txt build/words.roman.json

roman.txt: the replacement words in transcript order, separated by "|" (line breaks are ignored, use them per
sentence). One entry per Whisper word; the script stops if the counts differ. Special entries:
    +text   glue onto the previous word (keeps its start, takes this word's end): "e|+-commerce" -> "e-commerce"
    -       drop the word from the captions (a filler, a stray tail); the voice is untouched
Never add a word that was not said. A word Whisper got wrong (e.g. "mein" heard for "nai") is corrected only when
the meaning makes it certain, and named in the handover so the speaker can check it.
"""
import json
import sys


def words_of(d):
    return [w for s in d["segments"] for w in s.get("words", [])]


def dump(src):
    d = json.load(open(src, encoding="utf-8"))
    print(f"language: {d.get('language')}")
    for i, w in enumerate(words_of(d)):
        print(f"{i:4d}  {w['start']:7.2f}-{w['end']:7.2f}  {w['word'].strip()}")


def apply(src, roman_txt, out):
    d = json.load(open(src, encoding="utf-8"))
    ws = words_of(d)
    text = open(roman_txt, encoding="utf-8").read().replace("\n", "|")
    rom = [x.strip() for x in text.split("|") if x.strip()]
    if len(rom) != len(ws):
        sys.exit(f"{len(rom)} replacements for {len(ws)} words: run `dump` and line them up")
    k = 0
    last = None  # the last kept word, in this or an earlier segment: "+" glues onto it across Whisper's segment breaks
    for s in d["segments"]:
        new = []
        for w in s.get("words", []):
            r = rom[k]
            k += 1
            if r == "-":
                continue
            if r.startswith("+"):
                if last is None:
                    sys.exit(f"entry {k - 1} '{r}' glues onto nothing: it is the first kept word")
                last["word"] += r[1:]
                last["end"] = w["end"]
                continue
            last = {**w, "word": " " + r}
            new.append(last)
        s["words"] = new
    for s in d["segments"]:
        s["text"] = "".join(x["word"] for x in s["words"])
    d["language"] = d.get("language", "") + "+fixed"
    json.dump(d, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{sum(len(s['words']) for s in d['segments'])} words -> {out}")
    print(" ".join(s["text"].strip() for s in d["segments"]))


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "dump":
        dump(sys.argv[2])
    elif len(sys.argv) >= 5 and sys.argv[1] == "apply":
        apply(*sys.argv[2:5])
    else:
        sys.exit(__doc__)
