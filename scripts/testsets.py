"""Test papers and test sets: load test-sets/test-sets.yml, check entries, render test-sets/README.md and test-sets.json.

test-sets.json is the same data for other sites (for example the Resources section of the BuddhistAI app).
"""
import json
import re

import yaml

from pages import ROOT, parse

DIR = ROOT / "test-sets"
REPO = "https://github.com/BuddhistAI/knowledge-base"
START, END = "<!-- test-sets:start -->", "<!-- test-sets:end -->"
BB = {"included": "Included", "planned": "Planned", "candidate": "Candidate"}
PARTNER_KINDS = ["exam-board", "monastery", "nunnery", "monastic-college", "university", "temple", "school",
                 "foundation", "project", "other"]
ROLES = {"papers": "Exam papers or test sets", "examiners": "Examiners who grade AI answers",
         "data": "Data or tools", "funding": "Funding or compute",
         "running": "Runs the project"}
FIELDS = ["name", "url", "kind", "traditions", "detail", "languages", "made_by", "level", "format", "size",
          "license", "access", "use", "checked"]
KINDS = {  # value -> (heading, one-line meaning)
    "combined": ("Combined benchmarks", "benchmarks built from parts of the sets below"),
    "exam-papers": ("Exam papers", "real exam questions from a monastery, a school or a national exam system"),
    "expert-questions": ("Expert question sets", "questions written by experts to test knowledge"),
    "task-benchmark": ("Task benchmarks", "tests for a working task, such as OCR, outlines, translation or speech"),
}
TRADITIONS = ["Theravada", "Tibetan", "East Asian", "Indian", "Several", "None"]
TRADITION_NAMES = {"Theravada": "Theravāda", "Tibetan": "Tibetan and Himalayan", "East Asian": "East Asian",
                   "Indian": "Indian (classical)", "Several": "Several traditions", "None": "No tradition (language only)"}
ACCESS = {
    "open": "Open: open license, you may reuse it",
    "open-nc": "Open, non-commercial only",
    "free": "Free to read: no license stated, ask before reuse",
    "gated": "Gated: ask the makers",
    "private": "Private: not public",
    "none-yet": "No data yet",
}
USE = {
    "leaderboard": "On our leaderboard",
    "external-leaderboard": "Has its own leaderboard",
    "imported": "In BuddhistBench",
    "pilot": "Used in a pilot",
    "building": "We are building it",
    "collected": "Collected, permission not asked yet",
    "planned": "Planned",
    "listed": "Not used yet",
}


def load():
    path = DIR / "test-sets.yml"
    lines = path.read_text(encoding="utf-8").splitlines()
    entries = yaml.safe_load("\n".join(lines)) or []
    starts = [i + 1 for i, l in enumerate(lines) if l.startswith("- name:")]
    for e, line in zip(entries, starts):
        e["_line"] = line
    return entries


def task_titles():
    return {p.stem: parse(p)[0]["title"] for p in sorted((ROOT / "tasks").glob("*.md"))}


def check(task_ids):
    errors, seen = [], set()
    for e in load():
        where = f"test-sets/test-sets.yml:{e.get('_line', '?')} ({e.get('name', '?')})"
        errors += [f"{where}: missing '{k}'" for k in FIELDS if k not in e]
        if not str(e.get("url", "")).startswith("https://"):
            errors.append(f"{where}: url must start with https://")
        if e.get("where") and not str(e["where"]).startswith("https://"):
            errors.append(f"{where}: where must start with https://")
        if e.get("kind") not in KINDS:
            errors.append(f"{where}: kind must be one of {list(KINDS)}")
        if e.get("access") not in ACCESS:
            errors.append(f"{where}: access must be one of {list(ACCESS)}")
        if e.get("use") not in USE:
            errors.append(f"{where}: use must be one of {list(USE)}")
        if not e.get("traditions") or any(t not in TRADITIONS for t in e.get("traditions", [])):
            errors.append(f"{where}: traditions must be a non-empty list from {TRADITIONS}")
        if not isinstance(e.get("languages"), list) or not e.get("languages"):
            errors.append(f"{where}: languages must be a non-empty list")
        if "task" in e and e["task"] not in task_ids:
            errors.append(f"{where}: task {e['task']!r} has no page in tasks/ (use task_name for a task without a page)")
        if "task" not in e and not e.get("task_name"):
            errors.append(f"{where}: give task (a task ID) or task_name")
        if not re.fullmatch(r"\d{4}-\d{2}", str(e.get("checked", ""))):
            errors.append(f"{where}: checked must be YYYY-MM")
        if e.get("buddhistbench") not in (None, *BB):
            errors.append(f"{where}: buddhistbench must be one of {list(BB)}")
        if e.get("name") in seen:
            errors.append(f"{where}: duplicate name")
        seen.add(e.get("name"))
    for e in load_partners():
        where = f"test-sets/partners.yml:{e.get('_line', '?')} ({e.get('name', '?')})"
        errors += [f"{where}: missing '{k}'" for k in ["name", "tradition", "kind", "roles"] if k not in e]
        if "url" in e and not str(e["url"]).startswith("https://"):
            errors.append(f"{where}: url must start with https://")
        if e.get("kind") not in PARTNER_KINDS:
            errors.append(f"{where}: kind must be one of {PARTNER_KINDS}")
        if not e.get("roles") or any(r not in ROLES for r in e.get("roles", [])):
            errors.append(f"{where}: roles must be a non-empty list from {list(ROLES)}")
        if "since" in e and not re.fullmatch(r"\d{4}-\d{2}", str(e["since"])):
            errors.append(f"{where}: since must be YYYY-MM")
    return errors


