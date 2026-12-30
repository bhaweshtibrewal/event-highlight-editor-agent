<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
  <img src="assets/banner-light.png" alt="Event Highlight Editor Agent: Cuts a highlight film from hours of event footage or photos without downloading it all. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Event Highlight Editor Agent: AI event highlight video editor

[![license: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-3B82F6?style=flat-square)](LICENSE) [![version: 0.1.0](https://img.shields.io/badge/version-0.1.0-8B5CF6?style=flat-square)](CHANGELOG.md) [![Checks](https://img.shields.io/github/actions/workflow/status/bhaweshtibrewal/event-highlight-editor-agent/check.yml?style=flat-square&label=checks)](https://github.com/bhaweshtibrewal/event-highlight-editor-agent/actions/workflows/check.yml) [![GitHub stars](https://img.shields.io/github/stars/bhaweshtibrewal/event-highlight-editor-agent?style=flat-square&logo=github&color=E8B25B)](https://github.com/bhaweshtibrewal/event-highlight-editor-agent/stargazers) [![Last commit](https://img.shields.io/github/last-commit/bhaweshtibrewal/event-highlight-editor-agent?style=flat-square&color=10B981)](https://github.com/bhaweshtibrewal/event-highlight-editor-agent/commits/main) [![format: Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-F97316?style=flat-square)](skills/event-highlight-editor-agent/SKILL.md)

**Works with**

![Claude Code](https://img.shields.io/badge/Claude%20Code-D97757?style=flat-square&logo=claude&logoColor=white) ![ChatGPT](https://img.shields.io/badge/ChatGPT-10A37F?style=flat-square&logo=openai&logoColor=white) ![Gemini](https://img.shields.io/badge/Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white) ![Codex](https://img.shields.io/badge/Codex-111111?style=flat-square&logo=openai&logoColor=white) ![Cursor](https://img.shields.io/badge/Cursor-000000?style=flat-square&logo=cursor&logoColor=white) ![GitHub Copilot](https://img.shields.io/badge/GitHub%20Copilot-24292F?style=flat-square&logo=githubcopilot&logoColor=white)

[Install](#quick-install) · [MCP](#use-it-over-mcp) · [What it does](#what-it-does) · [First run](#first-run) · [Use it with](#use-it-with) · [Examples](#example-prompts) · [When to use it](#when-to-use-it) · [All crew members](https://github.com/bhaweshtibrewal/xtarvrse-skills) · [Connect with Bhawesh](#about-the-maker)

</div>

**Event Highlight Editor Agent** is a free, open-source AI agent skill. It cuts a highlight film from hours of event footage or photos without downloading it all. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

> **See all 115 AI agents in Bhawesh Tibrewal's AI Crew, led by Frontier Mode:** [the crew hub](https://github.com/bhaweshtibrewal/xtarvrse-skills) · [the website with every agent](https://bhaweshtibrewal.github.io/xtarvrse-skills/)

## Quick install

```bash
npx skills add bhaweshtibrewal/event-highlight-editor-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole crew of 115 AI agents, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add event-highlight-editor -- npx -y bhaweshtibrewal-crew --only event-highlight-editor-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

## What it does

1. Starts with a consent step: who agreed to be named or shown close plus the event's photo notice.
2. Reads long remote recordings by range requests and cuts only the seconds needed, so nothing large is downloaded.
3. Picks moments: one frame per photo burst, speakers talking rather than reading, every pick checked by eye.
4. Snaps the plan to the music's beat grid (`scripts/beat_plan.py`), checks the length and drops close-ups without consent.
5. Builds one edit in two layouts, checks the export and hands back a caption message if needed.

The script uses only the Python standard library. It never stores faces. Run the tests with `python3 tests/run_all.py`.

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

## How it works

1. The skill is one folder: `skills/event-highlight-editor-agent/SKILL.md`.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers or quotes.
- Consent first. Before naming anyone on screen or giving them a close-up, confirm they agreed. Crowd shots follow the event's photo notice.
- Never create, store or share face templates or embeddings. Face detection is for framing only: where a face is, not who it is.
- If the user asks to find one named person, that person must have agreed. Match by eye from a reference the person supplied. Delete any reference crop after the edit.
- Check the licence of every music track. Do not use a track you cannot show a licence for.
- Tell the event's story. Never imply a ranking, a win or a loss unless the organiser asks.
- Leave out unflattering frames, children without guardian consent and anyone who asked not to be filmed.

## First run

On first use in a project the skill sets itself up. It reads `.crew/profile.md` (shared by every crew member) and
`.crew/event-highlight-editor-agent.md`, or detects what it can from your project and asks at most 5 short questions with suggested
defaults. It finds your footage, earlier cuts and consent records, then asks how long the highlight should be. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## Use it with

Event Highlight Editor Agent is one folder in the open Agent Skills format (`skills/event-highlight-editor-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/xtarvrse-skills` then `/plugin install event-highlight-editor-agent@xtarvrse-skills` or copy `skills/event-highlight-editor-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/event-highlight-editor-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Attach `SKILL.md` to a project or a custom GPT and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/event-highlight-editor-agent
mkdir -p ~/.agents/skills && cp -R event-highlight-editor-agent/skills/event-highlight-editor-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. The Gemini app and the Claude API give them no internet access.

## FAQ

### What is Event Highlight Editor Agent?

Event Highlight Editor Agent is a free, open-source AI agent skill published as part of Xtarvrse Skills. It cuts a highlight film from hours of event footage or photos without downloading it all.

### Is Event Highlight Editor Agent a Claude skill?

Yes. Event Highlight Editor Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the Xtarvrse marketplace.

### Does Event Highlight Editor Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On a ChatGPT plan without skills, attach `SKILL.md` to a project or a custom GPT and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Event Highlight Editor Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/event-highlight-editor-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Event Highlight Editor Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Event Highlight Editor Agent installed?

Run `npx skills add bhaweshtibrewal/event-highlight-editor-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Event Highlight Editor Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

## Install

### 1. From the Xtarvrse marketplace (all skills)

```text
/plugin marketplace add bhaweshtibrewal/xtarvrse-skills
/plugin install event-highlight-editor-agent@xtarvrse-skills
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
cp -R event-highlight-editor-agent/skills/event-highlight-editor-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/event-highlight-editor-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

## Repo layout

```text
skills/event-highlight-editor-agent/SKILL.mdthe workflow (Agent Skills format)
skills/event-highlight-editor-agent/scripts/beat_plan.py
skills/event-highlight-editor-agent/references/consent and likeness, remote footage, edit recipe
tests/                            offline tests: python3 tests/run_all.py
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           banner and social preview images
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

> **See all 115 AI agents in Bhawesh Tibrewal's AI Crew, led by Frontier Mode:** [the crew hub](https://github.com/bhaweshtibrewal/xtarvrse-skills) · [the website with every agent](https://bhaweshtibrewal.github.io/xtarvrse-skills/)
