---
title: "Journey: Get a skill or model measured"
id: get-measured
personas: [skill-builder]
version: 0.2.0
updated: 2026-12-21
---

# Journey: Get a skill or model measured

[← UX reviews](../README.md) · Persona: [Skill builder](../personas/skill-builder.md)

**Goal:** a builder gets their skill, prompt, model or tool scored on an open benchmark and listed on the leaderboard. This is the **Measure** step, and it can lead to **Release**.

**Done when:** a leaderboard row with the builder's solution is live, with its score, cost and credit.

## Steps today (2026-11-18)

| # | Where | What the person does |
| --- | --- | --- |
| 1 | [Homepage](https://buddhistai.github.io/) or [SUBMIT.md](https://github.com/BuddhistAI/buddhist-benchmarks/blob/main/SUBMIT.md) | Reads how to submit. Picks a task and its benchmark. |
| 2 | Their own machine | Runs the solution on the test data and scores it with the task's scorer, at least 3 times if it is not deterministic. |
| 3 | buddhist-benchmarks | Opens a pull request with `result.json`, outputs, `scores.json` and a `skills.json` line. Keeps a [provenance record](../../handbook/provenance.md) in their own repo. |
| 4 | Maintainer | Checks and merges. CI rebuilds the [leaderboard](https://buddhistai.github.io/buddhist-benchmarks/). |
| 5 | Release (if it leads) | The skill is promoted to buddhist-skills, and the new leader is announced. |

Planned: submit by pasting a repo link, scoring by a GitHub Action, and maintainer approval (team call 2026-11-17). Kalden's leaderboard app will change steps 1 to 4.

## Steps on buddhistai.org (2026-12-22)

Rank AI in the top menu (called Evaluations until 2026-12-22) has four tabs ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-20-first-principles-navigation.md), [names](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-clearer-menu-names.md)). A line under its first heading says what an evaluation is and links to create one, get help, and, for AI builders, submit answers.

| # | Where | What the person does |
| --- | --- | --- |
| 1 | Rank AI, Browse evaluations (`/evaluations`, old address `/leaderboards`) | Reads the rankings of every evaluation. Signed in, first sees "Your evaluations": the ones they were invited to grade and have not finished, and the ones they created, last changed first ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-21-header-home-yours.md)). |
| 2 | Rank AI, Grade responses (`/evaluate`) | Grades AI answers in an evaluation that is open to them. |
| 2a (builds an AI) | Rank AI, Grade responses with the method Rule-based grading (`/evaluate?method=script`, the link "submit their answers" under the heading) | Downloads the inputs of a rule-based evaluation, runs their model or skill, and uses "Submit outputs". |
| 3 | Rank AI, Create and manage (`/studio`) | Signs in and creates an evaluation with their own material, or one from AI test papers (`/tests`) (an exam paper can be sent to grading by people or by an AI). |
| 3a (prefers to delegate) | Rank AI, Get help with an evaluation (`/evaluations/help`) | Describes the goal, gets a proposed plan, then continues in Studio or asks the BuddhistAI team. |
| 4 | Browse evaluations | Finds their evaluation under "Created by you", opens it in Studio, and from there reads the results when it is done. |

## Pages this journey touches

Homepage submit box, SUBMIT.md, `docs/results.md`, task `TASK.md` pages, the leaderboard site and app, the provenance handbook page, the workshop template repo.
