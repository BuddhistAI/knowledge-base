---
title: Test papers and test sets
summary: "Every exam paper, question set and benchmark we know that can test AI on Buddhist tasks: tradition, language, who made it, how it is used, and what is missing."
wide: true
permalink: /test-sets/
---

# Test papers and test sets

This page lists every exam paper, question set and [benchmark](../glossary.md) (a test set with a way to score answers) that we know can test AI on Buddhist tasks. It is for partners: monasteries, nunneries, exam boards, universities, translation groups, funders and AI builders. Use it to see what already exists, what we use, and what is missing. It has four parts: **BuddhistBench** (our combined benchmark and what it is built from), **What exists** (every set, with the monastic exam papers we hold, by lineage), **Partners**, and **What is missing**.

To know if an AI is good at a Buddhist task, we need a test: questions with answers that experts accept. Real exam papers from monasteries and schools are the best tests, because experts already wrote and marked them.

> **Can you help?** If your institution has past exam papers, or you know a test set that is not here, [tell us in Discussions](https://github.com/orgs/BuddhistAI/discussions) or [propose a benchmark](https://github.com/BuddhistAI/buddhist-benchmarks/issues/new?template=propose-benchmark.yml). We use a paper only with written permission, and you decide how it may be used: public, private testing only, or not at all. Private papers are never put online. Your institution is credited by name, and you choose the license. You do not need to describe your papers in public: write one short line in Discussions, and a maintainer then contacts you privately. The ✎ next to each name opens that entry, so you can correct it.

**How to read the table.**

- **Kind:** *exam papers* are real exam questions; *expert question sets* were written to test knowledge; *task benchmarks* test a working task, such as OCR or translation.
- **License and access:** *Open* means an open license, so you may reuse it. *Free to read* means no license is stated: ask the makers before you reuse it. *Private* means it is not public.
- **License and access, all values:** *Open*, *Open, non-commercial only*, *Free to read* (no license stated), *Gated* (ask the makers), *Private* (not public), *No data yet* (planned).
- **Status here:** *On our leaderboard* means we rank AI models and [skills](../glossary.md) on it. *Has its own leaderboard* means its makers rank AI on it. *In BuddhistBench* means it is part of our question benchmark. *Used in a pilot* means we tested AI on it once. *We are building it* and *Planned* mean the data is not ready. *Not used yet* means we know it exists but do not test with it yet.
- "not stated" means the source does not say. We never guess a number or a license. All entries were checked in November or December 2026.

The same data, for other sites and apps: [`test-sets.json`](test-sets.json) and [`partners.json`](partners.json). The entries live in [`test-sets.yml`](test-sets.yml) and [`partners.yml`](partners.yml). Monastic exam papers are listed by lineage only: we name an institution only after it agrees to be credited. For more benchmarks on other religions and the methods we borrow, see BuddhistBench's [related benchmarks](https://github.com/BuddhistAI/buddhist-bench/blob/main/docs/related-benchmarks.md).

<!-- test-sets:start -->

**29 test sets:** 1 combined benchmark, 8 exam paper collections, 8 expert question sets and 12 task benchmarks. 11 have an open license (1 of them for non-commercial use only). 4 are already used to test AI here or by their makers.

## BuddhistBench: what it is built from

[BuddhistBench](https://github.com/BuddhistAI/buddhist-bench) is our combined benchmark of Buddhist knowledge. It takes parts of other sets, one track per source, and scores AI per tradition and language. Each part keeps its own license and credit.

| Part | Tradition | Languages | In BuddhistBench | Status here |
| --- | --- | --- | --- | --- |
| [Thai Dhamma Studies exams (Nak Tham)](https://huggingface.co/datasets/biodatlab/thai_buddhist_studies_exam) | Thai Theravāda | Thai | Included | In BuddhistBench |
| [Kagyu monastic college exam papers](https://github.com/BuddhistAI/buddhist-benchmarks/issues/1) | Kagyu | Tibetan | Planned | Collected, permission not asked yet |
| [Nyingma monastic college exam papers](https://github.com/BuddhistAI/buddhist-benchmarks/issues/1) | Nyingma | Tibetan | Planned | Collected, permission not asked yet |
| [Sakya monastic college exam papers](https://github.com/BuddhistAI/buddhist-benchmarks/issues/1) | Sakya | Tibetan | Planned | Collected, permission not asked yet |
| [Geluk monastic college question sets and papers](https://github.com/BuddhistAI/buddhist-benchmarks/issues/1) | Geluk | Tibetan | Planned | Collected, permission not asked yet |
| [Jonang monastic college exam papers](https://github.com/BuddhistAI/buddhist-benchmarks/issues/1) | Jonang | Tibetan | Planned | Collected, permission not asked yet |
| [Non-sectarian (Rimé) exam papers](https://github.com/BuddhistAI/buddhist-benchmarks/issues/1) | Rimé (non-sectarian) | Tibetan | Planned | Collected, permission not asked yet |
| [Geluk curriculum questions, English 50 (pilot)](https://github.com/BuddhistAI/buddhist-bench/tree/main/studies/geluk-en50-reference-pilot) | Geluk scholastic curriculum (Ganden Shartse) | English | Included | Used in a pilot |
| [Geshe-level questions (pilot sprint)](https://github.com/BuddhistAI/buddhist-benchmarks/issues/12) | Gelug Geshe, and Khenpo or Lopon level in Nyingma, Kagyu and Sakya | Tibetan, English | Candidate | Planned |

*Candidate* means we may add it; the decision is open.

## What exists

### Combined benchmarks

Combined benchmarks: benchmarks built from parts of the sets below.

| Test set | Tradition | Languages | Made by | Level or use | Task | Format and size | License and access | Status here |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **[BuddhistBench](https://github.com/BuddhistAI/buddhist-bench)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L31 "Edit this entry") | All traditions, one track per tradition, text or exam | Thai, English, Tibetan | BuddhistAI contributors, with the makers of each part | Knowledge of Buddhist traditions, built from parts of the sets marked "In BuddhistBench" below | [Buddhist knowledge Q&A](../tasks/buddhist-knowledge-qa.md) | Questions with answers, one track per source; scored per tradition and language. 4,075 public questions (Thai exam track) and format examples; exam tracks from monastic papers in preparation. | MIT (each part keeps its own license)<br>Open: open license, you may reuse it | [We are building it](https://github.com/BuddhistAI/buddhist-bench/blob/main/tracks/index.json)<br>**Help wanted:** Exam papers with permission from every tradition, and examiners to review answers. |

### Exam papers

Exam papers: real exam questions from a monastery, a school or a national exam system.

The monastic papers are listed one by one, by lineage, on [Monastic exam papers we hold](exam-papers.md).

| Test set | Tradition | Languages | Made by | Level or use | Task | Format and size | License and access | Status here |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **[Thai Dhamma Studies exams (Nak Tham)](https://huggingface.co/datasets/biodatlab/thai_buddhist_studies_exam)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L50 "Edit this entry") | Thai Theravāda | Thai | Thai national Dhamma Studies exams; published by Mahidol University (biodatlab) | National Dhamma Studies exams for monks, novices, students and lay people; three levels | [Buddhist knowledge Q&A](../tasks/buddhist-knowledge-qa.md) | Multiple choice, four options. 4,075 questions from 29 papers (2020, 2022, 2023). | Apache-2.0<br>Open: open license, you may reuse it | [In BuddhistBench](https://github.com/BuddhistAI/buddhist-bench/tree/main/tracks/nak-tham)<br>**Help wanted:** A Thai reader to confirm which exam system the papers come from (monastic Nak Tham or lay Dhamma Studies). |
| **[Sri Lankan school exams, Buddhism subject (SinhalaMMLU)](https://arxiv.org/abs/2509.03162)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L68 "Edit this entry") | Sri Lankan Theravāda | Sinhala | Sri Lankan school exams; collected by NAIST | School exams; Buddhism is one subject among many | [Buddhist knowledge Q&A](../tasks/buddhist-knowledge-qa.md) | Multiple choice. 7,044 questions in all subjects; the number of Buddhism questions is not stated. | not stated<br>Free to read: no license stated, ask before reuse | Not used yet<br>**Help wanted:** Ask the makers for the license and the Buddhism subset. |
| **[Kagyu monastic college exam papers](https://github.com/BuddhistAI/buddhist-benchmarks/issues/1)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L84 "Edit this entry") | Kagyu | Tibetan | Kagyu monastic colleges (names kept private until they agree to be credited) | Years 1 to 10 of the monastic college course, 2025 and 2026. Madhyamaka, Prajñāpāramitā, Abhidharma, Vinaya, Uttaratantra, Bodhicaryāvatāra, Kālacakra, Collected Topics, logic, tantra | [Buddhist knowledge Q&A](../tasks/buddhist-knowledge-qa.md) | Scans with typed text, open questions. 49 scanned papers (PDF), most of them typed, and 2 photos. | Permission not asked yet<br>Private: not public | Collected, permission not asked yet<br>**Help wanted:** Answer keys or marking schemes, written permission, and examiners who can review answers. |
| **[Nyingma monastic college exam papers](https://github.com/BuddhistAI/buddhist-benchmarks/issues/1)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L101 "Edit this entry") | Nyingma | Tibetan | Nyingma monastic colleges (names kept private until they agree to be credited) | Monthly and annual exams, years 1 and 2, and question sets on Madhyamaka, Bodhicaryāvatāra, the Three Vows, generation stage and other texts | [Buddhist knowledge Q&A](../tasks/buddhist-knowledge-qa.md) | Photos, scans and typed text, open questions. 18 scanned papers or question sets (PDF) and 50 photos, many typed (count of papers to be checked). | Permission not asked yet<br>Private: not public | Collected, permission not asked yet<br>**Help wanted:** Answer keys, written permission, and examiners who can review answers. |
| **[Sakya monastic college exam papers](https://github.com/BuddhistAI/buddhist-benchmarks/issues/1)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L118 "Edit this entry") | Sakya | Tibetan | Sakya monastic colleges (names kept private until they agree to be credited) | Years 1 to 5 and a special class, 2023. Three Vows, Uttaratantra, Vinaya, Pramāṇavārttika, Treasury of Reasoning, Sūtrālaṃkāra, Abhidharmakośa, Madhyamaka | [Buddhist knowledge Q&A](../tasks/buddhist-knowledge-qa.md) | Scans, 3 typed; open questions. 9 papers. | Permission not asked yet<br>Private: not public | Collected, permission not asked yet<br>**Help wanted:** Answer keys, written permission, typed text for 6 papers, and examiners. |
| **[Geluk monastic college question sets and papers](https://github.com/BuddhistAI/buddhist-benchmarks/issues/1)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L135 "Edit this entry") | Geluk | Tibetan | Geluk monastic colleges (names kept private until they agree to be credited) | Class-by-class question-and-answer sets on definitions (Pramāṇavārttika, Abhidharmakośa, Madhyamaka, Vinaya, Prajñāpāramitā, Collected Topics), first-year Lopon papers, and sets from 2019 and 2022 | [Buddhist knowledge Q&A](../tasks/buddhist-knowledge-qa.md) | Questions with answers (scans); a few files are study notes. 31 files (PDF), 1 typed. | Permission not asked yet<br>Private: not public | Collected, permission not asked yet<br>**Help wanted:** Answer keys checked by examiners, written permission, papers from the Geluk examination board, and typed text. |
| **[Jonang monastic college exam papers](https://github.com/BuddhistAI/buddhist-benchmarks/issues/1)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L152 "Edit this entry") | Jonang | Tibetan | Jonang monastic colleges (names kept private until they agree to be credited) | Madhyamaka and Prajñāpāramitā classes (years 2 and 4) | [Buddhist knowledge Q&A](../tasks/buddhist-knowledge-qa.md) | Scans with typed text, plus 2 question-and-answer books. 3 papers and 2 books. | Permission not asked yet<br>Private: not public | Collected, permission not asked yet<br>**Help wanted:** Answer keys, written permission, and examiners. |
| **[Non-sectarian (Rimé) exam papers](https://github.com/BuddhistAI/buddhist-benchmarks/issues/1)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L169 "Edit this entry") | Rimé (non-sectarian) | Tibetan | Not yet identified | Not yet identified | [Buddhist knowledge Q&A](../tasks/buddhist-knowledge-qa.md) | Photos. 9 photos, not yet sorted into papers. | Permission not asked yet<br>Private: not public | Collected, permission not asked yet |

### Expert question sets

Expert question sets: questions written by experts to test knowledge.

| Test set | Tradition | Languages | Made by | Level or use | Task | Format and size | License and access | Status here |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **[Geluk curriculum questions, English 50 (pilot)](https://github.com/BuddhistAI/buddhist-bench/tree/main/studies/geluk-en50-reference-pilot)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L187 "Edit this entry") | Geluk scholastic curriculum (Ganden Shartse) | English | Questions and answers from Ganden Shartse teaching material; translated into English with AI help | Monastic study of Abhidharma, Logic, Madhyamaka, Mahayana, Vinaya (10 questions each) | [Buddhist knowledge Q&A](../tasks/buddhist-knowledge-qa.md) | Open questions with a reference answer; an AI judge compares two answers at a time. Questions not published. 50 questions. | not cleared for release<br>Private: not public | Used in a pilot<br>**Help wanted:** Permission to release the source material, and a specialist review of the English versions. |
| **[Geshe-level questions (pilot sprint)](https://github.com/BuddhistAI/buddhist-benchmarks/issues/12)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L204 "Edit this entry") | Gelug Geshe, and Khenpo or Lopon level in Nyingma, Kagyu and Sakya | Tibetan, English | Monastic experts from at least two lineages | Geshe and Khenpo level, in Collected Topics, Pramana, Prajnaparamita, Madhyamaka, Abhidharma, Vinaya, Vajrayana | [Buddhist knowledge Q&A](../tasks/buddhist-knowledge-qa.md) | About 100 open questions with a marking guide, and about 50 multiple choice (planned). No items yet. | to be decided; restricted tantric items stay private or are left out<br>No data yet | Planned<br>**Help wanted:** Experts from more lineages, and teacher consent for restricted subjects. |
| **[Bo-bench](https://huggingface.co/datasets/MonlamAI/Bo-bench-v1.0.0)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L221 "Edit this entry") | Tibetan grammar, literature and history | Tibetan | Monlam AI | Tests for Tibetan language models; questions written by subject experts | [Buddhist knowledge Q&A](../tasks/buddhist-knowledge-qa.md) | Multiple choice. Size not stated. | not stated<br>Free to read: no license stated, ask before reuse | Not used yet |
| **[BudHistBenchmark](https://mbingenheimer.net/budhistbenchmark/)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L236 "Edit this entry") | Mostly Chinese and Japanese Buddhist history; some Burma and Thailand | English | Marcus Bingenheimer | Buddhist history, university level | [Buddhist knowledge Q&A](../tasks/buddhist-knowledge-qa.md) | Multiple choice, four options. 260 questions. | not stated<br>Free to read: no license stated, ask before reuse | Not used yet |
| **[BK-EVAL (佛典知識評測資料集)](https://github.com/DILA-edu/BK-EVAL)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L251 "Edit this entry") | Chinese Buddhist canon | Classical Chinese, Chinese | Dharma Drum Institute of Liberal Arts | Knowledge of the Chinese Buddhist canon | [Buddhist knowledge Q&A](../tasks/buddhist-knowledge-qa.md) | Format not stated. Size not stated. | not stated<br>Free to read: no license stated, ask before reuse | Not used yet |
| **[Daham Danuma](https://github.com/sdkaluwitharana/daham-danuma)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L266 "Edit this entry") | Sri Lankan Theravāda | Sinhala | sdkaluwitharana (community) | Dhamma school students | [Buddhist knowledge Q&A](../tasks/buddhist-knowledge-qa.md) | Multiple choice. Size not stated. | CC-BY-SA-4.0<br>Open: open license, you may reuse it | Not used yet |
| **[canoncite](https://huggingface.co/datasets/pralia-labs/canoncite)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L281 "Edit this entry") | Ten public-domain corpora, including the Dhammapada | English | pralia-labs | Correct citation, and saying "I do not know" when the answer is not in the source | [Citation mapping](../tasks/citation-mapping.md) | Citation and abstention items. 622 items in all corpora. | CC-BY-4.0<br>Open: open license, you may reuse it | Not used yet |
| **[TLUE](https://arxiv.org/abs/2503.12051)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L296 "Edit this entry") | General Tibetan knowledge; no Buddhism category | Tibetan | UESTC, Tibet University and others | General knowledge, translated from Chinese benchmarks | [Buddhist knowledge Q&A](../tasks/buddhist-knowledge-qa.md) | Multiple choice. 22,963 questions. | CC-BY-NC-SA 4.0<br>Open, non-commercial only | Not used yet |

### Task benchmarks

Task benchmarks: tests for a working task, such as OCR, outlines, translation or speech.

| Test set | Tradition | Languages | Made by | Level or use | Task | Format and size | License and access | Status here |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **[Tibetan table-of-contents extraction (sa-bcad)](https://github.com/BuddhistAI/buddhist-benchmarks/tree/main/tasks/toc-extraction/data/bo/v2)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L313 "Edit this entry") | Tibetan commentaries | Tibetan | BuddhistAI contributors, from public-domain e-texts | Finding the outline headings (sa-bcad) in commentaries | [Table-of-contents extraction](../tasks/toc-extraction.md) | Passage in, list of headings out (JSONL). 85 passages, 394 headings (version 2.0.0). | MIT<br>Open: open license, you may reuse it | [On our leaderboard](https://buddhistai.github.io/buddhist-benchmarks/)<br>**Help wanted:** A Tibetan reader to check one answer key (Jewel Garland). |
| **[AI text outline benchmark](https://huggingface.co/datasets/openpecha/ai-text-outline-benchmark)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L330 "Edit this entry") | Tibetan Buddhist texts | Tibetan | OpenPecha | Finding section breaks in whole texts | [Table-of-contents extraction](../tasks/toc-extraction.md) | Texts with human-confirmed section breaks. 124 texts. | CC-BY-4.0<br>Open: open license, you may reuse it | Not used yet |
| **[Page-to-character outline benchmark](https://huggingface.co/datasets/BDRC/PageToChar-Outline-benchmark)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L345 "Edit this entry") | Tibetan library volumes | Tibetan | BDRC | Finding where a text starts and ends inside OCR pages | [Table-of-contents extraction](../tasks/toc-extraction.md) | Format not stated. Size not stated. | not stated<br>Free to read: no license stated, ask before reuse | Not used yet |
| **[Tibetan colophons, Tibetan to French](https://github.com/BuddhistAI/buddhist-benchmarks/tree/main/tasks/translation/data/bo-fr)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L360 "Edit this entry") | Canonical and later colophons | Tibetan, French | BuddhistAI contributors, with the method of Drupchen | Translation of colophons, scored by meaning units | [Translation](../tasks/translation.md) | Colophon with context in, French translation out; AI judge checks each meaning unit. Format example only; 30 real colophons planned. | MIT<br>No data yet | We are building it<br>**Help wanted:** A reader of classical Tibetan to write and check the meaning units. |
| **[MITRA-zh-eval](https://aclanthology.org/2025.nlp4dh-1.12)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L376 "Edit this entry") | Chinese canon (CBETA) | Classical Chinese, English | Dharmamitra team | Translation of canonical sentences | [Translation](../tasks/translation.md) | Sentence pairs. 2,662 sentence pairs. | paper CC BY 4.0; data license not stated<br>Free to read: no license stated, ask before reuse | Not used yet |
| **[PaliBench](https://github.com/MateMetzger/palibench)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L391 "Edit this entry") | Pali canon | Pali, English | Máté Metzger with Mahachulalongkornrajavidyalaya University | Translation of Pali passages | [Translation](../tasks/translation.md) | Passages with several reference translations (passages and references not in the public repo). 1,700 passages. | not stated<br>Gated: ask the makers | Not used yet |
| **[WYWEB](https://github.com/baudzhou/WYWEB)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L406 "Edit this entry") | Classical Chinese; part of the punctuation data comes from Buddhist scriptures | Classical Chinese, Chinese | baudzhou (ACL Findings 2023 authors) | Nine Classical Chinese tasks, including punctuation and translation into modern Chinese | [Translation](../tasks/translation.md) | Several task formats. About 26,000 translation pairs. | not stated<br>Free to read: no license stated, ask before reuse | Not used yet |
| **[DharmaBench](https://github.com/Intellexus-DSI/DharmaBench)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L421 "Edit this entry") | Indian and Tibetan canonical texts | Sanskrit, Tibetan | Intellexus (Reichman University, University of Hamburg) | Classification and span detection in canonical texts | [Segmentation](../tasks/segmentation.md) | 13 tasks. About 4,900 test items. | data CC-BY-4.0, code Apache-2.0<br>Open: open license, you may reuse it | Not used yet |
| **[BDRC Tibetan OCR benchmark](https://huggingface.co/datasets/BDRC/tibetan-ocr-benchmark)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L436 "Edit this entry") | Woodblock prints and manuscripts | Tibetan | BDRC | OCR of many kinds of prints and manuscripts | [OCR](../tasks/ocr.md) | Page images with transcriptions. Size not stated. | CC0<br>Open: open license, you may reuse it | [Has its own leaderboard](https://huggingface.co/spaces/BDRC/tibetan-ocr-leaderboard) |
| **[Tibetan OCR diagnostic benchmark](https://huggingface.co/datasets/BDRC/tibetan-ocr-diagnostic-benchmark)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L452 "Edit this entry") | Synthetic pages | Tibetan | BDRC | Shows where OCR breaks, one difficulty at a time (for example rotation or page shape) | [OCR](../tasks/ocr.md) | Synthetic page images. 604 images. | CC0<br>Open: open license, you may reuse it | Not used yet |
| **[Tibetan metadata benchmark](https://huggingface.co/datasets/BDRC/Bo_metadata_benchmark)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L467 "Edit this entry") | Tibetan texts | Tibetan | BDRC | Finding title, author, translator, date and other catalog data at the start and end of a text | [Entity extraction](../tasks/entity-extraction.md) | Format not stated. Size not stated. | not stated<br>Free to read: no license stated, ask before reuse | Not used yet |
| **[Tibetan speech-to-text benchmark](https://huggingface.co/datasets/openpecha/tibetan-voice-benchmark)** [✎](https://github.com/BuddhistAI/knowledge-base/blob/main/test-sets/test-sets.yml#L482 "Edit this entry") | Audio books, teachings and other recordings | Tibetan | Monlam AI and OpenPecha | Speech recognition | Speech to text | Audio with reviewed transcripts. Size not stated. | MIT<br>Open: open license, you may reuse it | Not used yet |

## What is missing

Counts of the test sets above that have data. Planned sets with no data yet are not counted. **none** marks a gap where a partner could help.

### By tradition

| Tradition | Exam papers | Expert question sets | Task benchmarks | Open license (any) |
| --- | --- | --- | --- | --- |
| Theravāda | 2 | 2 | 1 | 2 of 5 |
| Tibetan and Himalayan | 6 | 2 | 8 | 6 of 16 |
| East Asian | **none** | 2 | 2 | 0 of 4 |
| Indian (classical) | **none** | **none** | 1 | 1 of 1 |
| Several traditions | **none** | 1 | **none** | 2 of 2 |
| No tradition (language only) | **none** | 1 | **none** | 1 of 1 |

### By language

Each Buddhist language on our [Languages](../languages/README.md) pages, with the test sets that use it.

| Language | Test sets |
| --- | --- |
| [Burmese](../languages/burmese.md) | **none yet** |
| [Buryat](../languages/buryat.md) | **none yet** |
| [Chinese](../languages/chinese.md) | BK-EVAL (佛典知識評測資料集), WYWEB |
| [Classical Chinese](../languages/classical-chinese.md) | BK-EVAL (佛典知識評測資料集), MITRA-zh-eval, WYWEB |
| [Dzongkha](../languages/dzongkha.md) | **none yet** |
| [Japanese](../languages/japanese.md) | **none yet** |
| [Kalmyk](../languages/kalmyk.md) | **none yet** |
| [Khmer](../languages/khmer.md) | **none yet** |
| [Korean](../languages/korean.md) | **none yet** |
| [Ladakhi and other Himalayan languages](../languages/himalayan-tibetic.md) | **none yet** |
| [Lao](../languages/lao.md) | **none yet** |
| [Mongolian](../languages/mongolian.md) | **none yet** |
| [Nepali](../languages/nepali.md) | **none yet** |
| [Newari (Nepal Bhasa)](../languages/newari.md) | **none yet** |
| [Pali](../languages/pali.md) | PaliBench |
| [Sanskrit](../languages/sanskrit.md) | DharmaBench |
| [Sinhala](../languages/sinhala.md) | Sri Lankan school exams, Buddhism subject (SinhalaMMLU), Daham Danuma |
| [Thai](../languages/thai.md) | BuddhistBench, Thai Dhamma Studies exams (Nak Tham) |
| [Tibetan](../languages/tibetan.md) | BuddhistBench, Kagyu monastic college exam papers, Nyingma monastic college exam papers, Sakya monastic college exam papers, Geluk monastic college question sets and papers, Jonang monastic college exam papers, Non-sectarian (Rimé) exam papers, Geshe-level questions (pilot sprint) (planned, no data yet), Bo-bench, TLUE, Tibetan table-of-contents extraction (sa-bcad), AI text outline benchmark, Page-to-character outline benchmark, Tibetan colophons, Tibetan to French (planned, no data yet), DharmaBench, BDRC Tibetan OCR benchmark, Tibetan OCR diagnostic benchmark, Tibetan metadata benchmark, Tibetan speech-to-text benchmark |
| [Tuvan](../languages/tuvan.md) | **none yet** |
| [Vietnamese](../languages/vietnamese.md) | **none yet** |

## Partners

Partners are monasteries, nunneries, exam boards, universities, temples and other organizations that take part. They give exam papers, or name examiners who grade AI answers by the same standard as their human students. This makes the results more trustworthy. Each partner gets a report on how AI does on its exams, and credit if it agrees. We list an organization only after it agrees in writing.

| Partner | Country | Tradition | Takes part with | Focus | Since |
| --- | --- | --- | --- | --- | --- |
| <img src="https://buddhistai.github.io/assets/supporters/ubi.png" alt="" height="28"> **[Unione Buddhista Italiana (Italian Buddhist Union)](https://unionebuddhistaitaliana.it/en/)** | Italy | All traditions | Funding or compute |  | – |
| **Buddha Educational Foundation** | Taiwan | All traditions | Funding or compute | Tests of AI models and skills in Chinese (translation into Chinese and editing). The foundation publishes Buddhist books free of charge. | – |
| **[WeBuddhist](https://webuddhist.com/)** | – | All traditions | Runs the project | Executing partner, does the day-to-day work | – |

No exam board or monastery is listed yet: the first ones are being asked now. To become a partner, [write to us in Discussions](https://github.com/orgs/BuddhistAI/discussions).


**Help fill a gap.** Share past papers or a test set (see the box at the top of this page), [offer compute or API credits](https://github.com/BuddhistAI/buddhist-benchmarks/issues/new?template=donate-compute.yml) so we can test AI on a new set, or [ask in Discussions](https://github.com/orgs/BuddhistAI/discussions) how to support a tradition or language.

<!-- test-sets:end -->
