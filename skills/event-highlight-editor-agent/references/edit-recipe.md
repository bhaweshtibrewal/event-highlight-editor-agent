# Edit recipe: from a folder of clips to two finished films

You need ffmpeg on the machine (https://ffmpeg.org). Ask before anything is installed. Tested with ffmpeg 9.1 on a Mac, 31
December 2026. The same commands on Windows need a shell such as WSL or Git Bash.

## 1. See a two-hour recording on a few pages

```text
ffmpeg -skip_frame nokey -i stage.mp4 -vf "fps=1/20,scale=320:-2,tile=6x10" sheet-%02d.png
```

One small picture for each 20 seconds, 60 on a page, so one page is 20 minutes. Picture in row r, column c on page p starts near
`((p - 1) x 60 + (r - 1) x 6 + c - 1) x 20` seconds. Row 4, column 3 on page 2: (60 + 18 + 2) x 20 = 1600 s = 26:40.

Choose by eye. Look for faces up, hands moving and people who look at each other. Skip slides, backs and anybody reading.

## 2. The shape of a 60-second film

At 100 beats a minute one beat is 0.6 s, so 60 s are 100 beats. A shape that works (rule of thumb):

| Part | Cuts | Seconds | What |
|---|---|---|---|
| Open | 1 | 3 | people arrive. Never the logo |
| Title | 1 | 2 to 3 | name, place, date |
| First half | 5 or 6 | 25 | room, one voice (6 to 8 s with sound), tables |
| Second half | 5 or 6 | 22 | second voice, laughter, hands, the room again |
| Close | 2 | 6 to 7 | the group, then where to go next |

Two voices at most. A sentence that needs more than 8 seconds is a post, not a cut.

**The beat of your track:** count beats for 15 seconds and multiply by 4. Do it twice. If the cuts drift from the music near the
end, the number is off by one or two.

## 3. The plan

`file,in,seconds,kind,people,consent,focus,sound`. `in` is the time in that file. `focus` is where the person stands, 0 left to 1
right: the tall film is cut around it. Without it a wide clip sits whole on a blurred copy of itself in the tall film. `sound`
yes keeps the voice and the music goes down under it. Title and end card are pictures you make, 1920 x 1080.

## 4. Render

```text
python3 S/render_plan.py plan.csv --bpm 100 --music track.m4a --out render
sh render/render.sh
```

The first line writes the script and checks the plan. It names a close-up without a yes, a cut that runs past the end of its
file and a moment you use twice. The second line makes `wide.mp4` (1920 x 1080), `tall.mp4` (1080 x 1920) and one contact
sheet for each. At the end it counts the frames: "as planned", or it stops.

Why the script and not commands by hand: a beat is seldom a whole number of frames. At 128 beats a minute it is 14.06 frames.
Rounded clip by clip, 50 cuts can end most of a second off the beat. The script counts from the start of the film.

## 5. Look, in this order

1. The two contact sheets, one picture for each cut: a cut head, closed eyes, somebody who said no, the wrong person in the middle.
2. The first frame. Chat apps show it as the picture of the film.
3. Listen once on a phone speaker: can you understand both voices?
4. Change the plan, give `--out` a new name, run again. Never repair the finished film.

## Settings and where they come from

| Setting | Value | Source |
|---|---|---|
| File | MP4, H.264, AAC, 48 kHz, index at the front of the file | YouTube upload advice, read 31 December 2026: https://support.google.com/youtube/answer/1722171 |
| Loudness | -14 LUFS, peak -1.5 dB | rule of thumb for phones and social apps. We found no figure on the platforms' own help pages |
| Frames | 30 a second | `--fps 25` if all cameras ran at 25 |

Music: keep the licence file next to the film. No licence you can show, no track.
