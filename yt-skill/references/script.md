# Script

160 to 190 words, 35 to 40 sentences, 4 to 5 words each, none over 14 words, 60 to 75 seconds.

## Line tags

`LINES` holds (tag, who, beats, text). who is `N` for the narrator, `T` for the thief. beats is the shortest slot (1 beat = 0.389 s); the voice stretches it when needed. A `*` in front of a word makes it the yellow key word. **The score is built from the tags, so the required ones must exist and be unique.**

| Tag | Required | Text |
|---|---|---|
| crime | yes, 4 beats | This guy just *ate your lunch. |
| revenge | yes, 8 beats | So you ... |
| promise | yes, 2 beats | He will *regret it. |
| trust | yes, 3 beats | Trust me. |
| time1 | yes | Minute one. |
| laugh | yes | He *laughs. |
| cocky | yes, T | one smug line |
| time2, time3, time4 | at least two | time labels. Between them any lines with free names |
| history, history2 | no | sepia page |
| nothing1, nothing2 | yes | Nothing. |
| sound | yes | the breaking sound as one word |
| crack | yes | Then he *cracks. |
| oneword | yes | One word. |
| word | yes, T | the confession word |
| wait | yes | Wait. |
| question | yes | question about the word |
| pick, a, b | yes | Tomorrow, you *pick. / A, the ... / Or B, the ... |

Order: crime, revenge, promise, trust, time1, laugh, cocky, time2, steps, time3, steps, turn, trick, nothing1, nothing2, sound, crack, oneword, word, wait, question, pick, a, b.

## Rules

- "You" is guilty. Present tense. History is one line in the middle, never at the start.
- A time label is a whole sentence. So is a single sound.
- One fact per step. Everyday words. One scientific word per episode, explained at once.
- Join steps with so, but, now, then.
- The turn starts with "But": the worst part is in the head.
- The trick: he wins for a second, then you take it away.
- The narrator never jokes about the joke.
- The confession word must fit the sheet in `series.json` and change its meaning.
- Both vote options are funny to picture and drawable.
- Do not reuse sentences from other channels.
- Read it aloud at the end. Cut anything that sounds like an advert or an essay.

## Before the voice

1. Take out the pictures: does it still make sense? Take out the sound: does second one still work?
2. Every fact has a line in `SOURCES.md`.
3. Three sentences in a row start the same way: change one, unless it builds tension.
4. No numbers as digits. Write them as words.
5. The voice prompt is one block of text for one take.
