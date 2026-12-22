---
title: "Journey: Find and use a skill"
id: find-and-use-a-skill
personas: [translator, project-lead]
version: 0.4.0
updated: 2026-12-22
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

The app at [buddhistai.org](https://buddhistai.org) has a top menu with three pages: Best AI for your work, Test AIs, Exam papers for AI. The logo opens Home ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-three-steps.md)). Home shows the whole site as three steps: 1 an exam paper, 2 a test, 3 the results. Each of the three pages shows its step and leads to the next one. A button with a globe at the top right shows the language in use and opens a menu with the four languages (each in its own script, with its English name) and the appearance: Same as device, Light, Dark ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-21-header-home-yours.md)).

| # | Where | What the person does |
| --- | --- | --- |
| 1 | Home | Presses "Find the best AI", or picks a work card: Buddhist Knowledge, Buddhist Translation or Transcription. The three steps below say where each result comes from. |
| 2 | Best AI for your work (`/find`) | Sees rankings at once, first those in the language of the site, then the others. Picks a tab: Overview, Buddhist Knowledge, Buddhist Translation, Transcription, or a task under "More tasks". Changes the language: one field, or "From" and "Into" for translation. "More filters" has search, context and who graded ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-task-rankings.md)). |
| 3 | The large ranking of a tab | Reads the Top performance (with the logo of the model's maker) and, when the costs are confirmed, the Best value and the cost for one answer. Compares up to ten AIs as bars. Reads who graded, when and how many items. Opens the full results: the page of the test, under Test AIs. Transcription has one large ranking for scanned pages and one for recordings. |
| 4 (no result) | Best AI for your work, a line or a box | Reads that there is no result in the language yet, and sees the other results. For a task without any result, reads why, then asks for help with a test, creates a test with the same task and languages, or opens What works. |
| 5 | What works (`/what-works`, in the footer, on Home and on Best AI for your work) | Reads how other people use AI for the same task. |

## Pages this journey touches

Homepage (task list, "Install the best skills"), leaderboard site, buddhist-skills README and install steps, the request form, the [Languages](../../languages/README.md) pages.

## Known problems

- Install needs Claude Code or a GitHub account for some steps (to be checked in a walkthrough).
