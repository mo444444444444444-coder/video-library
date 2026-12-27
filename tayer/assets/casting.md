# Episode 1 voice track — rebuild manifest

The original 62-line track died with the production workspace on Dec 24. This folder is what is needed to rebuild it with the `speak` tool instead of edge-tts.

- `lines.tsv` / `lines.json` — one row per line: id, target filename, speaker key, character name, scene, the exact Arabic text, and the edge-tts settings the old track used (as a casting reference, not to be reused).
- Target filenames: `l01.wav` … `l62.wav`, placed in `audio/lines/` (the pipeline expects `/workspace/tayer/audio/lines`; `layout.py` reads the sample rate from each file, but `audio.py` mixes at 48000, so every WAV must be **48000 Hz, mono, 16-bit**).

## Casting, from the model sheets

| key | lines | who | what the voice must do |
|---|---|---|---|
| youssef | 23 | يوسف، 17 | young, quiet, swallows the ends of words, never raises his voice |
| youssef_vo | 3 | his inner voice | same voice, calmer and slower than his speaking voice |
| bilal | 12 | بلال، 18 | high, laughs close to the mic, lifts the end of sentences |
| nagia | 7 | نجاة، 44 | warm, low, slow, a small laugh at the end |
| nagia_off | 2 | نجاة من تحت | same woman, louder, calling up two floors |
| ragab | 5 | رجب، 50 | thick, short breath, short sentences |
| karim | 5 | كريم، 29 | confident, fast rhythm, a half-second stop before the key word |
| salma | 2 | سلمى، 21 | fast, sharp, cuts people off |
| saleh | 2 | الأستاذ صالح، 50 | flat, reading from a paper |
| student | 1 | a boy in the hall | whispering sideways |

One voice per character, used for every one of that character's lines. Record the chosen `speak` voice and style for each key at the bottom of this file so episode 2 casts identically.

## Chosen voices (to be filled when recorded)

| key | speak voice | style / direction |
|---|---|---|
| | | |

## Chosen voices (filled — episode 1 recorded Dec 25)

| key | speak voice | style / direction |
|---|---|---|
| youssef | Achird | 17, Cairo, quiet and a little tired; swallows word endings, never raises his voice, Egyptian colloquial |
| youssef_vo | Achird | same voice as inner voice; calmer and slower, close and low |
| bilal | Puck | 18, high bright, laughs close to the mic, lifts sentence ends |
| nagia | Sulafat | 44, warm low slow, small laugh at phrase ends |
| nagia_off | Sulafat | same woman calling up two floors: louder, projected, still warm |
| ragab | Algenib | 50, thick heavy, short breaths, clipped sentences |
| karim | Orus | 29, confident and fast, half-second stop before the key word |
| salma | Kore | 21, fast and sharp, cuts in without softening |
| saleh | Sadaltager | 50, flat and level, reading from paper, no emotion, formal Arabic |
| student | Puck | a boy in the corridor whispering sideways |

All 62 files delivered as 48000 Hz, mono, 16-bit PCM, named l01.wav … l62.wav. Total speech 203.0 s.
