---
name: evidence-bound-introduction
description: Draft, revise, translate, or citation-audit an academic Introduction or Related Work section while preserving the task's exact output contract, permitted edit scope, scientific claim strength, and claim-to-source traceability. Use for introduction/related-work writing, related-literature comparison, research-gap derivation, contribution alignment, citation completion or repair, bilingual versions, and structured variants of those tasks. Do not use for standalone Methods/Results writing or unrelated copyediting.
---

# Evidence-bound Introduction and Related Work

Version 2.0.0. The governing rule is **task-shaped writing with bidirectional evidence reconciliation**. First determine what the case permits and requires; then produce only that deliverable. Do not force every case into a four-section full draft.

## Required inputs and output location

When the standard harness layout exists, read `/input/case.json`, `/input/task.md`, and every referenced manuscript/source that is available. Work under `/app/work` and write final artifacts under `/app/output`.

Always preserve `case_id`. Inspect `output_contract` before drafting, including original top-level fields, nested `properties`, `required`, `type`, `items`, `enum`, and `additionalProperties`. Distinguish inline content from artifact paths. Never replace an object or array with a display string.

Save an honest contract-shaped partial result as soon as a usable main artifact exists. Keep `result.json` and every promised artifact synchronized through the final save.

## 1. Compile a requirements profile

Before extracting evidence, write a compact internal profile from the task wording, schema, and actual files:

- actions: `draft`, `revise`, `citation_edit`, `citation_audit`, `translate`, `format`, or `audit`; compound tasks may have several;
- modifiers: bilingual, structured, paragraph-limited, length-limited, section-limited, or multi-artifact;
- exact language, paragraph/section organization, citation/reference style, filenames, editable formats, and preview requirements;
- permitted edit scope and elements that must remain unchanged;
- scientific elements explicitly required: background, comparison, gap, contributions, change log, or only a subset;
- explicit requirements that the available evidence may not satisfy.

Do not infer a task mode from `case_id`, discipline labels, or filenames alone. Read [mode playbooks](references/mode-playbooks.md) for the applicable action. A one-paragraph request remains one paragraph even if the task also requires references.

## 2. Inventory evidence once

Read the supplied manuscript first to establish current-work evidence, then read each needed related-work source. Do not require external search or DOI enrichment when the supplied evidence is sufficient.

Create a compact source catalog: source key, verified metadata, actual file, accessible content, and evidence level (`full_text`, `abstract_only`, `bibliographic_only`, or `current_work`). A title or abstract is not permission to invent methods, numerical results, limitations, or field-wide novelty.

For each proposition selected for writing, record one claim-ledger row:

`claim ID | manuscript anchor/short proposition | claim type | source key + exact locator | direct/inferred/partial/unsupported | qualifier or repair`

Separate related-literature evidence, current-work evidence, gap inference, and editing operations. Use exact page/section/table locators where available. Retain conflicts and adverse evidence that affect claim strength.

Use [writing and synthesis method](references/writing-method.md) for comparison dimensions, bounded gap derivation, contribution alignment, citation support, and claim strength. Keep the ledger claim-centric: later grouping, gap, and contribution notes reference claim IDs instead of retelling every source.

## 3. Plan the argument, then save the main artifact

For a full draft, make a short argument plan before prose: problem/setting → grouped routes and shared comparison dimensions → bounded gap → current response and evidence-supported contributions. Give each fact one primary rhetorical role; later paragraphs should synthesize rather than repeat it.

For revision or citation tasks, plan the smallest sufficient edits instead. For structured tasks, populate the requested schema directly. Do not create `introduction_related_work.md` unless it is requested or is an appropriate main artifact for a prose task.

When the output contract declares evidence or a claim ledger, save `evidence.md` (or the requested filename). A clean manuscript and its audit apparatus must remain separate.

### Clean-manuscript rules

Unless inline audit annotations are explicitly requested:

- use the requested citation style, otherwise preserve the manuscript's established style; use one simple consistent fallback when none exists;
- keep local filenames, page/section locators, claim IDs, status language, and workflow explanations out of the manuscript;
- put source locators and unavailable-metadata notes in the evidence/result artifacts, not in citation strings;
- keep substantive scientific qualifications in the manuscript, such as the actual evaluation condition or population;
- do not insert TODOs, fabricated bibliographic fields, or generic research-gap prose;
- do not add headings, contributions, or a reference list that the task did not request.

