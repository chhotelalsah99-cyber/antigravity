---
name: fasttrack-literature
description: >-
  Search and audit 250M+ academic research papers (OpenAlex, Semantic Scholar,
  and Crossref) via the FastTrack Literature MCP connector. Use whenever the
  user asks to find research papers, conduct a literature review, verify
  citations or bibliography entries, check paper retractions, chase forward or
  backward citations, find similar papers, check journal quality/SJR, test
  research question duplication, map academic debates, or check research gap
  saturation.
---

# FastTrack Literature Skill

Provides live access to all 10 scholarly research tools from the FastTrack Literature MCP server (`https://literature.researchfasttrack.com/mcp`), covering ~250 million open-access and paywalled records across OpenAlex, Semantic Scholar, and Crossref.

> **Prefer native MCP tools if already mounted:** If native MCP tools for `fasttrack-literature` (e.g. `mcp_fasttrack-literature_search_papers` or `call_mcp_tool` on `fasttrack-literature`) are already present in the current session, call them directly. Otherwise (such as in cloud Remote Agent sessions), run the bundled [fasttrack.py](./scripts/fasttrack.py) script.

## Locating & Running `fasttrack.py`

1. If `lookup_skill` displays `[Skill directory: <SKILL_DIR>]`, run:
   ```bash
   python3 "<SKILL_DIR>/scripts/fasttrack.py" <subcommand> [args...]
   ```
2. If no local directory path is shown (e.g., personal cloud skill), retrieve `scripts/fasttrack.py` once using `get_skill_resources(name="fasttrack-literature", filenames=["scripts/fasttrack.py"])`, write it to `<artifact_dir>/scratch/fasttrack.py`, and run `python3 "<artifact_dir>/scratch/fasttrack.py" <subcommand> [args...]`.

## Available Commands (10 Tools)

| Subcommand | Usage & Options | When to Use |
| :--- | :--- | :--- |
| `search_papers` | `search_papers "<query>" [--year-from YYYY] [--year-to YYYY] [--type article\|review] [--oa-only] [--study-design rct,meta-analysis,...] [--limit 20] [--page 1]` | Broad or question-based discovery across ~250M records. Keep `--limit 20` for thorough sweeps. Valid `--study-design` tags: `rct`, `clinical-trial`, `observational`, `case-report`, `systematic-review`, `meta-analysis`, `protocol`. |
| `get_paper` | `get_paper "<doi_or_openalex_id>"` | Fetch merged OpenAlex + Semantic Scholar record, TLDR, influential citations, year-by-year citation trajectory (`counts_by_year`), and `retracted` status (Retraction Watch). |
| `verify_reference` | `verify_reference "<doi_or_full_citation_string>"` | Audit a specific bibliography item or DOI against Crossref (exact authors, volume, pages, online vs. print years). Use this instead of `search_papers` to confirm a specific cited paper exists. |
| `get_references` | `get_references "<doi_or_openalex_id>" [--limit 20]` | Backward snowballing: papers cited by a seed paper. |
| `get_citations` | `get_citations "<doi_or_openalex_id>" [--limit 20]` | Forward snowballing: papers that cite a seed paper (most-cited first). |
| `recommend_similar` | `recommend_similar <id1> [<id2> ...] [--limit 10]` | Expand nearest-neighbor literature around 1+ known seed DOIs or OpenAlex IDs. |
| `get_journal_profile` | `get_journal_profile "<journal_name_or_issn>"` | Check journal volume, OA/APC route, DOAJ status, and SCImago SJR quartiles (note: label SJR as SCImago, never JCR Impact Factor). |
| `run_duplication_test` | `run_duplication_test "<research_question>" [--mode general\|sr] [--year-from YYYY] [--limit 10]` | Test whether a study or systematic review (`--mode sr`) has already been published on the candidate question. |
| `map_topic_debate` | `map_topic_debate "<topic>" [--window-years 3] [--limit 15]` | Cluster recent papers on a topic and surface their shared co-cited foundational core (`common_ancestors`). |
| `check_gap_saturation` | `check_gap_saturation "<gap_statement>" [--window-years 10]` | Plot per-year original-study publication counts to assess whether a gap is closing or viable for synthesis. |
| `call` / `list_tools` | `call <tool_name> '<json_args>'` or `list_tools` | Escape hatch for raw JSON arguments or inspecting server tool updates. |

## Reporting & Citation Rules

- **Ground every claim in returned records:** Never invent DOIs, authors, or years. Results cover both paywalled and open-access papers; prefer `oa.pdf_url` when open-access full text is needed, and always include the openable `url` / DOI link.
- **Flag retractions:** Any paper with `"retracted": true` must be explicitly flagged and never cited as valid evidence.
- **Crossref verification:** An unregistered DOI from `verify_reference` should be reported accurately as *"not registered with Crossref"* rather than certified fake without checking preprint/non-Crossref venues.
- **Citation & Zotero links:** Paper results include `cite_url` (formatted APA/Vancouver/Harvard + single-item Zotero save) and multi-paper results include `zotero_all_url` (or build `https://literature.researchfasttrack.com/zotero?ids=<id1>,<id2>` for up to 50 deduplicated DOIs/OpenAlex IDs, labeled with the exact ID count). Include concise `[Cite](cite_url)` and batch Zotero links unless the user asks to omit them.
- **Confidentiality:** Do not send confidential unpublished experimental numbers in query strings (unattributed server debug logs are retained for ~7 days).
