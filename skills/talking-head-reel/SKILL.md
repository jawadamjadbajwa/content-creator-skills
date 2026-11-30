---
name: talking-head-reel
description: Edit a raw talking-head phone recording (Urdu, Roman Urdu, Hindi or English) into a finished 30-45 s vertical reel with phone-UI motion graphics. It picks the strongest takes and drops repeated or abandoned lines, removes background noise, writes captions in the script the audience reads (Roman Urdu by default for Urdu), keeps every caption and graphic off the speaker's face, and illustrates each idea as a real phone moment landing on the spoken word (lock-screen notifications, incoming call, App Store card with the brand's real logo, WhatsApp chat, settings toggles, comment box). It shows an edit plan and a low-quality preview before any final render. Fully standalone, with its own engine and Windows support. Use it whenever the user hands over a talking-head video and says "edit this", "make a reel", "reel bana do", "motion graphics daal do", "captions laga do", "best takes nikalo", "noise hatao", or wants a product or promo reel from a selfie recording.
---

# Talking-head reel (phone-UI motion graphics)

One recording in, one 30-45 s reel out. The creative work is choosing takes and planning one phone moment per idea; the
engine does the cut maths, lip sync, captions, sounds and rendering the same way every time. The house look and every
rule below come from a real reel the user corrected step by step (botvee.ai, 2026-11-30; `references/house-rules.md`
says which correction produced which rule).

Skill dir `$SK` (this folder); the engine is `$SK/engine` (a trimmed copy of ghost-editor v0.3, MIT, see CREDITS.md).
A reel project is any folder `$P`. On Windows run the `.sh` steps from Git Bash, use `python` (not `python3`), and set
`PYTHONUTF8=1` (Urdu text crashes the cp1252 console otherwise).

## Read this first

- **Nothing on screen says what the speaker did not say.** Captions are the spoken words; UI décor (sender names,
  order numbers, chat lines) may add colour, never a new claim. A word Whisper misheard is corrected only when the
  meaning makes it certain, and named in the handover for the speaker to check.
- **Never over the face.** Captions and hero words sit on the collar (y 1380); full-screen phone scenes replace the
  face briefly. In a close-up (face fills the frame) there is no room beside the head: no Figma selection boxes, pills
  or widgets in the top band, they land on the hair.
- **Show before rendering.** Plan table -> the user's yes -> snapshots -> preview (720p) -> the user's yes -> final.
  Never render the final before the user approved a preview of the same build.
- **Look at the raw recording first** (step 2): it may carry the creator's own burned-in stickers or text, which no
  edit can remove. Say so; a phone scene can cover one for <= 2.5 s.
- **The user's corrections are the rules.** When they correct something, fix it AND add the rule to
  `references/house-rules.md` with the reason.

## Pipeline

```bash
SK=<this skill>; P=<project>; export PYTHONUTF8=1
python $SK/scripts/setup.py                                   # 0. tools + the 11 UI sounds (once per machine)
python $SK/scripts/new_project.py <recording> $P --logo <brand logo.png> --accent "#hex" --title "<name>"
cd $P
bash $SK/engine/scripts/prep.sh <recording> .                 # 1. assets/talk.mp4: 1080x1920 30 fps, voice -16 LUFS
ffmpeg -v error -i assets/talk.mp4 -vf "fps=1,scale=120:-1,tile=14x6" -frames:v 1 build/raw.jpg   # 2. LOOK at it
python $SK/engine/scripts/transcribe.py assets/talk.mp4 --out build/words.whisper.json            # 3. Whisper (turbo)
python $SK/scripts/fix_words.py dump build/words.whisper.json > build/words.txt                   # 4. numbered words
#   write build/roman.txt (one entry per word, "|"-separated; fix_words.py docstring), then:
python $SK/scripts/fix_words.py apply build/words.whisper.json build/roman.txt build/words.roman.json
bash $SK/engine/scripts/denoise.sh assets/talk.mp4 audio/voice_df20.wav 20                        # 5. noise removal
#   6. choose takes -> cut.json "segments" (below); show the plan table; WAIT for the user's yes
python $SK/engine/recipes/clean-os/assemble.py . --alt && cp assets/alt.mp4 assets/plate_alt.mp4  # 7. the cut
python $SK/scripts/cut_words.py . build/words.roman.json                                          # 8. words on the cut
python $SK/engine/scripts/face_track.py assets/plate_alt.mp4 --out build/face.json                # 9. face on the cut
python $SK/engine/recipes/clean-os/fetch_fonts.py .
#  10. write reel.py's scenes (below), then build, lint, snapshot and LOOK:
python reel.py && bash $SK/engine/scripts/hf.sh lint
bash $SK/engine/scripts/hf.sh snapshot --at <every scene + a few face times> -o build/snaps        # read contact-sheet.jpg
python $SK/engine/scripts/finals.py preview . --out finals --code R01 --style "Clean OS" --title "<name>"   # 11. WAIT
python $SK/engine/scripts/finals.py render  . --out finals --code R01 --style "Clean OS" --title "<name>"   # 12. final
```

