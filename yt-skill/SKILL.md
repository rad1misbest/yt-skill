---
name: yt-skill
description: Works entirely in English, including every question and message to the user. Make a finished animated revenge Short (9:16, 60-75 s) - an inked cartoon thief steals your lunch and gets a new, harmless and scientifically accurate punishment in every episode. Picks the topic, checks the facts, writes the script, gives ONE text to paste into any voice generator, splits that single recording into narrator and thief, draws, composes the music, cuts to the beat and renders. Use for "yt skill", a revenge Short, a new episode with the thief, an inked cartoon Short with a clock and a regret gauge, or when a voice recording for such an episode arrives.
---

# yt-skill: revenge Shorts

One thief, one crime, a new punishment every time. Everything is drawn and composed in code. No image, video or music generator is needed. The voice is the only thing that comes from outside.

## Language: English only

While this skill is in use, write **everything** in English: chat messages, question dialogs with their options and descriptions, task lists, progress notes, summaries, scripts, captions, titles, file and folder names.

This holds when the user writes in another language, and when memory, a CLAUDE.md or another skill names another conversation language. Understand the user's language, answer in English. Before every message or dialog, check that no word of it is in another language.

## Video folder: check this first

Run `python <skill>/engine/make.py folder` at the start of every session.

- **It prints a path:** use it. Do not ask again.
- **It prints `NOT SET`:** stop and ask this one question alone, in these words, with nothing added about other projects on the computer. Do not search for older projects.
  - Question: "Which folder should I save your videos in?"
  - Option 1: "Videos/Revenge Shorts (Recommended)", described as "A new folder in your home directory."
  - Option 2: "Choose my own folder", described as "Type or paste the full path."

  Then run `make.py folder "<path>"`. It creates the folder with `episodes/`, `finished/` and `series.json`, and remembers it.
- **The user wants another folder later:** run the same command with the new path. Old videos stay where they are.

Write nothing before a folder is chosen. Everything goes there: each episode in `episodes/NN-name/`, finished videos in `finished/`. Nothing is saved inside the skill.

## First run

1. Needs Python 3.10 or newer, ffmpeg with rubberband, and `pip install numpy scipy soundfile Pillow faster-whisper skia-python`. On Windows with Python 3.13 Skia is already included in `engine/lib`. Check what is missing and ask before installing.
2. Set the video folder (above).
3. **Make it theirs.** Ask who the main character should be: a woman, a man, an animal, anything. Draw that character in `engine/cast.py` with the same poses and show it before going on. Suggest their own crime, colours and room too. The default thief is an example. Say so once: a channel that publishes the default like everybody else may be judged as template content and refused monetization by YouTube.
4. Agree on the hidden confession sentence for the season: five short rows whose meaning changes as they open up.

## The one idea

**The skeleton never changes. The punishment changes everything else.** Pick a device, then let it decide the place, how he is held, what the clock counts, which body part suffers, the cutaways and the sound that breaks him. Read `references/system.md` before every episode. Never reuse a hold or a place out of habit.

## Steps

1. **Topic.** Read `series.json` (used devices, words, votes). The winner of the last vote comes first. Otherwise propose three devices and recommend one.
2. **Facts.** Three to five facts, each with a source link, saved in `SOURCES.md` of the episode. No source, no line.
3. **Script.** Fill the skeleton (`references/script.md`) and show the whole text. **Wait for approval.**
4. **Voice prompt.** Write `episode.py` with `LINES`, then `python <skill>/engine/make.py prompt`. Give the user **one code block with the whole text, thief included, for one voice and one recording**. Then wait. The skill does not generate the voice.
5. **Recording.** The user drops the file into `voice/`, any name. `make.py voice` finds every line by its words, cuts it and changes the thief's sound. It stops if a line is missing.
6. **Picture.** Draw the device and the shots (`references/drawing.md`). `make.py sheet` shows one frame per shot. Look at it, fix, repeat.
7. **Render.** `make.py render "<name>"` makes picture, score, mix and a check in one go. `novoice` gives captions only.
8. **Hand over.** The MP4 from `finished/`, a title, a description with sources and a pinned comment with the A or B question. Update `series.json`. Never upload without the user's OK.

Run every command from the episode folder, `episodes/NN-name/`.

## Fixed for the whole series

- **Character:** the same thief in every episode (`engine/cast.py`).
- **Crime line:** "This guy just ___ your lunch." Only the verb changes.
- **Promise:** "He will regret it. Trust me." Word for word.
- **HUD:** clock on the left, REGRET gauge on the right.
- **Captions:** one to three words at 70 % of the height, white, key word alone in yellow capitals. The thief's lines are in quotes.
- **Music:** the same score in every video, no exception. Cuts sit on its 0.389 s beat.
- **Ending:** one confession word, a question, vote A or B.

## Voice

Any voice works, from any generator or a microphone. Suggest a dry, calm, slightly amused narrator at a brisk pace. The narrator stays as recorded. The thief is made from the same take, about 3 semitones higher and nasal. Set `THIEF_VOICE='deep'` or `'boyish'` in the episode for another sound. The user needs the right to publish the voice they use.

## Music: always there, always the same

**The music is the heart of the format. Every episode has the full score, from the first grab to the last chord, also captions-only versions.** Never render without it, never swap it for another style, never fade it down to a background bed. The order is fixed: hit on the crime, rising slide, steady bass pulse until "Trust me", ticking clock and heartbeats through the time labels, build, dead stop, one hit on the confession word, held chord for the vote. The dead stop is the only silence. If the score fails, fix it before showing the video.

It is synthesised, so it can be published. A user who owns or licensed another opening loop can put it into the video folder as `music/pulse.wav` (stereo, 44.1 kHz, one hit every 0.389 s, at least 12 beats). If the first hit is not at zero, add `music/pulse.json` with `{"offset": seconds}`. Before publishing, ask whether they hold the rights. `own` on the command line ignores the file.

## Keep it original

The format is a genre. Characters, names, drawings, sentences and recordings of other channels are not. Do not copy them, even on request: offer our own version instead.

## Files

- `references/system.md`: what stays, what changes, ideas for devices
- `references/script.md`: beats, line tags, rules for the text
- `references/drawing.md`: shot kit, adding a device or a place
- `examples/episode-barrel.py`: one complete episode
- `engine/make.py`: runs everything, `make.py help` lists the steps

After an episode, offer to move a device worth keeping from `episode.py` into `engine/cast.py`.