def load_partners():
    path = DIR / "partners.yml"
    lines = path.read_text(encoding="utf-8").splitlines()
    entries = yaml.safe_load("\n".join(lines)) or []
    starts = [i + 1 for i, l in enumerate(lines) if l.startswith("- name:")]
    for e, line in zip(entries, starts):
        e["_line"] = line
    return entries


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def fmt_size(e):
    """Format and size in one cell, with "not stated" written out in full."""
    fmt = "Format not stated" if e["format"] == "not stated" else e["format"]
    size = "Size not stated" if e["size"] == "not stated" else e["size"]
    return f"{cell(fmt)}. {cell(size)}."


def task_label(e, tasks, link=True):
    if "task" in e:
        return f"[{tasks[e['task']]}](../tasks/{e['task']}.md)" if link else tasks[e["task"]]
    return e["task_name"]


def to_json(entries, tasks):
    out = []
    for e in entries:
        row = {k: v for k, v in e.items() if not k.startswith("_")}
        row["task_title"] = task_label(e, tasks, link=False)
        row["kind_title"] = KINDS[e["kind"]][0]
        row["access_title"] = ACCESS[e["access"]]
        row["use_title"] = USE[e["use"]]
        row["edit_url"] = f"{REPO}/blob/main/test-sets/test-sets.yml#L{e['_line']}"
        out.append(row)
    return json.dumps({"_comment": "Generated by scripts/build.py from test-sets/test-sets.yml. Do not edit by hand.",
                       "kinds": {k: v[0] for k, v in KINDS.items()}, "access": ACCESS, "use": USE,
                       "test_sets": out}, ensure_ascii=False, indent=2) + "\n"


def coverage(entries, languages):
    lines = ["### By tradition", "",
             "| Tradition | Exam papers | Expert question sets | Task benchmarks | Open license (any) |",
             "| --- | --- | --- | --- | --- |"]
    for t in TRADITIONS:
        group = [e for e in entries if t in e["traditions"] and e["access"] != "none-yet"]
        counts = [sum(e["kind"] == k for e in group) for k in KINDS if k != "combined"]
        n_open = sum(e["access"] in ("open", "open-nc") for e in group)
        lines.append(f"| {TRADITION_NAMES[t]} | " + " | ".join(str(c) if c else "**none**" for c in counts) +
                     f" | {n_open} of {len(group)} |")
    lines += ["", "### By language", "",
              "Each Buddhist language on our [Languages](../languages/README.md) pages, with the test sets that use it.", "",
              "| Language | Test sets |", "| --- | --- |"]
    for lid, page in sorted(languages.items(), key=lambda kv: kv[1]["meta"]["title"]):
        names = set(page["meta"].get("directory_names", []))
        hits = [e["name"] + (" (planned, no data yet)" if e["access"] == "none-yet" else "")
                for e in entries if names & set(e["languages"])]
        lines.append(f"| [{page['meta']['title']}](../languages/{lid}.md) | " +
                     (cell(", ".join(hits)) if hits else "**none yet**") + " |")
    return lines


