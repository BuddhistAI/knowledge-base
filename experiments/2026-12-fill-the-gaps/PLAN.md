# Plan: Fill the gaps

_Draft, 2026-12-24, before any runs · Status: Planned, not frozen · Owner: NT_

The plan is frozen (date and commit written here) before step 2 starts. After that, changes go in [LOG.md](./LOG.md).

## Question

We find what AI gets wrong about Buddhism, publish correct texts with sources, and ask the AIs again. Do they now get it right, and is that because of our texts?

## The idea in short

1. **Find.** Ask 5 AIs 100 questions. A gap is a question that most of them get wrong.
2. **Split.** Take 40 gaps. By chance, 20 are filled now and 20 wait.
3. **Fill.** People write a short text with sources for each of the 20, and publish it.
4. **Measure again.** Ask the same 5 AIs about all 40 gaps after 2, 6 and 12 weeks.

The 20 gaps that wait are what makes this a proof. AIs change every month, so some answers get better without us. Only the difference between the two halves can come from our texts. The waiting gaps are filled after the last measurement.

## Hypotheses

- **H1, the text works when the AI has it.** When we put the text in front of the AI, it answers right.
- **H2, publishing works.** With web search on, the filled gaps improve more than the waiting gaps within 12 weeks.
- **H3, memory does not change yet.** With web search off, the filled gaps do not improve more. An AI learns new texts into its memory only when its company trains a new version.

## What would count against them

- H1: fewer than 70 of 100 answers are right with the text in front of the AI.
- H2: at 12 weeks, the filled gaps have not gained at least 15 points (out of 100) more than the waiting gaps, or the 95% interval of that difference includes 0.
- H3: the filled gaps gain more than the waiting gaps with web search off. We would then look for a new model version or a leak.

We publish the result in all cases, also when nothing changed.

## Method

### Step 1: find the gaps

