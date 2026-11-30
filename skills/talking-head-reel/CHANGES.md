# What this skill adds, and why

talking-head-reel is the workflow from one real reel (botvee.ai, 2026-11-30) made repeatable and standalone. It ships a
trimmed copy of the ghost-editor engine (MIT) plus its own tools. Below: everything that differs from that engine.

## Taken from ghost-editor v0.3 (`engine/`, ~2 MB)
Only what this pipeline runs: video prep, Whisper transcription, face tracking, DeepFilterNet noise removal, the
frame-exact cutter (assemble.py), the Clean OS phone-UI builder and its kit, the HyperFrames render scripts, the
snapshot tool and the bundled OFL fonts. Left out: the other 18 styles, B-roll and meme tools, the approval-sheet and
B-roll QA chain (it needs a Gemini key and many more scripts) and every sound file (Mixkit's licence does not allow
re-sharing them; `scripts/setup.py` downloads the 11 the reels use).

## Fixes inside the engine
| file | change | why |
|---|---|---|
| `engine/scripts/prep.sh` | falls back to `python` when `python3` is missing | Windows has no `python3`; prep failed with "python3: command not found". |
| `engine/scripts/hf_ffmpeg.sh` | same fallback | same. |
| `engine/scripts/finals.py` | Windows lock (msvcrt) when `fcntl` is missing | `import fcntl` is Unix-only: the preview and final renders crashed on Windows. |
| `engine/library/sfx/manifest.json` | only the 11 UI sounds | the reel uses no others; their files are downloaded, not shipped. |
| `engine/recipes/clean-os/kit.py` | on-screen defaults in English: banner time "now", alert buttons "Later" / "Start", the language icon "Aa", `hm()` as "4h 52m" | the engine's author wrote them in Russian ("сейчас", "Позже", "Начать", "ч/мин"); a scene using a default would put Russian text on an Urdu/English reel. |
| `engine/recipes/clean-os/assemble.py` | imports only from this skill's `engine/scripts`; the `~/.claude/skills/ghost-editor/scripts` fallback is gone | the skill is standalone: with ghost-editor also installed, a missing engine file could silently load the other skill's code. |
| engine help texts and error hints | `python` instead of `python3` (assemble, cleanos, fetch_fonts, facereel, SYSTEM.md) | Windows has no `python3`; a copied hint failed. |

## New tools (`scripts/`)
| file | what | why |
|---|---|---|
| `setup.py` | checks the tools, downloads and normalises the 11 sounds | one command on a new machine instead of a 60 MB library restore. |
| `new_project.py` | makes a project wired to this skill's engine | the engine's reel generators pointed at `~/.claude/skills/ghost-editor`. |
| `fix_words.py` | rewrites the transcript word by word, timings kept | Whisper writes Urdu in Hindi script and mishears names; captions must be Roman Urdu. A `+` entry glues onto the last kept word even across Whisper's segment breaks (it used to print "+-commerce" into the caption there). |
| `cut_words.py` | moves the fixed words onto the cut | the engine expects the cut re-transcribed, which would lose the Roman Urdu (and costs ~15 min on a laptop CPU). |
| `phone_scenes.py` | lock-screen notifications, call, App Store card, WhatsApp chat, toggles, comment outro + the house CSS | the scenes the user approved, reusable; the CSS carries the collar captions and the larger UI. |

## House rules
`references/house-rules.md`: Roman Urdu captions, brand colour and real logo, captions on the collar, no boxes above the
head in a close-up, UI scaled up, noise removal on, no music bed, scan the raw for burned-in text. Each with the user's
correction that produced it.