def render(tasks, languages):
    entries = load()
    n = {k: sum(e["kind"] == k for e in entries) for k in KINDS}
    lines = [START, "",
             f"**{len(entries)} test sets:** {n['combined']} combined benchmark, {n['exam-papers']} exam paper collections, {n['expert-questions']} expert question sets "
             f"and {n['task-benchmark']} task benchmarks. "
             f"{sum(e['access'] in ('open', 'open-nc') for e in entries)} have an open license "
             f"({sum(e['access'] == 'open-nc' for e in entries)} of them for non-commercial use only). "
             f"{sum(e['use'] in ('leaderboard', 'external-leaderboard', 'imported', 'pilot') for e in entries)} are already used to test AI here or by their makers.",
             "", "## BuddhistBench: what it is built from", "",
             "[BuddhistBench](https://github.com/BuddhistAI/buddhist-bench) is our combined benchmark of Buddhist knowledge. "
             "It takes parts of other sets, one track per source, and scores AI per tradition and language. "
             "Each part keeps its own license and credit.", "",
             "| Part | Tradition | Languages | In BuddhistBench | Status here |", "| --- | --- | --- | --- | --- |"]
    for e in entries:
        if e.get("buddhistbench"):
            lines.append(f"| [{cell(e['name'])}]({e['url']}) | {cell(e['detail'])} | {cell(', '.join(e['languages']))} | "
                         f"{BB[e['buddhistbench']]} | {USE[e['use']]} |")
    lines += ["", "*Candidate* means we may add it; the decision is open.", "", "## What exists", ""]
    for k, (title, meaning) in KINDS.items():
        group = [e for e in entries if e["kind"] == k]
        lines += [f"### {title}", "", f"{title}: {meaning}.", ""]
        if k == "exam-papers":
            lines += ["The monastic papers are listed one by one, by lineage, on [Monastic exam papers we hold](exam-papers.md).", ""]
        lines += [
                  "| Test set | Tradition | Languages | Made by | Level or use | Task | Format and size | License and access | Status here |",
                  "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
        for e in group:
            edit = f"[✎]({REPO}/blob/main/test-sets/test-sets.yml#L{e['_line']} \"Edit this entry\")"
            status = USE[e["use"]]
            if e.get("where"):
                status = f"[{status}]({e['where']})"
            if e.get("missing"):
                status += f"<br>**Help wanted:** {cell(e['missing'])}"
            lines.append(
                f"| **[{cell(e['name'])}]({e['url']})** {edit} | {cell(e['detail'])} | {cell(', '.join(e['languages']))} | "
                f"{cell(e['made_by'])} | {cell(e['level'])} | {task_label(e, tasks)} | {fmt_size(e)} | "
                f"{cell(e['license'])}<br>{ACCESS[e['access']]} | {status} |")
        lines.append("")
    lines += ["## What is missing", "",
              "Counts of the test sets above that have data. Planned sets with no data yet are not counted. "
              "**none** marks a gap where a partner could help.", ""]
    lines += coverage(entries, languages)
    partners = load_partners()
    lines += ["", "## Partners", "",
              "Partners are monasteries, nunneries, exam boards, universities, temples and other organizations that take part. "
              "They give exam papers, or name examiners who grade AI answers by the same standard as their human students. "
              "This makes the results more trustworthy. Each partner gets a report on how AI does on its exams, and credit if it agrees. "
              "We list an organization only after it agrees in writing.", "",
              "| Partner | Country | Tradition | Takes part with | Focus | Since |", "| --- | --- | --- | --- | --- | --- |"]
    for e in partners:
        logo = f'<img src="{e["logo"]}" alt="" height="28"> ' if e.get("logo") else ""
        name = f"[{cell(e['name'])}]({e['url']})" if e.get("url") else cell(e["name"])
        lines.append(f"| {logo}**{name}** | {cell(e.get('country', '–'))} | {cell(e['tradition'])} | "
                     f"{', '.join(ROLES[r] for r in e['roles'])} | {cell(e.get('focus', ''))} | {e.get('since', '–')} |")
    lines += ["", "No exam board or monastery is listed yet: the first ones are being asked now. "
              "To become a partner, [write to us in Discussions](https://github.com/orgs/BuddhistAI/discussions).", ""]
    lines += ["", "**Help fill a gap.** Share past papers or a test set (see the box at the top of this page), "
              "[offer compute or API credits](https://github.com/BuddhistAI/buddhist-benchmarks/issues/new?template=donate-compute.yml) "
              "so we can test AI on a new set, or [ask in Discussions](https://github.com/orgs/BuddhistAI/discussions) "
              "how to support a tradition or language.", "", END]
    return "\n".join(lines)


LINEAGES = ["Nyingma", "Kagyu", "Sakya", "Geluk", "Jonang", "Rimé"]
PAPER_FIELDS = {"id", "lineage", "institution", "institution_bo", "title", "subject", "year_of_study", "exam_year", "format", "note"}
PAPER_FORMATS = ["Typed text", "Scan (PDF)", "Photos", "Book (EPUB)"]


def load_papers():
    return yaml.safe_load((DIR / "exam-papers.yml").read_text(encoding="utf-8")) or []


def check_papers():
    errors, seen = [], set()
    for e in load_papers():
        where = f"test-sets/exam-papers.yml {e.get('id')}"
        if set(e) - PAPER_FIELDS:
            errors.append(f"{where}: unknown fields {sorted(set(e) - PAPER_FIELDS)} (never add teachers, students or file links)")
        if not re.fullmatch(r"BB-\d{3}", str(e.get("id"))) or e["id"] in seen:
            errors.append(f"{where}: id must be a new BB-NNN register id")
        seen.add(e.get("id"))
        if e.get("lineage") not in LINEAGES:
            errors.append(f"{where}: lineage must be one of {LINEAGES}")
        if e.get("format") not in PAPER_FORMATS:
            errors.append(f"{where}: format must be one of {PAPER_FORMATS}")
        if re.search(r"https?://", str(e)):
            errors.append(f"{where}: no links here (files are private)")
    return errors


def render_papers():
    papers = load_papers()
    lines = ["---", "title: Monastic exam papers we hold", "wide: true", "permalink: /test-sets/exam-papers/",
             "summary: \"Every monastic exam paper we hold, by lineage: what text it examines, the year of study, the exam year and the format.\"",
             "---", "", "<!-- Generated by scripts/build.py from test-sets/exam-papers.yml. Do not edit by hand. -->", "",
             "# Monastic exam papers we hold", "",
             f"We hold **{len(papers)} files** of past exam papers from Tibetan monastic colleges, collected for "
             "[BuddhistBench](https://github.com/BuddhistAI/buddhist-bench) (see [Test papers and test sets](README.md)). "
             "This page lists each one, so partners can see what we have and what is missing.", "",
             "- We do not publish the papers or their questions. They stay private until the institution that wrote them gives written permission.",
             "- **Institution** is the monastery, nunnery or college that set the paper, as written at the top of the paper. Empty means the paper does not show it, or we have not checked yet. "
             "Listing a paper here does not mean the institution is a partner: see [Partners](README.md#partners).",
             "- The list is not checked yet: some files may be copies of others, or not exam papers. *Photos* rows are batches of photos not yet sorted into papers.",
             "- **Subject** is filled only when the title names the text. Empty cells mean we do not know yet.", "",
             "| Lineage | Files | Institutions |", "| --- | --- | --- |"]
    for l in LINEAGES:
        group = [p for p in papers if p["lineage"] == l]
        insts = sorted({p["institution"] for p in group if p.get("institution")})
        lines.append(f"| [{l}](#{l.lower().replace('é', '')}) | {len(group)} | {cell(', '.join(insts)) or '–'} |")
    for l in LINEAGES:
        group = [p for p in papers if p["lineage"] == l]
        lines += ["", f"## {l}", "", "| ID | Institution | Title (as on the paper) | Subject | Year of study | Exam year | Format | Note |",
                  "| --- | --- | --- | --- | --- | --- | --- | --- |"]
        for p in group:
            inst = f"{cell(p['institution'])}<br>{cell(p['institution_bo'])}" if p.get("institution") else ""
            lines.append(f"| {p['id']} | {inst} | {cell(p.get('title') or '–')} | {cell(p.get('subject') or '')} | {p.get('year_of_study') or ''} | "
                         f"{p.get('exam_year') or ''} | {p['format']} | {cell(p.get('note', ''))} |")
    lines += ["", "Do you know who wrote one of these papers, or can you give us more? "
              "[Write one short line in Discussions](https://github.com/orgs/BuddhistAI/discussions) and a maintainer contacts you privately.", ""]
    return "\n".join(lines)


def build(out, tasks):
    from languages import load as load_languages
    page = DIR / "README.md"
    text = page.read_text(encoding="utf-8")
    block = render(tasks, load_languages())
    out[page] = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda m: block, text, flags=re.S)
    out[DIR / "test-sets.json"] = to_json(load(), tasks)
    out[DIR / "exam-papers.md"] = render_papers()
    out[DIR / "exam-papers.json"] = json.dumps({"_comment": "Generated by scripts/build.py from test-sets/exam-papers.yml. Do not edit by hand.",
                                                "papers": load_papers()}, ensure_ascii=False, indent=2) + "\n"
    partners = [{k: v for k, v in e.items() if not k.startswith("_")} for e in load_partners()]
    out[DIR / "partners.json"] = json.dumps({"_comment": "Generated by scripts/build.py from test-sets/partners.yml. Do not edit by hand.",
                                             "roles": ROLES, "partners": partners}, ensure_ascii=False, indent=2) + "\n"
