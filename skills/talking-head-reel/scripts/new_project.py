#!/usr/bin/env python3
"""Start a reel project from a recording, wired to this skill's own engine (no other install needed).

    python new_project.py <recording.mp4> <project dir> [--logo path/to/logo.png]

Writes <project>/cut.json (fill "segments" with the chosen takes), <project>/reel.py (the generator skeleton: fill the
scenes) and copies the logo to <project>/assets/brand/logo.png. The steps after this are in SKILL.md.
"""
import argparse
import json
import os
import shutil

SKILL = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
ENGINE = os.path.join(SKILL, "engine")

REEL = '''# {title}: talking-head-reel (phone-UI scenes over a talking head). Every time comes from words of the cut: R.t("word").
import os, sys
sys.path[:0] = [{recipe!r}, {scripts!r}]
from cleanos import *  # noqa: F401,F403  (CleanOS builder; `python {recipe}/cleanos.py --api` lists every call)
import kit as K
import phone_scenes as PS

R = CleanOS(".", accent="{accent}")

# One phone moment per idea, its state change ON the spoken word; each <= 2.5 s, >= 1.5 s of face between scenes,
# face on screen >= 65 %. Examples (replace with this script's lines):
# PS.lock_notifications(R, R.t("order"), [("shop", "#95BF47", "MY STORE", "New order #1043", "Cash on Delivery", R.t("order") + .05)])
# PS.incoming_call(R, R.t("call"), R.t("^uthate") + .35, no_answer_at=R.t("nahi", after=R.t("call")))
# PS.app_card(R, R.t("botvee.ai"), "assets/brand/logo.png", "Botvee", "AI Agent for WhatsApp")
# PS.toggles(R, R.t("courier") + .05, "botvee", "Automations", [("Courier tracking", "box", "#FF9F0A", "courier")])
# PS.comment_outro(R, R.t("comment"), "DEMO", R.t("DEMO"))

# Big hero word cards on the collar for the 2-3 key words (never a Figma box over the head in a close-up):
SPECIAL = {{
    # R.key("COD"): {{"kind": "xl", "text": "COD", "sub": "sab se bara masla"}},
}}
R.build(special=SPECIAL, css=PS.CSS, music=None)
'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("recording")
    ap.add_argument("project")
    ap.add_argument("--logo")
    ap.add_argument("--accent", default="#0A84FF", help="the brand's own colour when known, else iOS blue")
    ap.add_argument("--title", default="reel")
    a = ap.parse_args()
    P = os.path.abspath(a.project)
    for d in ("assets/brand", "audio", "build", "finals"):
        os.makedirs(os.path.join(P, d), exist_ok=True)
    cut = {"source": "assets/talk.mp4", "denoised": "audio/voice_df20.wav",
           "segments": [], "eyes": [0.5, 0.38], "tight": 1.25, "framings": ["wide", "tight"],
           "_note": "segments: [[a, b, 'line'], ...] in ORIGINAL seconds of assets/talk.mp4; a = first word - 0.12, b = last word + 0.25"}
    cp = os.path.join(P, "cut.json")
    if not os.path.exists(cp):
        json.dump(cut, open(cp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    rp = os.path.join(P, "reel.py")
    if not os.path.exists(rp):
        open(rp, "w", encoding="utf-8").write(REEL.format(
            title=a.title, accent=a.accent, recipe=os.path.join(ENGINE, "recipes", "clean-os"), scripts=os.path.join(SKILL, "scripts")))
    if a.logo:
        shutil.copy(a.logo, os.path.join(P, "assets", "brand", "logo.png"))
    print(f"project {P}\n  recording: {os.path.abspath(a.recording)}\n  next: prep.sh (SKILL.md step 2)")


if __name__ == "__main__":
    main()
