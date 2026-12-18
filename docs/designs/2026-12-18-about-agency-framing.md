---
title: "Explain BuddhistAI as a recruitment agency for AI assistants"
date: 2026-12-18
author: ngawangtrinley (framing), Claude (draft)
journeys: [understand-the-field, find-and-use-a-skill, share-a-benchmark]
pages: [https://buddhistai.org/ (home), https://buddhistai.org/about (new), sidebar of every page]
state: reviewed
---

# Explain BuddhistAI as a recruitment agency for AI assistants

## Problem

People who meet BuddhistAI for the first time do not understand what it is. NT's colleagues told him so on 2026-12-18. The site at buddhistai.org opens straight on filters and leaderboards ("Find the best AI for your task"). No page says what BuddhistAI is, who runs it, why it exists, or what a monk or scholar who joins as an examiner will do. Checked on 2026-12-18: buddhistai.org has Find the best AI, Evaluate AIs, Leaderboards, Studio, Resources, Support and Docs, but no About page and no footer.

Personas hurt by this:

- **Funder** (`understand-the-field`): cannot see the mission, the gaps, or who takes part.
- **Translator** and **project lead** (`find-and-use-a-skill`): see scores but do not know why to trust them.
- **Benchmark publisher** (`share-a-benchmark`), which includes monks and scholars who will write and grade exams: cannot see their role or their impact.

## The framing (NT, 2026-12-18)

AI assistants (ChatGPT, Claude, Gemini and others) are now assistants that anyone can hire, free or paid. Many translators and editors already pay for one. But nobody knows which assistant is good at which Buddhist task. BuddhistAI works like a **recruitment agency for AI assistants**, with Buddhist communities as its clients.

| In a recruitment agency | In BuddhistAI |
| --- | --- |
| Clients who need workers | Buddhist communities and people, of every tradition, lineage and language |
| Job descriptions | Buddhist tasks (translate, transcribe a teaching, answer a question about a lineage, ...) |
| Candidates | AI models, alone or with a skill (a skill is extra training for one job) |
| Exams and work samples | Benchmarks: test papers plus the rules or scripts that score them |
| Examiners | Monks, scholars and teachers who grade answers that a script cannot grade |
| Placement | Leaderboards and recommendations: Top performance and Best value |
| Report to training centers | Gaps report: what no assistant can do yet, taken to communities and AI makers |

Two missions:

1. **Find the right assistant** for each Buddhist task.
2. **Close the gaps** with Buddhist communities, in two ways:
   - **A new course for new workers (training time):** help a community publish its own texts and knowledge openly, so that the next AI models learn them.
   - **Upskilling and new tools (answer time):** short, fact-rich, sourced articles (for example on Wikipedia, following its rules) and skills that AI assistants find when they search the web to answer a question.

## Change

The review changed the plan: every page opens with one literal sentence, and the agency picture comes second, as the explanation. Nothing planned is written as if it is ready. **The mockup is the reference for the exact words**; this section gives the structure.

### 1. Home page: a short intro band

Above the task filters, one band. It has a close button (label "Close"), stays closed in that browser, and is one line plus one link at 360px.

> **We test AI assistants on real Buddhist tasks, such as reading scanned pages, transcribing teachings and answering questions, and show which one does each task best.** AI assistants can be free or paid. BuddhistAI is free. **[How it works]**

### 2. New page: About (`/about`)

New sidebar item **About**, between Resources and Support. Sections, in order:

1. **Hero.** "AI assistants for Buddhist work." Lead: "Many Buddhists now use an AI assistant (ChatGPT, Claude, Gemini and others), free or paid. But which one is good at your Buddhist task? We test them on real Buddhist tasks and show the results. We also plan to work with Buddhist communities to make them better." Three links: Find the best AI, Examiners: how to take part, Support this work.
2. **Think of us as a recruitment agency for AI assistants.** Seven cards, each with the agency word and the plain meaning: The people we serve (Buddhist communities and people) · The jobs (Buddhist tasks) · The candidates (AI models, alone or with a skill: a skill is a set of written instructions that helps a model do one task better) · The exams (benchmarks: test questions with correct answers, scored by a computer program) · The examiners (Buddhist experts who will grade answers that a program cannot grade; Planned) · The recommendation (Top performance and Best value, on the leaderboards) · The gaps report (what no assistant can do yet).
3. **Mission 1: Find the right assistant.** Five steps: Learn what communities need → Write the test → Test every assistant → Check the results (program, votes; expert examiners Planned) → Recommend Top performance and Best value. "How to read a score" in three lines (unit, lower or higher is better, date), linking Docs "How to read the results". Button: **Find the best AI**.
4. **Mission 2: Close the gaps.** A job agency also tells training schools which skills are missing. We do the same for AI. Two ways: **So future AI models learn it** (help a community publish its texts and knowledge openly, with its permission); **So AI assistants find it when they answer** (short, sourced articles, for example on Wikipedia following its rules, and skills that assistants can use). Example: "a small lineage with few texts online". "Gaps we can see today" links Languages, Directory and the state-of-the-field page. The gaps report itself is marked **Planned**. Button: **Ask for a task we do not cover** (existing request form).
5. **Your role.** Cards with "What you do", "Your impact", and a button: Buddhist communities and users; **Examiners** (largest card); Test writers; AI builders; Supporters ("Support this work" → /support).
   - Examiner card: compares the work to the exam office of a large monastery that writes papers and grades them each year. What you do: grade AI answers in your language and tradition, or write test questions with correct answers. Rules: answers are graded by experts of the same tradition, with a second reviewer; in BuddhistAI evaluations the correct answers stay private unless the author chooses otherwise; you are credited by name, or not named if you ask; you can stop at any time. Today you can take part in open human voting (sign in). Examiner sign-up: **Planned**.
6. **Who runs BuddhistAI.** An open-source community project (MIT license for code; each test set states its own license). Anyone can take part. Contributors are shown from the existing contributors list; WeBuddhist is one contributor among others. Supporters: only those on the Support page (Khyentse Foundation, Italian Buddhist Union), linked there. Link to Governance. No "founded by" or "led by" line.
7. **Why we do this.** Two reasons: everyone gets the best AI for their task; and the gaps become visible so that they can be filled.
8. **Ready today, and planned.** Ready: ranked evaluations, leaderboards, Studio, human and AI voting, Resources. Planned: map of communities and their needs, examiner sign-up, gaps report, work with communities to fill gaps.

### Words

- Avoid on the page: "upskilling", "vocational", "placement", "training time", "answer time", "script" (a Tibetan reader may read it as writing). Use the plain words above. The staff slides may use the full agency picture.
- "Assistant" means a model alone or a model plus a skill. Say this once.
- All new strings go through the app's translation flow (English, Tibetan, Simplified and Traditional Chinese). Translators choose local words for "recruitment agency" and "examiner". Fallback if the picture does not translate: the literal first sentence alone.

### Sites

buddhistai.org (the app) is the site users open. buddhistai.github.io is the older static homepage; it should link to buddhistai.org/about.

## Revision 2 (same day): colleagues' input

Inputs: the website brief from the 15 Dec 2026 meeting with the Italian Buddhist Union, and the colleagues' "Authentic Dharma for Everyone in the Age of AI" About page and slides. The mockup now:

- Opens with the task and with "authentic Dharma in AI answers", and adds a "Why this matters" section (the risk and the hope; AI does not replace teachers).
- Explains AI as a student with gaps who must pass an exam before you hire it (joins the two pictures).
- Lists the evaluations today with their test material, who judged, and a date; says public votes are a first view, not authoritative.
- Mission 2 becomes a five-step loop (build tests, run, find gaps, fill, test again), with the AI-search route first and the training route as slower; example gap: Lamdre questions answered with Lamrim. Each tradition fills its own gaps; we build tools, train, support and measure; no promise on speed.
- Gives institutions three steps to start (choose a subject, name reviewers, review AI answers) and adds a short FAQ.
- Adds a "Who judged this ranking" list per evaluation (NT, 2026-12-18): every examiner is named with a public profile (name, title, institution, tradition, years of study, positions held) and the number of answers reviewed. No anonymous examiners: NT wants this to give weight to the evaluations and to select examiners. People who prefer not to be named can vote in public voting. Planned.
- Adds a Partners page in the menu (NT, 2026-12-18): institutions (monastic and Buddhist universities, examination offices, monasteries, temples, shedras) share exam papers, choose examiners, or both, so AI is tested with the same exams, standards and examiners as their students. Each partner card has a logo, a short profile written with the partner, role badges, a website link, its examiners and its evaluations. No partner is named until it agrees; partner pages and the partner form are Planned. The About page examiner card links to it. The page reads its list from `test-sets/partners.json` (PR #14; roles papers, examiners, data, funding), never a second typed list. Today that list holds only the Italian Buddhist Union (funding).
- Follows the brief's rules: no WeBuddhist branding line, no lab claims, no pilots, funding figures or payments, no names without agreement.

## Journeys and pages

- `understand-the-field`: step 1 changes from "Reads what BuddhistAI is (homepage)" to "Reads the About page: what, who, why, the two missions, what is ready". Update `ux/journeys/understand-the-field.md` when built.
- `find-and-use-a-skill`: adds an optional step 0, the intro band. No other step changes.
- New page `buddhistai.org/partners`: a way in for institutions (journey `share-a-benchmark`, institution path).
- `share-a-benchmark`: adds a way in for examiners from the About page. Until an examiner sign-up exists, the card says so and points to open human voting.
- When built, update `ux/journeys/understand-the-field.md`, `find-and-use-a-skill.md` and `share-a-benchmark.md`, and change their homepage links to buddhistai.org.

## Files

The buddhistai.org app lives in the colleagues' app repos (arena_frontend, arena_backend). Mockup: https://claude.ai/artifact/9nLZVxm6yMfafVwsG55DpA (About page and home band). Team slides: https://claude.ai/artifact/6g2V5nrT2Xown3voXLxWH8. The handbook mission (`handbook/README.md`) gains the agency framing and the second mission when the page is built.

## Not in scope

- Building the examiner sign-up, the community map or the gaps report.
- Translating the new text (done by the translators of the app).
- Changing leaderboards, Studio or the evaluation methods.

## Goldfish review

Date: 2026-12-18. Five rounds, each with fresh reviewers in the same Claude session (EGM plugin not installed in the cloud session; reviewers ran as separate subagents with the persona files and the journey standard).

- Reviewers: personas funder, translator, project lead, benchmark publisher (also read as a monk-scholar examiner); EGM roles zoom_out, comprehension, design_critic.
- Round 1 (design only): 3 Blockers, 18 Majors. Main fixes: literal first sentence before the agency picture; skill defined as written instructions; planned items marked Planned; examiner rules (same tradition, second reviewer, private answers, credit, can stop).
- Rounds 2 to 4 (mockup): Blockers on planned work written as ready (Mission 2, examiners, Best value, the hero sentence); all fixed. Majors on privacy wording, score words, contact and test-writer licensing; fixed or turned into product decisions.
- Round 5: no Blocker, 4 Majors (Studio claims, score wording, badge words, test-writer license); all fixed by matching the site's Docs wording.
- Not reached: two clean rounds in a row (stopped at the 5-round limit).
- Accepted risks: the examiner "Tell us you are interested" path and the contact address wait on NT's decisions; the agency picture may not translate well into Tibetan or Chinese (translators to confirm, fallback is the literal sentence).
