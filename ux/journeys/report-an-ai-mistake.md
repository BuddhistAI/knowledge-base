---
title: "Journey: Report an AI mistake"
id: report-an-ai-mistake
personas: [translator, project-lead]
version: 0.1.0
updated: 2026-12-21
---

# Journey: Report an AI mistake

[← UX reviews](../README.md) · Personas: [Translator](../personas/translator.md), [Project lead](../personas/project-lead.md). The Buddhist public (P2 in the [User Constitution](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/product-constitution.md)) has no persona file here yet.

**Goal:** a person who saw an everyday AI give a wrong or misleading Buddhist answer or translation tells BuddhistAI, so that the example can become evidence.

**Done when:** the person has a reference for the report and knows what happens next.

## Steps on buddhistai.org (2026-12-21)

| # | Where | What the person does |
| --- | --- | --- |
| 1 | "Report an AI mistake" button in the header of every page, or the box on Home | Opens the form (`/report`). No account is needed. |
| 2 | The form | Says what they asked the AI to do, gives the question or passage, the answer and what seems wrong. The AI name, the language, the source, a link and an email are optional. Confirms that the text may be shared. |
| 3 | After sending | Gets a reference. A person from the team reads each report; reports are not published. After a check, the team may use the question in a public evaluation without the sender's name. |

Design: [first-principles navigation](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-20-first-principles-navigation.md).

## Pages this journey touches

Header of every page, Home, `/report`, the Community inbox in Studio (team only).

## Known problems

- A check by a qualified grader is planned, not built.
- The Tibetan and Chinese texts of the form were written with AI and need a native reader.
