---
title: "One public documentation site"
date: 2026-12-20
author: ngawangtrinley
journeys: [share-know-how, understand-the-field]
pages: ["https://buddhistai.github.io/knowledge-base/", "https://buddhistai.org/docs"]
state: approved
---

# One public documentation site

## Problem

The project lead requested one public documentation destination to avoid confusion over which version of the docs is authoritative. Readers currently encounter a separate GitHub Pages knowledge base and BuddhistAI Docs. Contributors likewise have two places to update.

## Change

The main website's Docs is the canonical source. Its Reference library contains the migrated task, workflow, tutorial, language, paper and experiment articles. Its existing Product Constitution, platform instructions and terminology take precedence over historical material. Old knowledge-base pages now redirect to the corresponding article or the relevant Docs section; a direct link remains for browsers without JavaScript. The old repository is a historical archive, not another maintained documentation source.

## Journeys and pages

- Understand the field: a reader following an old bookmark arrives in the main Docs and can navigate between current instructions and reference material without switching sites.
- Share know-how: a contributor edits the main frontend Docs source rather than the archived knowledge-base copy; original files and authorship remain available for provenance.

## Files

- `_layouts/default.html`: replace the rendered duplicate documentation with canonical redirects and a fallback link.
- `README.md`, `CONTRIBUTING.md`: mark the old repository as historical and direct contributors to the main Docs source.

## Not in scope

Deleting source files or research assets, or changing the grading methodology. The redirects must not be merged until the consolidated main Docs is live.

## Review

Checked that migrated pages have corresponding deep links, non-migrated obsolete guides land in the authoritative section, and original research assets remain available. The project lead explicitly requested the consolidation. No external AI review was run.
