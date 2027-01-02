# Changelog

All notable changes to Event Highlight Editor Agent are listed here. Versions follow semantic versioning.

## v0.5.4

- Fixed: a saved answer from `.crew/` won over an option that you typed in its short form. Typing the start of an option now counts the same as typing it in full.

## v0.5.3

Script fixes only. Each has a test that failed before and passes now.

- Fixed: `beat_plan.py` kept a close-up when nobody was named in `people`. It now drops every close-up without a yes, like `render_plan.py`.
- Fixed: `beat_plan.py` read only the old `clip,seconds` table, so the same `plan.csv` as `render_plan.py` lost every file name and in
  time. It now reads both tables, and `--out` keeps `file` and `in`.
- Fixed: `beat_plan.py --bpm 0` stopped with a crash. It now asks for 30 to 300. `--out` never writes over an existing file.
- Fixed: `render_plan.py` had no way to cap the title card. New `--title-max`, plus `--min` and `--max` that name a film outside the length.
- Without ffprobe, `render_plan.py` now says that a tall phone clip would be cropped as if it were wide.

## v0.5.2

- The page has a new title: "Event Highlight Editor: turn hours of event footage into one short film". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.1

**If you made a `render.sh` with v0.5.0, make it again before you use it on music from somebody else.**

- Fixed: `render.sh` read the loudness out of everything ffmpeg prints and that includes the title and comment of the music file. A made-up title could add its own steps to the ffmpeg command, for example one that empties a file of yours. It now reads only ffmpeg's own last block and takes nothing but plain numbers.
- Fixed: silent music stopped with a hard ffmpeg error. It now says that the loudness could not be measured.

## v0.5.0

- New `scripts/render_plan.py`: turns the plan into a script for ffmpeg that cuts on the beat by exact frames, builds a wide and a tall film, keeps chosen voices over the music, sets the loudness and makes a contact sheet for each. It names a close-up without a yes, a cut past the end of a file and a moment used twice.
- `references/edit-recipe.md` is rewritten: how to see a long recording on a few pages, the shape of a 60-second film, the plan and the settings with their source.
- New worked example and `examples/plan-60s.csv`.
- Consent holds back close-ups, no longer the whole start. `SKILL.md` is shorter and setup is optional.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `event-highlight-editor-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
