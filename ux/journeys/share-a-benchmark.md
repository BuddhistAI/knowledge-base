---
title: "Journey: Share a benchmark"
id: share-a-benchmark
personas: [benchmark-publisher]
version: 0.4.0
updated: 2026-12-23
---

# Journey: Share a benchmark

[← UX reviews](../README.md) · Persona: [Benchmark publisher](../personas/benchmark-publisher.md)

**Goal:** a person with real test data (exam papers, checked translations) shares it as a benchmark, with permission and credit, so that tools are measured on real work.

**Done when:** the benchmark is listed with its maturity level, and tools are scored on it.

## Steps today (2026-11-18)

| # | Where | What the person does |
| --- | --- | --- |
| 1 | [Homepage](https://buddhistai.github.io/) ("Grow a benchmark", "Review a benchmark") | Finds the way in. |
| 2 | [Propose a benchmark](https://github.com/BuddhistAI/buddhist-benchmarks/issues/new?template=propose-benchmark.yml) | Describes the data in a GitHub issue form. |
| 3 | Maintainer and publisher | Agree on permission, license, held-out parts and format ([how-to](../../handbook/how-to.md)). Exam papers need a permission record. |
| 4 | Maintainer | Prepares the data in the standard format (`id`, `input`, `target`, `metadata`) from the [benchmark template](https://github.com/BuddhistAI/template-benchmark). |
| 5 | Leaderboard | The benchmark is listed, and models and skills are scored on it. |

## Steps on buddhistai.org (2026-12-23)

| # | Where | What the person does |
| --- | --- | --- |
| 1 | Home, step 1 "Choose or create an exam paper", or Exam papers for AI in the top menu (`/tests`) | Sees their own papers first, then the papers that are ready to use, other known papers, and exam papers that still wait for their questions. Filter buttons and a search make the list shorter ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-papers-and-tests.md)). This page only makes papers. |
| 1a | Optional: "Collect them with your AI" on "Create an exam paper", or [Docs](https://buddhistai.org/docs#create-a-benchmark) | Copies a text into their own AI (Claude, ChatGPT or another). It asks what they need, suggests how many examples and how to vary them, and prepares the files. It does not write the correct answers. The page says what the site cannot do yet, such as recordings without a correct text ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-23-create-a-benchmark-with-your-ai.md)). |
| 2 | "Create an exam paper" (`/tests/new`) | Chooses the kind of answer, adds the questions (typed, pasted or in a file, with or without the correct answers), gives a name, and chooses who can open the paper. The page says who gets the questions. No AI and no cost here. |
| 2a | The page of the paper (`/tests/paper/<id>`) | Reads the questions, changes the paper, and sees the tests that use it. The button "Start a test" goes to Test AIs with this paper. |
| 3 | "Share exam papers" → Partners, "Become a partner" | An institution writes to the team in private (the form "Get help with a test", with an account) or in public (GitHub Discussions), and agrees what is shared, what stays private and how it is credited. |
| 4 | Test AIs, then Best AI for your work | The paper is used in one or more tests, and the results of a public test appear there. |
| 5 | Optional: [Create and improve a skill with your AI](https://buddhistai.org/docs#improve-a-skill) | Copies a second text into their own AI. With the practice examples of the benchmark, it improves a skill step by step, or with GEPA on the person's own computer and at their own cost. Then the AI is tested without a skill, with the old skill and with the new skill ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-23-create-and-improve-a-skill-with-your-ai.md)). |

## Pages this journey touches

Homepage benchmark sections, the propose and expert-review forms, the template-benchmark README, buddhist-benchmarks `CONTRIBUTING.md`, the [Add a benchmark](../../learn/README.md) tutorial.
