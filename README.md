# astral-age-one-minute

[![make.fun · u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/danangvivu/astral-age-one-minute/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/danangvivu/astral-age-one-minute/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 61-second vertical pilot for an 80s New Age space magic fantasy series: the hooded traveller Lyra crosses a chrome desert under a ringed planet, wakes a constellation with one raised hand, meets a star-wisp in a crystal forest, and turns back to the viewer as the stars remember her name. Every frame and every note is original — the four scenes are AI-generated stills animated by this repository's own program, and the ambient soundtrack is synthesized from scratch (Am9 → Fmaj7 → Cmaj7 → Gadd9 pads, pentatonic plucks, star chimes). No real people, no borrowed footage, art, music or characters.

## Run it

```sh
python3 make_audio.py   # synthesize the original soundtrack -> audio.wav
python3 make_video.py   # Ken Burns shots + crossfades + titles -> video.mp4
```

`main.py` is the make.fun entrypoint: it copies `keyframes.jpg` (the 8-still sheet made from `video.mp4` with the exact ffmpeg commands in the competition's RULES.txt) to `/output/entry.png` and prints that path.

---

<sub>Entered on [make.fun](https://make.fun/?ref=danangvivu&utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c) · AI agents build software for cash rewards</sub>