- **Questions:** 100 open questions in English on Tibetan Buddhist philosophy. 50 are the questions of the [Geluk pilot](https://github.com/BuddhistAI/buddhist-bench/blob/main/studies/geluk-en50-reference-pilot/README.md), 50 come from exam papers of another school. The questions stay private: AIs could learn them, and the license of the Geluk set is not cleared.
- **AIs:** GPT-6.2 Sol, Claude Sonnet 5.5, Gemini 4 Hydrogen, Grok 4.7 and DeepSeek V4.1 Flash, through OpenRouter. The exact IDs are written down at the freeze.
- **Asking:** each question 2 times to each AI with web search on, as many people use AI, and 2 times with web search off.
- **Marking:** an AI judge marks each answer right, partly right or wrong against the correct answer. Partly right counts as half.
- **A gap:** at most 3 points out of 10 with web search on, **and** an expert confirms that the correct answer is correct and that a published source supports it. When most AIs give the same "wrong" answer, the correct answer is checked first, because it may be the mistake.
- **If there are too few:** we need 40 gaps. With fewer than 40, we add up to 100 questions. With fewer than 30 after that, we stop and report how good the AIs already are.

### Step 2: split and measure before

- A person who does not write the texts makes **two new wordings** of each gap's question. All measurements use only these. The writers never see them. This avoids two errors: a text written to fit the question, and gaps that seem to improve only because they were picked on a bad day.
- A script pairs gaps with a similar topic and score. In each pair, chance decides which one is filled.
- First measurement: 40 gaps × 2 wordings × 5 AIs × 2 times, with web search on and off.
- The 20 waiting gaps are not put on the Gaps page until the end. Someone could fill them.

### Step 3: fill 20 gaps

- An expert writes a short text for each gap (about 200 to 400 words), in their own words, naming the tradition and citing published sources. A second expert checks it.
- **Test before publishing (H1):** the AIs get the text with the question. If they still answer wrong, the text may be unclear. It may be rewritten once.
- **Where:** one public page for each gap, on a site that search engines already read. The text must be readable without JavaScript. Where a Wikipedia article fits, we also propose the fact on its talk page, say who we are, and let its editors decide. Before any proposal, we tell the Wikipedia community about the study and follow [their guidance for researchers](https://en.wikipedia.org/wiki/Wikipedia:Ethically_researching_Wikipedia).
- All 20 pages go online within one week. Each is logged with address, date, sources and content hash in the [intervention log format](https://github.com/BuddhistAI/buddhist-bench/blob/main/docs/intervention-study.md) of buddhist-bench.

### Step 4: measure again

- With web search on, 2, 6 and 12 weeks after publishing. With web search off, at 12 weeks only.
- All answers from step 2 on are marked again together at the end, in random order, by one judge version. The judge does not know the date or which half a gap is in.
- An expert, also without knowing, marks 200 of these answers. If the expert and the judge disagree on more than 1 in 5, the experts mark all answers of the first and last measurement.

## Metric

- **Headline:** (gain of the 20 filled gaps) − (gain of the 20 waiting gaps), in points out of 100, from the first measurement to 12 weeks, web search on, mean of the 5 AIs. A gap counts in its half even if its page failed or an editor refused it.
- **Also reported:** the same at 2 and 6 weeks and for each AI; how often an answer cites our page; gaps that got worse.
- **Interval:** 95% bootstrap over the pairs of gaps.

## Is it large enough?

A simulation with 20 gaps in each half:

| Share of filled gaps where an AI finds our text | Expected difference | Chance that we detect it |
| --- | --- | --- |
| 1 in 10 | 6 points | 25% |
| 2 in 10 | 12 points | 65% |
| 3 in 10 | 18 points | 93% |
| 5 in 10 | 29 points | almost 100% |

"Detect" here means only that the 95% interval is above 0. It assumes that AIs start at 20 right answers out of 100 and reach 80 when they find the text. So a small effect can be missed.

What we know from others: a marketing company [published 81 pages on its own well-known site](https://www.semrush.com/blog/how-fast-do-ai-search-platforms-cite-new-content/). After 30 days ChatGPT search cited 42% of them and Google AI Mode 26%. That site is strong and there was no comparison group, so our numbers may be lower. A [randomized study](https://futuretech.mit.edu/publication/science-is-shaped-by-wikipedia-evidence-from-a-randomized-control-trial) found that new Wikipedia articles changed what scientists wrote. It did not test AI.

## Cost estimate

AI cost, at list prices read on 2026-12-23. Nothing has been measured, so each line has a range.

| Part | Expected | Range |
| --- | --- | --- |
| Step 1: find the gaps (2,000 answers) | $100 | $65 to $165 |
| Steps 2 and 3: first measurement, and the test with the text (2,000 answers) | $90 | $60 to $145 |
| Step 4: three measurements (3,200 answers) | $205 | $130 to $345 |
| **Total** | **about $395** | **$255 to $655** |

- Assumed for one answer with web search: 20,000 tokens read, 2,000 written, 2.5 searches at $0.01 each (range: 10,000 / 1,200 / 1.5 to 40,000 / 3,500 / 4). Prices: [models](https://benchlm.ai/hosts/openrouter), [searches](https://nesyona.com/articles/ai-web-search-tool-prices-per-1000-calls-2026). Google asks a little more for searches ($0.014).
- The judge is counted at the price of Claude Sonnet 5.5.
- 100 more questions in step 1, if needed, cost about $100 more. They are not in the total.
- **First a small check:** 5 questions, about $5. It gives the real cost for each answer, and this table is corrected.
- The runner stops at a spending limit. Each step needs a new yes from NT.

People's time, a guess: about 50 hours. Checking correct answers 10, writing 20 texts 20, second check 10, new wordings 3, marking a sample 7. Filling the waiting 20 gaps at the end adds about 30 hours.

## Time

About 5 months: 3 to 4 weeks to find the gaps and measure, 3 to 4 weeks to write and check the texts, 12 weeks of waiting and measuring. The test with the text gives a first result after about 2 months.

## Not in scope

- Better skills or instructions for AI. This experiment is about missing knowledge.
- Other languages and traditions. The same plan can be repeated for them.
- Daily measurements and exact timing: see the [AI-intervention study](../2026-11-ai-intervention-study/PLAN.md).

## Risks and ethics

- **Only true and useful texts.** Each has a source and two experts. No text is written to trick an AI.
- **Wikipedia is not our laboratory.** If its editors say no, we stop there and log it.
- **The API is not the app.** We measure AIs through their API. The apps people use can search in another way.
- **Texts can help the waiting half.** One page may also answer a waiting gap with a similar topic. The expert checks for this before the split and removes such gaps.
- **No large claims.** The result is about these AIs, this topic and these 12 weeks.

## Open before freezing

- [ ] NT approves the cost of the small check and of step 1
- [ ] Two experts, and one person for the new wordings
- [ ] The second set of 50 questions
- [ ] The site for the 20 pages
- [ ] An OpenRouter key as a repository secret in buddhist-bench
- [ ] To build in buddhist-bench: the AI judge for open answers, the pairing script, and measuring on chosen dates (today the runner works daily, and it has only been tested without real AIs)

## Links

- Runner and logs: [buddhist-bench docs/intervention-study.md](https://github.com/BuddhistAI/buddhist-bench/blob/main/docs/intervention-study.md)
- Kinds of mistakes and fixes: [buddhist-bench docs/fixes.md](https://github.com/BuddhistAI/buddhist-bench/blob/main/docs/fixes.md)
