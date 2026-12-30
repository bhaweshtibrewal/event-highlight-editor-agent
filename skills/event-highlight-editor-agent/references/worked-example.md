# Worked example: 60 seconds from a meetup

Invented event. Mira held an evening for dog groomers. She has a 40-minute stage recording, two phone clips, a group photo and a
licensed track at 100 beats a minute. Her plan has 15 rows (`examples/plan-60s.csv`). The clips themselves are not in this repo:
the output below was made with test pictures that have the same lengths and shapes.

**First run**

```text
dropped line 11: close-up in stage.mp4 without a recorded yes
look at line 14: the same moment of phone-tables.mp4 is already used on line 9
14 cuts, 100 beats, 60.00 s at 100 bpm. Layouts: wide, tall.
Wrote render/render.sh. Read it, then run: sh render/render.sh
```

Two things she had not seen. The guest in row two never said yes to a close-up. And line 14 starts at 0:15 in a clip that line
9 already uses from 0:14 to 0:18.

She asks the guest. No answer by evening, so the row goes. Line 14 now starts at 0:22.

**Second run**

```text
14 cuts, 100 beats, 60.00 s at 100 bpm. Layouts: wide, tall.
Wrote render/render.sh. Read it, then run: sh render/render.sh
```

**Render** (the last lines)

```text
wide film
wide.mp4: 1800 frames, 60.00 s, as planned
tall film
tall.mp4: 1800 frames, 60.00 s, as planned
Look at the sheets first: one picture for each cut. The parts folder can go when you are happy.
```

1800 frames at 30 a second are 60 seconds. On the tall sheet Theo's ear is cut off: his `focus` goes from 0.4 to 0.35 and she renders
into `render-2`.

**The message with the film**

> Last Thursday in one minute. Theo's no-show rule is at 0:10. If you see yourself and would rather not, write to me and I will
> take it out today.
