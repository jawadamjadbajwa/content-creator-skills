#!/usr/bin/env python3
"""talking-head-reel setup: check the tools, fetch the UI sounds, report what is missing (with the fix).

    python scripts/setup.py            # check + download the 11 UI sounds into engine/library/sfx/
    python scripts/setup.py --check    # check only, download nothing

The sounds are Mixkit free sound effects (commercial use OK, no redistribution as-is), so they are downloaded on
each machine from Mixkit instead of shipping in the repo. engine/library/sfx/manifest.json lists them by Mixkit id.
The face model (YuNet, MIT) downloads itself on the first face_track.py run; Whisper's model on the first transcribe.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(HERE, "..", "engine")
SFX = os.path.join(ENGINE, "library", "sfx")
UA = "Mozilla/5.0 (talking-head-reel setup)"
WIN = os.name == "nt"


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def check():
    miss = []

    def have(name, ok, fix):
        print(f"  {'ok  ' if ok else 'MISS'}  {name}" + ("" if ok else f"  ->  {fix}"))
        if not ok:
            miss.append(name)

    print("tools")
    ff = shutil.which("ffmpeg")
    have("ffmpeg", bool(ff), "winget install Gyan.FFmpeg" if WIN else "brew install ffmpeg")
    node = shutil.which("node")
    ver = sh(["node", "--version"]).stdout.strip() if node else ""
    have(f"node 18+ {ver}", bool(node) and int(re.sub(r"\D", "", ver.split(".")[0]) or 0) >= 18,
         "winget install OpenJS.NodeJS.LTS" if WIN else "brew install node")
    have("npx (renders with HyperFrames, fetched on first use)", bool(shutil.which("npx")), "comes with node")
    have("bash (Git Bash on Windows)", bool(shutil.which("bash")), "install Git for Windows")
    have("whisper", bool(shutil.which("whisper")), f"{sys.executable} -m pip install openai-whisper")
    for mod, pkg in (("numpy", "numpy"), ("cv2", "opencv-python"), ("PIL", "pillow")):
        have(f"python {mod}", sh([sys.executable, "-c", f"import {mod}"]).returncode == 0, f"{sys.executable} -m pip install {pkg}")
    print("optional")
    py311 = sh(["py", "-3.11", "--version"]).returncode == 0 if WIN else bool(shutil.which("python3.11"))
    print(f"  {'ok  ' if py311 else 'opt '}  python 3.11 + uv for noise removal (DeepFilterNet sets itself up on first use, ~1 GB)"
          + ("" if py311 else "  ->  winget install Python.Python.3.11 ; pip install uv"))
    if WIN and os.environ.get("PYTHONUTF8") != "1":
        print("  opt   PYTHONUTF8 is not 1: Urdu / Cyrillic text can crash the Windows console  ->  setx PYTHONUTF8 1")
    return miss


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def normalize(src, dst, max_s):
    """the engine's kit format: silence trimmed, capped length, 20 ms fade out, 48 kHz stereo, peak -1 dBFS"""
    trim = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.01,"
            "areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.02,areverse,"
            f"atrim=0:{max_s},afade=t=out:st={max(0.0, max_s - 0.02)}:d=0.02")
    tmp = dst + ".tmp.wav"
    sh(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", trim, "-ar", "48000", "-ac", "2", tmp])
    peak = float(re.search(r"max_volume: (-?[\d.]+) dB", sh(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", tmp, "-af", "volumedetect", "-f", "null", "-"]).stderr).group(1))
    sh(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={-1.0 - peak}dB", "-ar", "48000", "-c:a", "pcm_s16le", dst])
    os.remove(tmp)


def sounds(force=False):
    man = json.load(open(os.path.join(SFX, "manifest.json"), encoding="utf-8"))
    print("sounds (Mixkit free licence, downloaded here, not shipped)")
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        for sid, e in man.items():
            dst = os.path.join(SFX, e["file"])
            if os.path.exists(dst) and not force:
                print(f"  ok    {sid}")
                continue
            try:
                raw = os.path.join(tmp, f"{sid}.mp3")
                mid = e["mixkit_id"]
                open(raw, "wb").write(fetch(f"https://assets.mixkit.co/active_storage/sfx/{mid}/{mid}-preview.mp3"))
                normalize(raw, dst, max(0.1, float(e.get("duration") or 1.0)))
                print(f"  got   {sid}")
            except Exception as ex:  # noqa: BLE001
                bad += 1
                print(f"  FAIL  {sid}: {ex}")
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="check only")
    ap.add_argument("--force", action="store_true", help="download the sounds again")
    a = ap.parse_args()
    miss = check()
    bad = 0 if a.check or not shutil.which("ffmpeg") else sounds(a.force)
    print(f"\n{len(miss)} missing, {bad} sound(s) failed" + ("" if miss or bad else ": ready"))
    sys.exit(1 if miss or bad else 0)


if __name__ == "__main__":
    main()
