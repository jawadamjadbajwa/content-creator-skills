# House rules (and the correction each one came from)

Built on one real reel: a 83 s Urdu selfie recording for botvee.ai cut to 43.9 s, corrected by the user over five
previews on 2026-11-30. Add a row whenever the user corrects something.

| rule | why (what happened) |
|---|---|
| Captions in Roman Urdu for an Urdu speaker | Whisper wrote the Urdu speech in Devanagari (Hindi script); the user chose Roman Urdu. |
| The product name spelled exactly as the user gives it | Whisper heard "boughtway.i" / "bot-wi"; the real name is botvee.ai. Ask once. |
| Fix a misheard word only when the meaning is certain, and flag it | "call mein uthate" was really "call nai uthate" (they do not pick up); the caption says "nahi" and the handover asks the speaker to check. |
| Motion graphics throughout, as phone-UI moments on the spoken words | The first edit (plain captions, a few cards) got "no motion animation visible"; animated cards between talking was still not enough. The user picked phone UI scenes. |
| The brand's own colour and real logo, never a default palette | The default yellow cards got "colouring not good"; botvee's blue (#1570F0) and logo came from its own website. |
| Captions and hero words on the collar (y 1380, with a shadow) | The builder's chest line (y 1236) landed on the beard in a close-up. |
| No Figma selection boxes, pills or widgets above the head in a close-up | With the face filling the frame the only free band was the hair: the red "COD" box sat on the head ("text aise kyun aa raha hai"), and the same happened to "band ho chuke". They became hero word cards on the collar. |
| Phone UI scaled up 20-35 % | Real iPhone sizes read tiny when the phone fills a reel ("text bohat jagah aise hi hai"). |
| Noise removal always (DeepFilterNet, 20 dB cap) | "Voice shuru peeche noise": the room noise sat 27 dB under the voice; after denoising it is ~44 dB under. Full strength thins the voice. |
| No ambient music bed | The quiet bed under the opening read as more background noise. |
| Scan the raw recording for burned-in text before planning | The raw file carried the creator's own "BOTVEE.AI" sticker (32.85-35.85 s); a phone scene covers most of it, and the user is told. |
| A blank scene in snapshots = a runtime error, check the console | `K.stack(R, ["#bn1"])` built and linted fine but threw `'##bn1' is not a valid selector`, so no overlay animated at all. |
| Previews before the final, every time | The user judged motion, text and noise only by watching the preview on a phone. |