For Related Work, group compatible works by method, mechanism, or comparison dimension. Prefer multiple works synthesized in the same paragraph over one-paper-per-paragraph summaries. Do not force mutually incompatible works into a route merely to satisfy a template.

## 4. Reconcile in both directions

### Forward: manuscript to evidence

For every atomic external fact, number, quotation, gap assertion, and current-paper contribution:

1. locate its manuscript sentence and corresponding claim row;
2. verify the exact source and locator;
3. classify support as direct, bounded inference, partial, or unsupported;
4. preserve subjects, conditions, comparator, metric, polarity, units, and hedges;
5. place the citation beside the proposition it supports;
6. map contributions to current-work methods, analyses, figures, tables, or results—not to another paper's findings;
7. repair unsupported or overstrong text before finalization.

Ordinary transitions need no evidence row.

### Reverse: evidence to manuscript

Check that:

- every in-text citation resolves to a reference and evidence row;
- every reference is cited, unless an intentionally uncited bibliography was requested;
- every required source is used or has a concise exclusion reason;
- every selected evidence row is used or explicitly marked unused;
- every requested comparison/gap/contribution is present and evidence-bounded;
- every limitation or conflict that changes claim strength is reflected in the text or has a documented reason for omission;
- bilingual versions contain the same claims, numbers, qualifiers, citations, and paragraph order, or document an authorized structural change.

Reverse reconciliation is not citation dumping. Exclude irrelevant, duplicate, metadata-only, or unverifiable sources with reasons. After moving, shortening, or translating a sentence, repeat the forward check for that sentence.

## 5. Status and result semantics

Use the contract's status vocabulary when specified; otherwise use `success`, `partial`, or `failed` consistently.

- `success`: every explicit task requirement is fulfilled, all required artifacts exist, and no delivered claim remains knowingly unsupported or overstrong. Non-blocking source/study limitations may remain in `uncertainty`.
- `partial`: a usable main artifact exists but at least one explicit requirement is unmet or materially compromised. Name the unmet requirement specifically.
- `failed`: execution prevented any usable main artifact.

Do not equate every disclosed limitation with `partial`; do not call a saved but incomplete deliverable `success`.

Keep `sources` limited to scientific materials actually used, with verified metadata, locator, and evidence level where permitted. `change_records` describe substantive content/citation changes: a draft normally needs one concise creation record; a revision records meaningful `before → after`, reason, and evidence. Routine file saves and status transitions are not change records.

Preserve all original contract fields and types. If a strict schema forbids an otherwise customary provenance field, keep the result schema-valid, put traceability in a permitted artifact, and record the contract conflict rather than inventing aliases. Artifact paths must be relative when required and resolve to real files.

## 6. Final quality gates

Before completion, verify:

- exact task mode, language, length, paragraph/section count, filenames, formats, and permitted edit scope;
- correct, sufficient, complete writing rather than generic fluency;
- grouped comparison and one bounded reasoning chain from literature to gap to current response where those elements are requested;
- no fabricated fact, quotation, author, year, venue, DOI, experiment, result, novelty claim, or completed operation;
- citation/reference bidirectional resolution and adjacent proposition-level support;
- current-work claims supported by current-work evidence;
- clean standalone prose with no audit leakage or unnecessary repetition;
- a complete, schema-valid `result.json`, synchronized artifacts, and honest uncertainty/change records.

Read [runtime, dependencies, exceptions, and audit usage](references/runtime-and-usage.md) before finalizing. Run the optional standard-library structural audit, then manually inspect the main artifact and unresolved warnings. A structural pass is not scientific certification.

## Efficiency and fallback

Parse the contract and mode once, read each needed source once, maintain one claim ledger, and perform one full reconciliation followed by targeted repairs. Save a usable draft before deep polishing and reserve the final portion of the runtime for reconciliation and saving. Avoid repeated wholesale regeneration.

If a parser or optional tool fails, try an available fallback once and record the limitation. If no usable scientific source exists, do not manufacture a generic manuscript: save an honest partial/failed result and identify exactly what is missing.
