<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Event Highlight Editor Agent: Turn a plan into a film cut on the beat, with no close-up nobody agreed to. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Event Highlight Editor: turn hours of event footage into one short film

AI event highlight video editor: an AI agent skill for any AI assistant or agent.

<h3>Turn a plan into a film cut on the beat, with no close-up nobody agreed to.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.3" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/event-highlight-editor-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="From the worked example: a close-up without a yes and a moment used twice are found, then a wide and a tall film of 60 seconds." width="100%"></picture></p>

</div>

**Event Highlight Editor Agent** is a free, open-source AI agent skill. It turns a table of moments into a script for ffmpeg that cuts a wide and a tall film on the beat and holds back close-ups without a yes. It also cuts a highlight film from hours of event footage or photos without downloading it all. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>No consent, no close-up</h3>

<img align="right" src="assets/row-1.svg" alt="No consent, no close-up: a captured run" width="470">

A close-up of a person whose consent is not recorded is dropped from the plan and named in the output.

<br clear="all">

<h3>Say yes and the shot stays</h3>

<img align="right" src="assets/row-2.svg" alt="Say yes and the shot stays: a captured run" width="470">

Once consent is recorded for the speaker, the same close-up stays in and the film runs a little longer.

<br clear="all">

<h3>Agreement is written down first</h3>

<img align="right" src="assets/row-3.svg" alt="Agreement is written down first: quoted from the worked example" width="470">

Before any edit it asks the organiser who may be shown close, who must not appear and how each person agreed.

<br clear="all">

**What it won't do:** planning a launch video from a product (use the [Launch Video Producer Agent](https://github.com/bhaweshtibrewal/launch-video-agent)) or writing the posts that carry the film (use the [Social Content Creator Agent](https://github.com/bhaweshtibrewal/social-content-creator-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

### Makes the film, not only the plan

`render_plan.py` turns a table of moments into a script for ffmpeg. One run gives a wide film and a tall one, cut on the
beat, with the voices kept and the music lowered under them, plus a contact sheet for each. Before that it reads your files and
says what is wrong with the plan. Captured with test pictures in place of real footage:

```text
$ python3 render_plan.py plan-60s.csv --bpm 100 --music track.m4a --out render
dropped line 11: close-up in stage.mp4 without a recorded yes
look at line 14: the same moment of phone-tables.mp4 is already used on line 9
14 cuts, 100 beats, 60.00 s at 100 bpm. Layouts: wide, tall.
Wrote render/render.sh. Read it, then run: sh render/render.sh
```

After the two fixes, the render ends with:

```text
wide film
wide.mp4: 1800 frames, 60.00 s, as planned
tall film
tall.mp4: 1800 frames, 60.00 s, as planned
Look at the sheets first: one picture for each cut. The parts folder can go when you are happy.
```

It needs [ffmpeg](https://ffmpeg.org) on your machine. It is never installed for you.

1. Keeps a consent list: who agreed to be named or shown close plus the event's photo notice.
2. Reads long remote recordings by range requests and cuts only the seconds needed, so nothing large is downloaded.
3. Picks moments: one frame per photo burst, speakers talking rather than reading, every pick checked by eye.
4. Snaps the plan to the music's beat grid (`scripts/beat_plan.py`), checks the length and drops close-ups without consent.
5. Writes the ffmpeg script for a wide and a tall film (`scripts/render_plan.py`), renders them, checks the frame count and hands back a message for the people in it.

The scripts use only the Python standard library. The render needs ffmpeg. It never stores faces. Run the tests with `python3 tests/run_all.py`.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/event-highlight-editor-agent
cd event-highlight-editor-agent/examples
python3 ../skills/event-highlight-editor-agent/scripts/beat_plan.py plan.csv --bpm 100 --min 40 --max 50
python3 ../skills/event-highlight-editor-agent/scripts/beat_plan.py plan-signed.csv --bpm 100 --min 40 --max 50
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/event-highlight-editor-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only event-highlight-editor-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

On first use in a project the skill sets itself up. It reads `.crew/profile.md` (shared by every crew member) and
`.crew/event-highlight-editor-agent.md`, or detects what it can from your project and asks at most 3 short questions with suggested
defaults. It finds your footage, earlier cuts and consent records, then asks how long the highlight should be. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## How it works

1. The skill is one folder: `skills/event-highlight-editor-agent/SKILL.md`.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown plus two standard-library Python scripts (`beat_plan.py`, `render_plan.py`) that run only when you call them. No account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, names or quotes.
- Nobody is named or shown close without a recorded yes. Children only with a guardian's written yes.
- Never create, store or share face templates. Finding where a face is, is fine. Finding whose face it is, is not.
- To find one named person, that person agreed first. Match by eye, then delete the reference.
- No track without a licence you can show.
- Never write over source files or an earlier render.
- Leave out unflattering frames and anyone who asked not to be filmed. Do not imply a win, a loss or a ranking.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "We have a full day of stage recording. Make a one minute highlight."
- "Turn these 300 event photos into a short film with music."
- "We need the highlight in both wide and vertical."
- "Find the moments where the keynote speaker is talking, not reading."
- "The footage is on a shared drive and too big to download."

## Example prompts

```text
We have a long stage recording on a shared drive and a few hundred photos. Make a one minute highlight in wide and vertical. Here is the consent list.

Plan the cuts for a 120 BPM licensed track so the film lands between 60 and 70 seconds.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Event Highlight Editor Agent is one folder in the open Agent Skills format (`skills/event-highlight-editor-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/event-highlight-editor-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install event-highlight-editor-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/event-highlight-editor-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only event-highlight-editor-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/event-highlight-editor-agent
mkdir -p ~/.agents/skills && cp -R event-highlight-editor-agent/skills/event-highlight-editor-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Event Highlight Editor Agent?

Event Highlight Editor Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It turns a table of moments into a script for ffmpeg that cuts a wide and a tall film on the beat and holds back close-ups without a yes. It also cuts a highlight film from hours of event footage or photos without downloading it all.

### Does Event Highlight Editor Agent work with my AI assistant?

Yes. Event Highlight Editor Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Event Highlight Editor Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Event Highlight Editor Agent installed?

Run `npx skills add bhaweshtibrewal/event-highlight-editor-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Event Highlight Editor Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install event-highlight-editor-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/event-highlight-editor-agent
/plugin install event-highlight-editor-agent@event-highlight-editor-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/event-highlight-editor-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/event-highlight-editor-agent
cp -R event-highlight-editor-agent/skills/event-highlight-editor-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/event-highlight-editor-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/event-highlight-editor-agent/SKILL.mdthe workflow (Agent Skills format)
skills/event-highlight-editor-agent/scripts/beat_plan.py, render_plan.py
skills/event-highlight-editor-agent/references/consent and likeness, remote footage, edit recipe
tests/                            offline tests: python3 tests/run_all.py
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/event-highlight-editor-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/event-highlight-editor-agent/issues/new?template=agent-got-it-wrong.yml&agent=Event%20Highlight%20Editor%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/event-highlight-editor-agent/edit/main/skills/event-highlight-editor-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Event Highlight Editor Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
