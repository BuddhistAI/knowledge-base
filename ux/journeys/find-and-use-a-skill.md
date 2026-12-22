---
title: "Journey: Find and use a skill"
id: find-and-use-a-skill
personas: [translator, project-lead]
version: 0.2.0
updated: 2026-12-21
---

# Journey: Find and use a skill

[← UX reviews](../README.md) · Personas: [Translator](../personas/translator.md), [Project lead](../personas/project-lead.md)

**Goal:** a person finds the best AI solution for their task and language, and uses it on their own work.

**Done when:** the person has used a skill or a model on their own text, or knows that none exists yet and has asked for one.

## Steps today (2026-11-18)

| # | Where | What the person does |
| --- | --- | --- |
| 1 | [Homepage](https://buddhistai.github.io/) | Reads what BuddhistAI is and picks their task in the task list. |
| 2 | [Leaderboard](https://buddhistai.github.io/buddhist-benchmarks/) | Opens the task and language. Compares the **Top performance** and **Best value** rows, the "No skill" baseline and the cost per 100 pages. |
| 3 | [buddhist-skills](https://github.com/BuddhistAI/buddhist-skills) | Installs the best skills as a Claude plugin, or copies one skill's `SKILL.md`. |
| 4 | Their own AI tool | Uses the skill on their own text. |
| 5 (no tool yet) | [Request form](https://github.com/BuddhistAI/buddhist-skills/issues/new?template=request.yml) | Asks for a solution for a task that is not covered. |

## Steps on buddhistai.org (2026-12-22)

The app at [buddhistai.org](https://buddhistai.org) now has a top menu: Home, Find AI, Rank AI, AI test papers, What works ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-20-first-principles-navigation.md); names since 2026-12-22, [design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-clearer-menu-names.md)). A button with a globe at the top right shows the language in use and opens a menu with the four languages (each in its own script, with its English name) and the appearance: Same as device, Light, Dark ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-21-header-home-yours.md)).

| # | Where | What the person does |
| --- | --- | --- |
| 1 | Home | Reads the two doors and picks "Find the best AI", or a work card: Buddhist Knowledge, Buddhist Translation or Transcription. |
| 2 | Find AI (`/find`) | Sees results at once (all tasks, all languages or the last ones chosen, Top performance). Picks a preset (Knowledge, Translation, Transcription) or a task under "More tasks". To narrow the list, sets the language of the material and of the result and chooses "Top performance" or "Best value". On phones and tablets these sit under one button, "Languages and filters", which says what is applied ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-21-results-first.md)). |
| 3 | Find AI cards | Reads who judged, when, the Top performance and, when the costs are confirmed, the Best value and the cost for one answer. Opens the full evidence under Rank AI (the evaluation page). |
| 4 (no result) | Find AI empty state | Reads why there is no result, then creates an evaluation, asks for help, or opens What works. |
| 5 | What works (`/what-works`) | Reads how other people use AI for the same task. |

## Pages this journey touches

Homepage (task list, "Install the best skills"), leaderboard site, buddhist-skills README and install steps, the request form, the [Languages](../../languages/README.md) pages.

## Known problems

- Install needs Claude Code or a GitHub account for some steps (to be checked in a walkthrough).
