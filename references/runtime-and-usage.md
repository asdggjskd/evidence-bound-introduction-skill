# Runtime, usage, and limits

## Purpose and scope

The Skill drafts, revises, translates, or audits Introduction/Related Work prose while
keeping claims, citations, gap reasoning, and contributions traceable to supplied
research material. It is applicable across research disciplines and for Chinese,
English, or bilingual deliverables, subject to the Agent's language ability and the
available sources. It does not generate Methods/Results sections as a standalone task,
perform general copyediting without the target sections, or replace expert judgment
about literature completeness.

Version: 1.0.0. Runtime dependencies: none beyond an Agent able to read the supplied
materials and write files. The optional auditor uses only the Python standard library.
No network service, API key, personal path, external citation database, or prewritten
case answer is required. Maintain the Skill by editing its working copy, checking the
frontmatter and relative links, rerunning the synthetic example, and testing the auditor
against both valid and missing-field results.

## Challenge invocation

The evaluator installs this directory at `/skills/weekly-skill`. A typical triggering
request is “Write the Introduction and Related Work from the supplied papers and return
the contracted editable files and `result.json`.” The Agent then follows `SKILL.md`;
there is no mandatory script pipeline.

Inputs:

- `/input/task.md`: task, audience, style, language, format, and artifact requirements;
- `/input/case.json`: input identifier, original `output_contract`, and case-specific
  fields;
- other files actually present under `/input`: source papers, fact sheets, manuscripts,
  bibliographies, figures, tables, or related artifacts.

Outputs:

- all contract-required editable artifacts under `/app/output`;
- `/app/output/result.json`, preserving `case_id` and every original contract field and
  type, with honest status, sources, uncertainty, and change records;
- when no alternative is specified, `introduction_related_work.md`, `evidence.md`, and,
  for revision/translation, `change_records.md`;
- real PDF/PNG previews whenever editable Office, slide, or diagram outputs are requested.

Intermediate notes and audit output belong under `/app/work`. Save the main manuscript
and contract-shaped `result.json` before investing in detailed audit work. The 900-second
budget favors one evidence-building pass, one complete draft, and one focused correction
pass over repeated rewriting or exhaustive external searching.

## Ordinary local invocation

Supply the equivalent task file, case JSON, and source documents using the paths of the
local environment; do not create `/input` or `/app/output` assumptions on a user's machine
unless requested. Ask the Agent to use this Skill and identify the desired output
directory. The same evidence and status rules apply, while user-specified filenames and
formats override the challenge defaults.

A complete synthetic input, invocation, and illustrative output is provided in
[minimal-synthetic.md](../examples/minimal-synthetic.md). It is an interface example,
not a formal test case or scientific evidence.

## Citation and document formats

Preserve the citation style required by the task. The workflow can support numeric
styles, author-year styles, and LaTeX/BibTeX workflows when the supplied metadata are
complete. Unknown venue-specific punctuation or ordering is an explicit limitation, not
a reason to invent a style specification. Markdown is the default editable manuscript
when no format is stated; Office, LaTeX, or other formats take precedence when contracted.

## Status and exception behavior

- **Missing material:** identify the absent input and affected claim/artifact; produce
  whatever supported main result is possible and normally use `partial`.
- **Unreadable material or tool failure:** record the actual failed operation and fallback;
  never describe uninspected content as verified. Keep valid partial files.
- **Abstract-only source:** restrict claims and locators to the abstract and label the
  evidence boundary.
- **Empty bibliography or unverifiable citation:** do not invent replacements from model
  memory; request or record the specific missing evidence.
- **Unknown journal format:** preserve the supplied structure and mark only the unknown
  formatting decision for confirmation.
- **Unsupported research gap:** narrow it to the supplied corpus or record why it cannot
  be established; do not claim universal novelty.
- **Conflict between sources:** retain both versions with locators and avoid silently
  selecting one; set `partial` if the conflict materially affects the manuscript.
- **Language switch:** retain claim strength, values, citations, and uncertainty across
  both versions.

## Optional deterministic audit

Set `SKILL_DIR` to the directory containing the loaded `SKILL.md`, then run:

```bash
python3 "$SKILL_DIR/scripts/audit.py" \
  --case /input/case.json \
  --result /app/output/result.json \
  --manuscript /app/output/introduction_related_work.md \
  --out /app/work/audit.json
```

Use `python` instead of `python3` when that is the available interpreter. The auditor
checks JSON parsing, matching `case_id`, detectable original contract fields and JSON
Schema-like types, required manuscript presence, audit-related fields, allowed status,
and obvious unfinished placeholders. It writes a machine-readable report and returns
nonzero for structural errors; warnings identify items requiring human review.

The auditor cannot judge scientific accuracy, citation completeness, route grouping,
research-gap validity, prose quality, or whether an arbitrary output-contract encoding
is semantically correct. Treat it as a final structural aid only. If it is unavailable,
perform those structural checks manually and continue; do not discard or delay the main
manuscript.

## Self-check and limitations

A successful structural audit is not a benchmark score or proof of factual correctness.
External lookup may not be available; abstracts may be insufficient for limitation or
contribution claims; and source excerpts may omit relevant controls or figures. The
Skill therefore reports concrete evidence boundaries and never fills them with general
domain knowledge. Scientific review remains necessary for citation coverage, inferred
limitations, novelty, and contribution strength.
