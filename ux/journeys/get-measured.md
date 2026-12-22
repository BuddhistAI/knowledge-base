---
title: "Journey: Get a skill or model measured"
id: get-measured
personas: [skill-builder]
version: 0.4.0
updated: 2026-12-22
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

The way in is Test AIs in the top menu (called Evaluations until 2026-12-22). It is step 2 of the three steps on Home ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-three-steps.md)). An "evaluation" is now called a "test" on the site: AIs answer one exam paper, and the answers are graded.

| # | Where | What the person does |
| --- | --- | --- |
| 1 | Test AIs (`/evaluations`, old address `/leaderboards`) | Signed in, first sees "Your tests", then the open tests, each with its next action. This page only tests: papers are made in Exam papers for AI ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-papers-and-tests.md)). |
| 2 | Human grading, "Grade answers" (`/evaluate`) | Grades AI answers in a test that is open to them. |
| 2a (builds an AI) | Rule-based grading, "Submit your AI's answers" (`/evaluate?method=script`) | Downloads the inputs of a test, runs their model or skill, and submits the answers. Their own model does not need to be in the list of models. |
| 3 | "Start a test" (`/evaluations/new`), or the tab Create and manage (`/studio`) | Chooses a paper, the AIs, and who grades: people, an AI judge, or both on the same answers. A program can grade only when each question has one right answer or a fixed rule. The page shows the expected cost. Saving costs nothing. |
| 3b | The page of the test | Presses "Let the AIs answer", with the highest cost and who pays in sight. When all answers are there, people and the AI judge grade them. Their results stay apart. |
| 3a (prefers to delegate) | Get help with a test (`/evaluations/help`) | Describes the goal, gets a proposed plan, then continues in Studio or asks the BuddhistAI team. |
| 4 | Test AIs, "Your tests" | Finds their test under "Created by you", opens it in Studio, and from there reads the results when it is done. A public test with enough grades also appears in Best AI for your work. |

## Pages this journey touches

Homepage submit box, SUBMIT.md, `docs/results.md`, task `TASK.md` pages, the leaderboard site and app, the provenance handbook page, the workshop template repo.
