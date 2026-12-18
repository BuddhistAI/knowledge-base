---
title: "Catalog of test papers and test sets"
date: 2026-12-18
author: Claude for NT
journeys: [understand-the-field, share-a-benchmark]
pages: [knowledge-base /test-sets/ (new), knowledge-base top menu, buddhistai.org Resources section (mockup for the app team)]
state: reviewed
---

# Catalog of test papers and test sets

## Problem

Partners cannot see which tests for AI on Buddhist tasks already exist. NT (project thread, 2026-12-18) asked for "a catalog of all the existing test papers that we had access to, … so that our partners can look at them and see what is missing, what should be added", with the main tradition, the monastery or organization that made each one, and how it is used.

Today the facts are spread over five places: the Directory (datasets, mixed with corpora), BuddhistBench `docs/related-benchmarks.md`, the leaderboard, and issues buddhist-benchmarks #1 and #12. A **funder** cannot see the gaps by tradition or language. A **benchmark publisher** (for example a monastic college with past papers) cannot see whether their papers are already covered, or how their papers would be used.

## Change

A new page in the knowledge base, **Test papers and test sets** (`/test-sets/`), linked from the top menu as **Test sets**.

1. The page opens with one sentence on what it is and who it is for, then one box: **Can you help?** It says how to share past papers, that we use a paper only with written permission, that the institution decides how it may be used (public, private testing only, or not at all), that it is credited by name and chooses the license, and that one short line in Discussions is enough, after which a maintainer contacts them privately. Links: Discussions, and the Propose a benchmark form.
2. **How to read the table**: kind, license and access, status here, and "not stated".
3. **What exists**: one table per kind (**Exam papers**, **Expert question sets**, **Task benchmarks**). Columns: Test set (link and ✎ edit link), Tradition, Languages, Made by, Level or use, Task, Format and size, License and access, Status here (with **Help wanted** when a partner could help).
4. **What is missing**: two generated tables. By tradition (exam papers, expert question sets, task benchmarks, open to reuse; **none** in bold). By language: each of the 21 Buddhist languages on the Languages pages, with its test sets or **none yet**. Under them, **Help fill a gap**: share papers, offer compute or API credits (donate form), or ask in Discussions.
5. NT's follow-up (2026-12-18): **BuddhistBench: what it is built from** comes first (the combined benchmark and its parts: included, planned, candidate). The monastic exam papers we hold are listed **by lineage** (Kagyu, Nyingma, Sakya, Geluk, Jonang, Rimé), with subjects, years and counts, and no institution names until each agrees. A **Partners** section lists organizations that agreed in writing (exam boards, monasteries, universities, temples), with logo, link, country, tradition and role (exam papers, examiners who grade AI answers by the same standard as human students, data, funding); data in `partners.yml` / `partners.json`. Prospects stay in a private tracker. The full Partners page in the site menu is designed in the site mockup work.
6. The same data as `test-sets.json`, for the app's Resources section. A mockup shows the app team how the section could look: filters (tradition, language, kind, access), cards or rows, a gaps panel, and a **Share past exam papers** button.

The data lives only in `test-sets/test-sets.yml`. `scripts/build.py` writes the README tables and the JSON; `scripts/check.py` checks every field.

Privacy rules (written at the top of the YAML and in the handbook): never name a private funder, a teacher, or an institution that is not already named in public; never link or copy private papers or held-out items; write "not stated" instead of guessing.

## Journeys and pages

- **understand-the-field** (funder). Before: step 3 is "Languages and Directory: sees data and projects per language". After: step 3 adds the Test sets page, which shows the gaps by tradition and language directly. The step table in `ux/journeys/understand-the-field.md` is updated.
- **share-a-benchmark** (benchmark publisher). Before: step 1 is the homepage. After: a publisher can also arrive at the Test sets page, see that their tradition has **none**, and use the **Can you help?** box. Step 1 in `ux/journeys/share-a-benchmark.md` is updated.

## Files

- `test-sets/test-sets.yml` and `test-sets/partners.yml` (data), `test-sets/README.md` (page; tables generated), `test-sets/test-sets.json` and `test-sets/partners.json` (generated).
- Mockup for the app team (not in the repo): https://claude.ai/artifact/7tvYcEoWkPyTTaqisCAf2Z
- `scripts/testsets.py` (new), `scripts/build.py`, `scripts/check.py`.
- `_layouts/default.html` (menu link), `README.md` (one line).
- Handbook: architecture, how-to, leaderboard-app (JSON file for the app), status.
- `ux/journeys/understand-the-field.md`, `ux/journeys/share-a-benchmark.md`.

## Not in scope

- The app itself (buddhistai.org, in the colleagues' repos): we give the JSON and a mockup; the app team builds it.
- Adding sets to BuddhistBench or the leaderboard.
- Private material of any kind.

## Goldfish review

2026-12-18, run in this session with fresh subagents (EGM plugin not installed in the cloud container, so the review used the persona and journey files directly). Reviewers: funder and benchmark-publisher personas against `ux/standards/journey-standard.md`.

- Round 1: 1 Major (no credit or license promise, no private first contact for a college), 7 Minor. All fixed: credit and license sentence, private follow-up, full legend, "open license (any)" with non-commercial counted apart, glossary links, unsourced score removed, "Format/Size not stated", journey page lists.
- Round 2: 1 Major (both links are public GitHub pages). Fixed: "write one short line in Discussions, and a maintainer then contacts you privately". Accepted risk: there is no private email or form yet; a product decision for NT. Minor fixed: Geluk pilot says questions are not published; mockup listed under Files.
- Not yet: a third round after NT's follow-up (BuddhistBench section, exam papers by lineage, Partners).
