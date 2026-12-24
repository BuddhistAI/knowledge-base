---
title: "Journey: Find and use a skill"
id: find-and-use-a-skill
personas: [translator, project-lead]
version: 0.6.1
updated: 2026-12-24
---

# Journey: Find and use a skill

[← UX reviews](../README.md) · Personas: [Translator](../personas/translator.md), [Project lead](../personas/project-lead.md)

**Goal:** a person finds the best AI solution for their task and language, and uses it on their own work.

**Done when:** the person has used a skill or a model on their own text, or knows that none exists yet and has asked for one.

## Steps today (2026-11-18)

| # | Where | What the person does |
| --- | --- | --- |
| 1 | [Homepage](https://buddhistai.github.io/) | Reads what BuddhistAI is and picks their task in the task list. |
| 2 | [Leaderboard](https://buddhistai.github.io/buddhist-benchmarks/) | Opens the task and language. Compares the **Best performance** and **Most efficient** rows, the "No skill" baseline and the cost per 100 pages. |
| 3 | [buddhist-skills](https://github.com/BuddhistAI/buddhist-skills) | Installs the best skills as a Claude plugin, or copies one skill's `SKILL.md`. |
| 4 | Their own AI tool | Uses the skill on their own text. |
| 5 (no tool yet) | [Request form](https://github.com/BuddhistAI/buddhist-skills/issues/new?template=request.yml) | Asks for a solution for a task that is not covered. |

## Steps on buddhistai.org (2026-12-22)

The app at [buddhistai.org](https://buddhistai.org) has a top menu with four pages: Best AI for your work, Test AIs, Exam papers for AI, Improve AI. The logo opens Home ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-three-steps.md)). Home shows the whole site as three steps: 1 an exam paper, 2 a test, 3 the results. Each of the first three pages shows its step and leads to the next one. A button with a globe at the top right shows the language in use and opens a menu with the four languages (each in its own script, with its English name) and the appearance: Same as device, Light, Dark ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-21-header-home-yours.md)).

| # | Where | What the person does |
| --- | --- | --- |
| 1 | Home | Sees the Result of the day beside the title: a small ranking of one kind of work (the best AI, then the next four), another one every day, with "Show another result" and a link to the ranking. Directly below: the three kinds of work, each a link to its results. Then a real question from a test, the newest tests and results, and one gap where help is needed ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-overview-and-homepage.md), [the card](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-result-card.md)). Presses "Find the best AI", or picks a work card: Buddhist Knowledge, Buddhist Translation or Transcription. The three steps below say where each result comes from. |
| 2 | Best AI for your work (`/find`) | Sees rankings at once, in the language of the site. Picks a tab in one row that moves sideways: Overview, Buddhist Knowledge, Speech transcription (STT), Image transcription (OCR), Buddhist Translation and other tasks. Tasks with results come first; the others follow in a lighter color ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-simpler-rankings.md)). Changes the language in the title of the results, for example "Results in English"; translation has two ("from", "into"). The list has a search, and shows first the languages with results and how many tests each has ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-language-in-the-title.md)). The sign for filters has search, context and who graded ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-task-rankings.md)). |
| 2b | Overview | Sees the best three AIs of each main kind of work side by side (on a phone, one under the other), each with what the numbers are and the most efficient AI or "To be measured". The (i) beside each title says what was tested, who graded and when ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-less-text-rankings.md)). A kind of work without results in the chosen language has no bars, only links to the languages that have some. There is no overall score. A column opens the tab of its kind of work. The other tests follow as small rankings. |
| 3 | The large ranking of a tab | Sees only the title, two picks side by side, the bars and one link ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-less-text-rankings.md)). The picks: Best performance (with the logo of the model's maker, its number, and how far it is ahead or that it is close to number 2) and Most efficient, with the cost for one answer. When the costs are not confirmed, the second says "To be measured" and why. The (i) beside the title says what the test is: how many questions, in which language, about which tradition, who graded and when. Compares up to 15 AIs in one large bar chart: the best AI has the tallest bar. The numbers go from 0 to 100: wins in 100 comparisons with the other AIs (an estimate), or characters right out of 100. A thin line on each bar shows how far the number can move by chance. The (i) of Best performance says what the number means and what the thin lines are. When several tests count, the score is their average, and each test stands below the chart. Opens the full results: the page of the test, under Test AIs. It has one line of facts, the same two picks and chart, an example question, then the table ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-rankings-with-charts.md)). The card Transcription on Home opens both kinds on one page. |
| 4 (no result) | Best AI for your work, a column of Overview, a line or a box | In Overview, a kind of work without a result keeps its column, without bars, and says "See how to help". On a tab, reads that there is no result in the language yet, and gets links to the languages that have results. For a task without any result, reads why, then asks for help with a test, creates a test with the same task and languages, or opens What works. |
| 5 | What works (`/what-works`, in the footer, on Home and on Best AI for your work) | Reads how other people use AI for the same task. |

## Pages this journey touches

Homepage (task list, "Install the best skills"), leaderboard site, buddhist-skills README and install steps, the request form, the [Languages](../../languages/README.md) pages.

## Known problems

- Install needs Claude Code or a GitHub account for some steps (to be checked in a walkthrough).
