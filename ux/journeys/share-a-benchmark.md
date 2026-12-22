---
title: "Journey: Share a benchmark"
id: share-a-benchmark
personas: [benchmark-publisher]
version: 0.2.0
updated: 2026-12-22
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

## Exam papers on buddhistai.org (team steps, 2026-12-22)

For exam papers that the team already holds. Only administrators see these steps. The questions stay with the team and invited graders.

| # | Where | What the team member does |
| --- | --- | --- |
| 1 | [Tests](https://buddhistai.org/tests), a paper's card | Presses **Add questions** and pastes the typed paper. |
| 2 | The paper's page | Corrects the questions that were found, compares them with the original paper, and saves. |
| 3 | Tests, **Collections** | Presses **Test AI, graded by people** (or by an AI) for all papers of a college. In Studio, **Use exam papers** does the same for any papers. |
| 4 | Studio | Chooses the models, invites graders, and publishes. |

The full method, from paper to benchmark, is in the site's Docs: [From exam papers to a benchmark](https://buddhistai.org/docs#exam-papers-to-benchmark). Design: [exam paper questions](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-exam-paper-questions.md).

## Pages this journey touches

The Tests page, the page of one exam paper and Studio on buddhistai.org; homepage benchmark sections, the propose and expert-review forms, the template-benchmark README, buddhist-benchmarks `CONTRIBUTING.md`, the [Add a benchmark](../../learn/README.md) tutorial.