Renders take 5-15 min on a laptop CPU: run steps 3, 5, 11 and 12 as background jobs and tell the user the wait.
The first run downloads models: Whisper turbo (1.5 GB), DeepFilterNet (~1 GB venv in `engine/.venv-df`, or point
`DF_VENV` at an existing one), the YuNet face model (small).

### 3-4. Transcript in the audience's script
Whisper reports Urdu as `hi` and writes Devanagari. Write `build/roman.txt` in Roman Urdu (the way the speaker would
type it: "Pakistan mein sab se bara masla"), keep English terms English ("COD", "e-commerce", "courier tracking"), spell
the product exactly as the user gives it (ask once if unsure), glue split words with `+` ("e|+-commerce"), drop stray
tails with `-`. Ask the user which script they want if it is not obvious (Roman Urdu is the default for Instagram).

### 6. Choosing takes (30-45 s)
Pick from the word table, never by scrubbing. Keep the hook (the problem in the first 4 s), one line of agitation, the
product line, the 3-4 strongest benefits and the CTA. Drop: abandoned lines (a sentence that stops, then a pause and a
restart), repeated lines (keep the later, fluent one), side explanations that do not move the pitch. Cut on word times:
`a` = first word - 0.12, `b` = last word + 0.25, never past the next word's start; a boundary word smeared across a cut
is dropped from the captions with `-` in roman.txt. Show the user a table: kept lines with original times, dropped lines
and why, the total length, and any word you corrected. Wait for their yes.

### 10. Scenes (reel.py)
`references/example_botvee_reel.py` is the worked example; `scripts/phone_scenes.py` holds the parts. For each line ask
what the viewer should SEE on a phone and land its state change on the word:

| the speaker says | phone moment (`PS.`) |
|---|---|
| an order, a message, an alert arrives | `lock_notifications`: banners stack on the words |
| nobody answers / calls | `incoming_call`: rings, "No answer" shakes |
| the product's name | `app_card` with the brand's REAL logo, GET tapped |
| a conversation, a confirmation, support | `chat` (WhatsApp): bubbles, buttons tapped, typing dots |
| a list of features | `toggles`: each switch flips on its word |
| "comment X" | `comment_outro`: types X and posts, held to the end |
| a key word (the problem, a number) | a hero card: `special={R.key("COD"): {"kind": "xl", "text": "COD", "sub": "..."}}` |

More primitives live in `engine/recipes/clean-os/kit.py` (`python .../cleanos.py --api`): counters, progress bars,
rings, alerts, typing, highlights. Budgets the build enforces: each scene <= 2.5 s, >= 1.5 s of face between scenes,
face on screen >= 65 %. `K.stack(R, ids, times)` takes ids WITHOUT `#` (a `"#id"` breaks the whole timeline at runtime:
the build passes but nothing animates). Always build with `css=PS.CSS, music=None`.

### Checks before the preview
- Snapshots at every scene and 4-5 face moments: scenes visible (a blank one = a runtime JS error: open the page through
  a local server and read the console), captions on the collar, nothing on the face or hair, UI text readable.
- Loudness of the preview: about -14 LUFS; listen to the first second for noise.
- The last frame is a held scene or the face, never black (Instagram loops it).

## Handover
The takes kept and dropped (original seconds and why), the scenes in plain words, corrected words to check, anything
in the raw recording the edit could not fix (burned-in stickers, 720p source = soft upscale), the preview path. After
the final: offer the auto-publish skill to post it. The reel is already finished, so it goes in with
`get_video_upload_link` `purpose: "post"` (unchanged, straight to the Schedule page), never `"clips"`: clip mode cuts
it again, burns its own captions over the design, and a 30-45 s reel can come back "nothing clip-worthy was found".

## Files
- `scripts/setup.py` tools check + the 11 UI sounds (Mixkit, downloaded, not shipped)
- `scripts/new_project.py` project + `cut.json` + `reel.py` skeleton wired to this engine
- `scripts/fix_words.py` Roman Urdu / name fixes with the timings kept; `scripts/cut_words.py` words onto the cut
- `scripts/phone_scenes.py` the phone moments + the house CSS
- `references/house-rules.md` every rule and the correction it came from; `references/example_botvee_reel.py`
- `engine/` prep, transcribe, face track, denoise, assemble, the Clean OS builder + kit, HyperFrames render, fonts
- `CHANGES.md` what this skill changed in the engine and why; `CREDITS.md` + `LICENSE-ghost-editor.txt`
