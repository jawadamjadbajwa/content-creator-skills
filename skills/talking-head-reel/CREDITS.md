# Credits

- **Engine:** `engine/` is a trimmed copy of [ghost-editor](https://github.com/kurbaitaev/ghost-editor) v0.3 by
  kurbaitaev, MIT licence (`LICENSE-ghost-editor.txt`). Changes are listed in `CHANGES.md`. The Clean OS style was
  reverse-engineered by ghost-editor's author from @yashmotions' Apple-style edits.
- **Renderer:** [HyperFrames](https://www.npmjs.com/package/hyperframes), fetched by `npx` at the version in
  `engine/scripts/HF_VERSION`.
- **Fonts:** `engine/templates/fonts` (Inter, Inter Tight, Geist, Playfair Display, Montserrat, Oswald, Unbounded,
  JetBrains Mono, Caveat): SIL Open Font Licence.
- **Sounds:** 11 Mixkit free sound effects (commercial use allowed, no redistribution as-is), downloaded by
  `scripts/setup.py` on each machine and not included here.
- **Face model:** OpenCV Zoo YuNet (MIT), downloaded on first use. **Speech:** OpenAI Whisper (MIT).
  **Noise removal:** DeepFilterNet (MIT / Apache-2.0).
