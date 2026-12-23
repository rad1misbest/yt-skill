# yt-skill: animated revenge Shorts with Claude Code

A free skill for Claude Code that makes a finished vertical Short. A cartoon thief eats your lunch, and you get your revenge with a harmless, scientifically accurate punishment.

![Five frames from an episode made with the skill](docs/preview.jpg)

Made by **Radim Know**. Tutorials and new episodes: **https://www.youtube.com/@radimknow**

## What it does

1. Suggests a punishment and checks the facts, with a source for each one
2. Writes the script and waits for your approval
3. Gives you one block of text for the voice
4. Cuts your recording into lines and gives the thief a different voice
5. Draws the episode, composes the music, cuts to the beat and renders the video
6. Writes the title, description and pinned comment

The pictures and the music are made in code. The skill doesn't use an image, video or music generator. It never uploads anything.

## What you need

- [Claude Code](https://code.claude.com/docs/en/overview) with a paid Claude plan
- Python 3.10 or newer
- FFmpeg with rubberband
- A voice: your own recording, or any voice generator that lets you publish the result

The skill checks what is missing on the first run and asks before it installs anything. The Python packages are:

```
pip install numpy scipy soundfile Pillow faster-whisper skia-python
```

It has been used on Windows 11 with Python 3.13. Mac and Linux are untested. If you try it there, please open an issue and tell me how it went.

## Install

1. Click the green **Code** button above, then **Download ZIP**.
2. Unzip it and move the inner folder called `yt-skill` (the one with `SKILL.md` in it) here:
   - Windows: `C:\Users\<you>\.claude\skills\yt-skill`
   - Mac and Linux: `~/.claude/skills/yt-skill`

   Create the `skills` folder if you don't have one.
3. Open Claude Code and type `/yt-skill`.

The first question is where to save your videos. Finished ones end up in the `finished` folder there.

## Make it your own

Think of this as a recipe. You get the ingredients and the steps, and you season it to your own taste.

**Change it before you publish.** YouTube doesn't monetize channels whose videos feel interchangeable or look like they came from one template ([policy](https://support.google.com/youtube/answer/1311392)). If everybody uploads the same thief with the same voice, that is what it will look like.

Tell Claude what you want, for example:

- "Replace the thief with a girl in a red raincoat."
- "Make the main character my cat."
- "The crime is stealing parking spots."
- "Move everything to a pirate ship and change the colors."
- "Give me a different rhythm for the music."

And use your own voice if you can. A phone recording is good enough.

## Good to know

- Getting to this result took me several hours of testing. With the finished skill, my first full episode (62 seconds) then took about 13 minutes and roughly 320,000 tokens with Claude Opus 5.6, not counting cache reads. Yours will differ.
- Nobody can promise you views. The skill gives you the format and the work behind it.
- ElevenLabs needs a paid plan if you want to earn money with the voice ([terms](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform)).
- Please don't copy characters, sentences or recordings from other channels.

## License

[MIT](LICENSE). Use it, change it and publish your videos, also commercially. The `engine/lib` folder contains [skia-python](https://github.com/kyamagu/skia-python) under its own license, which is included there.
