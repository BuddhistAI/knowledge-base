---
title: Status, decisions and roadmap
summary: What is real today, what is still planned, decisions and open questions from the 2026-11-17 team call, and the next steps.
---

# Status, decisions and roadmap

[← Handbook](README.md)

Status as of 2026-11-17. Update this page when something here changes.

## What is real today

| Part | State |
| --- | --- |
| App https://buddhistai.org | Live (BuddhistAI/arena_frontend and arena_backend, on Render). Top menu (names since 2026-12-22): Best AI for your work, Test AIs (Grade answers, Create and manage, Get help with a test), Exam papers for AI, Improve AI (since 2026-12-24, before: Gaps, `/gaps`), and "Report an AI mistake". The logo is Home. What works, About, Partners, Support, Docs and Resources are in the footer. [Design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-three-steps.md). |
| Homepage https://buddhistai.github.io/ | Live. One static page. All scores on it are real results, copied by hand from the leaderboard. A banner says the arena and automatic scoring are planned. |
| Leaderboard https://buddhistai.github.io/buddhist-benchmarks/ | Live. Generated from `result.json` files by CI. One task benchmark with results (Tibetan TOC), plus BuddhistBench and an external card (BDRC Tibetan OCR). |
| Knowledge base https://buddhistai.github.io/knowledge-base/ | Live. 16 task pages, 2 workflow pages (both drafts, not yet reviewed by their owners), 2 experiments, 2 community papers, a Directory of 87 projects and 73 datasets, Languages pages for 21 Buddhist languages with a country overview, and this handbook. |
| Design system https://buddhistai.github.io/design/ | Live, version 1.0.0. Used by the leaderboard and the knowledge base. |
| buddhist-skills | Only released skills: one (`toc-extraction-tibetan` 1.0.0) and the router `ask-buddhistai`. Plugin marketplace works. |
| [buddhist-prompts](https://github.com/BuddhistAI/buddhist-prompts) | Shared, unmeasured files and skills, as a catalog grouped by kind. Two entries: `my-dharma.md` (Shoukei Matsumoto, CC0) and a link card to Drupchen's method note. Holds the Share your files form. |
| buddhist-benchmarks | 15 tasks in `tasks/index.json`; 1 active (`toc-extraction`), with data set `toc-extraction/bo` 2.0.0 (85 items). Published on Hugging Face. |
| buddhist-bench (BuddhistBench) | Version 0.4.0, a scaffold. Format examples only, plus the imported Thai Dhamma exam set (4,075 questions). No live model runs yet (no OpenRouter key). |
| GitHub → Hugging Face sync | Live since 2026-11-17. |
| Boards and forms | All boards are public: Skills, Benchmarks and Prompt library (fed by issue forms), and the Development board for team work. |

### Current results: Tibetan TOC extraction

Benchmark `toc-extraction/bo` 2.0.0 (85 passages from two commentaries, one book held out). Headline metric: structure F1. Full table: [leaderboard](https://buddhistai.github.io/buddhist-benchmarks/tasks/toc-extraction/bo/); report: [REPORT.md](https://github.com/BuddhistAI/toc-extraction-tibetan/blob/main/REPORT.md); experiment: [2026-11-toc-tibetan-skills](../experiments/2026-11-toc-tibetan-skills/).

- **Best performance:** TOC extraction (sa-bcad method) 1.0.0 on Claude Sonnet 5.5: 0.962, about $1.20 per 100 pages. This is the released skill.
- **Most efficient:** to be measured, because the costs are only estimated so far. Candidate: TOC extraction (GEPA-optimized) 1.0.0 on Claude Haiku 5.5: 0.824, ≈$0.05 per 100 pages.
- The two skills are a near-tie within run-to-run noise. On Sonnet 5.5 the plain prompt already scores 0.951; the skills help most on Haiku 5.5 (+0.08).
- **Costs are estimates (≈):** the runs did not log tokens, so tokens were counted afterwards. A measured re-run (about $30) would replace them. Not decided yet.
- **Known problem:** the held-out book's answer key (*The Jewel Garland*) misses many real headings. A Tibetan reader must check those 9 passages. That gives benchmark 2.0.1 (patch), then re-run the top two skills ([issue knowledge-base#1](https://github.com/BuddhistAI/knowledge-base/issues/1)).

### Planned or mock (labelled on the sites)

- **Arena:** the homepage shows an example layout with no votes. Nothing is built.
- **Automatic scoring:** the homepage paste box only opens a prefilled GitHub issue; a maintainer runs every evaluation.
- **Repo auto-detection** (guessing task and language from a pasted repo): not built.
- **MCP server** serving the top skills to tools other than Claude: not built.
- **Workflow skills** (skills that chain other skills, with end-to-end leaderboards): documented only ([buddhist-skills#2](https://github.com/BuddhistAI/buddhist-skills/issues/2)).
- **One repo per benchmark** with a maturity level (Example → Draft → Reviewed → Stable): shown on the homepage, not built. Benchmarks still live inside buddhist-benchmarks.
- **Most efficient and Best performance both in buddhist-skills:** decided, not built. Today one skill per task and language.
- **Intervention study** (does publishing sourced information change AI answers?): designed in buddhist-bench, plan not frozen ([knowledge-base#2](https://github.com/BuddhistAI/knowledge-base/issues/2)), waiting for keys and real items.
- **Community parts not set up:** monthly digest, pinned help-wanted list. (The contributors list is generated daily, and includes community authors.)
- **Sharing without a GitHub account:** not possible yet. The Share form needs a free GitHub account.

### Waiting on NT

- **Secret `ORG_REPOS_TOKEN`** in BuddhistAI/knowledge-base, for the weekly `agent-notes` check ([Architecture](architecture.md#secrets)). Until then the check only lists repos that have no `CLAUDE.md`.
- The BuddhistAI/.github repo has no agent notes yet: the session that wrote them cannot push to it. The weekly check will open a pull request there once the token is set.
- **UX reviews with EGM** ([details](ux.md#board)): add the org secret `ANTHROPIC_API_KEY` (with a spending limit) so the Goldfish review and the monthly walkthrough can run; add the Design review status and the auto-add rule for `ux-feedback` on the Development board.

### Waiting on a reader

- **Tibetan:** check *The Jewel Garland* references in TOC benchmark (see above).
- **Tibetan and Chinese (Simplified and Traditional):** check the texts of buddhistai.org, above all the new menu, the three steps on Home, Best AI for your work, the report form and the Give form (`src/locales/<code>/site.json` in arena_frontend).
- **Thai:** confirm whether the imported Thai set is the monastic Nak Tham exam or the lay Dhamma Studies exam (its source groups suggest lay exams), and review it.
- **Workflow owners:** Kurt Keutzer and Sitar to review their workflow pages.

Readers volunteer with the [language reader form](https://github.com/BuddhistAI/buddhist-skills/issues/new?template=reader.yml).

## Team call, 2026-11-17

### Decisions

- **One common buddhist-skills repo** holds only the top-ranked skills per task. **Each task has its own repo** with all submitted versions. Users always get the best skill; contributors are motivated by ranking higher.
- **Two views on one leaderboard:** Top performance and Best value (cheaper models or fewer tokens). A skill that is good enough for less money matters to practical users. The group chose these names over Michelin-style names.
- **Benchmarks per task, in separate repos.** buddhist-benchmarks lists them and does not hold all the data (too heavy).
- **Conflicting benchmarks stay.** When groups' benchmarks differ, keep both and score new skills on both. Groups that do not want to merge (for example Kai's team) are welcome to link theirs.
- **Onboarding by linking a GitHub repo** (Evan's idea), with a clear Submit button. Contributors may not come back to update.
- **Submission like BDRC's OCR leaderboard:** GitHub issue, a GitHub Action computes the score, a maintainer approves.
- **Inference for evaluations runs on a sponsor's key** (Dave offered keys).
- **Qualitative evaluation through an Elo-style arena.**
- **Start benchmarks from real data already in use** (monastery exam papers were suggested); keep them open and public. Small but diverse.
- **Evaluations cover zero-shot models and skills together,** with filters.
- **Decisions on benchmarks favor active translators.**
- The buddhist-skills repo can be used as a plugin or an MCP server.

### Action items from the call

| Who | What | State |
| --- | --- | --- |
| Kalden | Leaderboard web app MVP (FastAPI + React) by 2026-11-18, then the arena. Then add Sitar's skills and invite other organizations; reply to the Italian group. | In progress. See [Building the leaderboard app](leaderboard-app.md). |
| Sitar | Segmentation, annotation detection and Tibetan spell-check skills; gather data sets that can serve as benchmarks for each. Sitar's team already has sets for Tibetan annotation detection and an author-name detection skill. | Open. Task pages exist here; no benchmarks yet. |
| Evan | Help document Buddhist data workflows (a place where organizations share theirs; structure to be worked out). Try Google's "elephantgoldfish" for shared project memory; talk to Monlam about feedback. | Open. Evan is the natural owner of the knowledge base Workflows section, not confirmed. |
| Owner not named | A skill in the Rails template repo that syncs updated skills from the template into repos built from it. | Open. |

### Open questions

- **Community channel:** answered 2026-11-17: [GitHub Discussions](https://github.com/orgs/BuddhistAI/discussions), with categories for each area of the project. A chat channel (WhatsApp, which translators prefer, or Discord) may come later.
- **Edge-case fixes back to the template:** fixes made in one repo's copy of a skill stay local because they can break the generic version. Idea: a skill that scans repos built from the template and improves the template skill.
- **Cheap evaluations:** evals and optimizers like GEPA burn many tokens. Always set an iteration limit; keep benchmarks small but diverse.
- **Who owns workflow documentation:** Kurt's translation workflow stays his own document. Evan and Kalden were asked and did not commit.
- **Who maintains benchmarks:** proposal: skill publishers also publish benchmarks, and others add edge cases. An agent that improves benchmarks was mentioned, not settled.
- **Who posts on LinkedIn and X** when there is a new leader. The X account [@buddhist_ai](https://x.com/buddhist_ai) exists (2026-11-17); LinkedIn is pending.
- **Hosting** of the FastAPI app and DNS for `buddhistai.org`.
- From buddhist-skills design notes: a shared runner for reproducible runs across models; human evaluation where metrics fall short; a minimum data size before a promotion counts.

## Roadmap

In rough order. Owners in brackets where known.

1. **Leaderboard app MVP** reading the existing JSON files and using the design tokens [Kalden]. Then the **arena** [Kalden].
2. **Domain:** point `buddhistai.org` (Cloudflare) at the sites; decide where the app runs; update links everywhere [NT, Kalden].
3. **Sponsor key and automatic scoring:** add `OPENROUTER_API_KEY` (and `BRAVE_API_KEY`) as secrets; a GitHub Action that scores a submitted repo; maintainer approval [NT, Kalden].
4. **First model runs:** run commercial and open-weight models through OpenRouter on the Thai exam set and the TOC benchmark, so the model table fills in.
5. **Fix the TOC answer key** with a Tibetan reader → benchmark 2.0.1 → re-run the top two with real token logging (replaces the estimated costs).
6. **New benchmarks from Sitar's team:** segmentation, annotation detection, Tibetan spell check. Then promote their skills through the leaderboard [Sitar].
7. **Split benchmarks into one repo each** with a maturity level, and make buddhist-benchmarks the list. Move the TOC data first and keep tags and Hugging Face names stable.
8. **buddhist-skills holds both picks** (Best performance and Most efficient) per task and language; decide the folder naming.
9. **Monastery exam papers** as benchmarks, with permission records. Plan: [buddhist-benchmarks#1](https://github.com/BuddhistAI/buddhist-benchmarks/issues/1) with sub-issues #2 to #11.
10. **Thai reader** for the imported set; **workflow owners** review their pages; more workflows from teaching, art and practice.
11. **Community:** Discussions is set up (2026-11-17). Still to do: a contributors list, a help-wanted list, decide who posts on LinkedIn and X; maybe a chat channel later.
12. **Homepage:** read scores from the leaderboard data instead of a hand-copied array (or replace the page with the app).
13. **Access for partner organizations:** before the first partner team gets access, give the Maintainers team (created 2026-11-17) access to the core repos, check member base permission is Read, and add branch rules (pull request + code-owner review) on the core repos ([Governance](../governance.md#adding-people-and-organizations)) [NT].

## Changes since the call

- 2026-12-24: **Improve AI** (NT): the Gaps page is now [Improve AI](https://buddhistai.org/improve), the fourth name in the top menu. It shows the cycle (find the gaps, fill them, measure again), then the list of gaps. "Improve AI" is gold everywhere on the site. The page claims no result yet. [Design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-24-improve-ai-page.md).
- 2026-12-23: **Create and improve a skill with your AI** (NT): a second [Docs section](https://buddhistai.org/docs#improve-a-skill) with a text for people's own AI. Improving needs a benchmark first; a first version without one is "not measured". GEPA runs on the person's own computer (Claude's proposal, NT has not decided). [Design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-23-create-and-improve-a-skill-with-your-ai.md).
- 2026-12-23: **Create a benchmark with your AI** (NT): a new [Docs section](https://buddhistai.org/docs#create-a-benchmark) with a text that people give to their own AI. It asks what they need and collects the examples; the person uploads them as an exam paper, with or without correct answers. Not built yet: recordings and pages without a correct text, running AIs on them, and making the answer key or multiple choice from graded answers. [Design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-23-create-a-benchmark-with-your-ai.md). The Tibetan and Chinese words need a native reader.
- 2026-12-22: **The same two names everywhere:** "Best performance" and "Most efficient" also on the leaderboard site, the static homepage, the learn pages, the glossary and the design system (before: "Top performance" and "Best value"). On the leaderboard and the static homepage, Most efficient now says "To be measured" while costs are only estimated (≈); the costs stay visible, and the ranking did not change.
- 2026-12-22: **Less text on the rankings** (NT: "use tooltips and put less text", "still a bit too busy and crowded"). Best AI for your work shows the tabs, the title, two picks, the bars and one link; what was tested and what the numbers mean are behind small (i)s. A lead that can be chance reads "close to number 2". The page of a test follows the same rule. The rule for all pages: arena_frontend `docs/writing-less.md`. [Design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-less-text-rankings.md).
- 2026-12-22: **Less text on buddhistai.org** (NT: "use tooltips and put less text. this is a tool, not a novel"). Explanations are behind (i) buttons or in parts that open; costs, who can see something and missing permission stay visible. It is now a rule for every page: [Writing less](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/writing-less.md) and the [UX standard](../ux/standards/journey-standard.md). Clearer names in Exam papers for AI: "Create an exam paper", "Benchmarks (with answer key)" and "Other exam papers". [Design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-less-text.md). The Tibetan and Chinese words need a native reader.
- 2026-12-22: **Simpler rankings, and one tab for each task** (NT compared our page with arena.ai). Best AI for your work shows two picks side by side, **Best performance** and **Most efficient**, in place of "Top performance" and "Best value". When costs are missing, the second says "To be measured". Thin lines on the bars show how far a number can move by chance; other explanations are behind (i). Each task has its own tab, also those without results yet. Numbers of another language never stand under the chosen language, only links. The leaderboard, the static homepage and the learn pages still use the old names. [Design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-simpler-rankings.md).
- 2026-12-22: **The language in the title, and one sentence for each test** (NT chose all six ideas taken from openrouter.ai). On Best AI for your work the language stands in the title of the results, and its list shows languages with results first. Every test says in plain sentences what it is and who graded; the site writes them from what the test has recorded. Long explanations are behind (i). The page of a test starts with the best AI. [Design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-language-in-the-title.md). The Tibetan and Chinese words need a native reader. "Tibetan OCR Challenge" and "Tibetan Speech to Text Challenge" still have no language in Studio, so they count for no language.
- 2026-12-22: **Overview side by side, and a homepage that changes** (NT asked for a more visual Overview and "variable content on the homepage"). Overview of Best AI for your work shows the best three AIs of each main kind of work as bars, side by side. There is no overall score, because no AI took all the tests. Best value stands on the tab of each kind of work. Home has a Result of the day, a Question of the day, New, and Help needed. All of it comes by itself from the public tests; nobody writes it by hand. The questions are the sample questions of public tests (at most three for each test), so they repeat until there are more public tests. [Design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-overview-and-homepage.md). Idea for later: visitors compare two answers on Home ("Which answer is better?"); it needs AI answers that are public.
- 2026-12-22: **One large bar chart for each kind of work** (NT: "like the leaderboard of AI arena"). Best AI for your work shows a large bar chart for each main kind of work, also in Overview. The best AI has the tallest bar. Numbers go from 0 to 100: wins in 100 comparisons (calculated from the Elo ratings) or characters right out of 100. NT agreed to one score for each kind of work: tests are put on the same scale before they are averaged, only AIs that took all the tests that count are ranked, each tradition counts the same, and the chart says what it covers. Today one test counts for each kind of work. For Knowledge it is the test with source references. An average starts by itself when a second test in the same language, graded in the same way, has results. So every test needs its language and its traditions set in Studio. [Design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-rankings-with-charts.md).
- 2026-12-22: **Rankings for each task** (NT: "similar" to arena.ai/leaderboard). Best AI for your work has tabs for the main tasks, one large ranking with bars for each task, and small rankings side by side. Results in the language of the site come first; people can choose another language, and no test is hidden. AIs show the logo of their maker. [Design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-task-rankings.md). Two old tests, "Tibetan Speech to Text" and "Tibetan OCR Challenge", have no language, so they stand under "Other results" until their owner sets it in Create and manage.
- 2026-12-22: **A nicer Home, and icons in the menu** (NT). Each menu name has an icon; the same icons mark the three steps on Home. Home opens with a dark blue band (the wheel and the scale of our logo), then the three kinds of work. Less text, one "Take part" grid. On Test AIs, "Grade answers" is the main button (NT). [Design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-nicer-home-and-menu-icons.md).
- 2026-12-22: **Papers and tests are apart** (NT). Exam papers for AI only creates papers; Test AIs only tests. One test can be graded by people and by an AI judge on the same answers. A program grades only rule-based work. Much less text; details are in (i) buttons. arena_backend#101, arena_frontend#141 ([design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-papers-and-tests.md)). The Tibetan and Chinese words need a native reader.
- 2026-12-22: **Three steps** (NT: "still not clear enough"). The site is now three steps: 1 an exam paper for AI, 2 test AIs with it, 3 the results. The menu is **Best AI for your work**, **Test AIs** and **Exam papers for AI** (NT's words), with Home in the logo and What works in the footer. Home and the three pages show the steps. On the site an "evaluation" is now a "test", and people who grade are "graders". Exam papers have two sections: Question papers, and With answer key (a benchmark). Rankings show the logo of each model's maker, never a guess: without a known maker, the first letter of the name. A new logo is one file and one line ([how](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-three-steps.md)). Addresses stay.
- 2026-12-22: **Clearer menu names** (NT: someone asked if the site would become an "AI arena"). Evaluations is now **Rank AI** and Tests is now **AI test papers** (NT chose both). A line under the Rank AI heading says what an evaluation is. "Arena" is gone from the app name and the human grading page. Addresses stay. [Design](https://github.com/BuddhistAI/arena_frontend/blob/main/docs/designs/2026-12-22-clearer-menu-names.md).
- 2026-12-21: **buddhistai.org restructured** from NT's first-principles mock (NT, 2026-12-20): top menu instead of the side menu; Find AI presets Buddhist Knowledge, Buddhist Translation and Transcription (OCR and speech to text), other tasks under "More tasks"; rankings live in Evaluations as "Browse evaluations" (old links keep working); new forms Report an AI mistake (no account), Get help with an evaluation, and Give (card gift through the WeBuddhist Stripe page, WeBuddhist as executing partner); a team inbox in Studio; "Buddhist work" in headlines. Cost and Best value show only where the billing of a run is confirmed. Journeys updated in [`ux/journeys/`](../ux/README.md). Tibetan and Chinese texts were written with AI and wait for a native reader.
- 2026-11-18: **buddhist-skills holds only released skills** (NT). For each task and language, only the top performance and the best value skill. Shared files and unmeasured skills moved to the new [buddhist-prompts](https://github.com/BuddhistAI/buddhist-prompts) (name chosen by NT; "prompt library" is the word non-developers know). It takes any file people give to AI: Claude files, project instructions, style guides, glossaries, prompts, and skills with no score. Its README is a catalog grouped by kind, built from the cards by an Action; entries can be hosted or link to the author's own repo. The Share form moved there ("Share your files"). Challengers moved from `drafts/` to the task workshop repos: `toc-extraction-tibetan` and the new `translation-tibetan-to-french`. Homepage and docs updated after an EGM review ([design](https://github.com/BuddhistAI/buddhistai.github.io/blob/main/docs/designs/2026-11-18-share-any-ai-file.md)). Its Share issues go to the new public [Prompt library board](https://github.com/orgs/BuddhistAI/projects/4) (New, Reviewing, Listed). All org boards are now public, the Development board included (NT). Open: submit the library to the big "awesome" lists later.
- 2026-11-18: **UX reviews with EGM** (NT). Every change that users see starts with a design (`docs/designs/`), reviewed by Google's Elephant-Goldfish Model with five user personas (knowledge-base [`ux/`](../ux/README.md)), approved in a pull request, then checked by monthly walkthroughs and real feedback. Claude skills `buddhistai-elephant` and `buddhistai-ux-review`; `egm` workflow in five repos; UX feedback form. Handbook: [UX reviews with EGM](ux.md). Waiting on NT: `ANTHROPIC_API_KEY` org secret and the board settings (below).
- 2026-11-18: Tibetan → French translation started from Drupchen's method (NT: share it in a way that helps other translators, measured and ranked). buddhist-benchmarks `translation` task: meaning-unit scorer 0.1.0 with an LLM judge, harness, synthetic example; real data `bo-fr` v1 (30 colophons) still to collect. buddhist-skills drafts `translation-tibetan-to-french/drupchen-method-units-v1` and `-onepass-v1`. Experiment [2026-11-tibetan-french-translation](../experiments/2026-11-tibetan-french-translation/PLAN.md), about $55 to run, waiting for data and NT's approval.
- 2026-11-17: first community translation material, by Drupchen (CC BY 4.0): the paper *Subtracting the Typological Baseline* in the new [Papers](../papers/README.md) section (linked from the Translation and Translation review tasks), and its practical guide *Two strategies for improving machine translation from Tibetan*, also in Papers (French added to buddhist-skills `languages.json`). The guide was first a buddhist-skills community entry, then moved: it is theory, not a skill. We write our own skills from it (style profile; Tibetan to French with a profile), credited to Drupchen, and a Tibetan colophon translation benchmark. Papers are not in the top menu (NT finds it too long); they are linked from the home page and the task pages.
- 2026-11-17: after a comparison with openwaldo.org, NT decided: (1) a **provenance record** per leaderboard row, kept in the skill's own repo, never in buddhist-benchmarks: standard [buddhistai/provenance@1](provenance.md), applied to all 10 toc-extraction-tibetan rows (costs still estimated); (2) no shared data commons for now, but the Directory marks each dataset **open** and **collaborative**; (3) four **tutorials** in [Learn by building](../learn/README.md); (4) two new contribution paths: **expert review of a benchmark** and **donate compute or API credits** (buddhist-benchmarks forms, CONTRIBUTING files, homepage); (5) [Governance](../governance.md) (with the access model for partner organizations), [FAQ](../faq.md), [Glossary](../glossary.md) and [News](../news/README.md) pages.
- 2026-11-17: access model written down; NT chose to set up the Maintainers team and branch rules later, when the first partner team joins.
- 2026-11-17: the knowledge base gained Languages: one page per Buddhist language (data, AI projects, translation quality, recommendation) and a country overview.
- 2026-11-17: this handbook was written; the knowledge base gained the Directory; GitHub → Hugging Face sync went live.
