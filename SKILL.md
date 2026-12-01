---
name: evidence-bound-introduction
description: >-
  Use when asked to draft, revise, reorganize, add or verify citations for, translate,
  or audit an academic Introduction and/or Related Work from supplied papers, notes,
  manuscripts, or an output contract. Especially useful for research background,
  method-route comparison, research-gap derivation, contribution statements, and
  claim-citation alignment. Do not use for Methods/Results writing, general copyediting
  without an Introduction/Related Work component, or literature summaries with no
  writing, revision, or verification deliverable.
---

# Evidence-bound Introduction and Related Work

Produce an editable manuscript whose factual claims, citations, research gap, and
contributions can be checked against the supplied material. The writing task and its
original output contract take precedence over every default below.

## 1. Establish the contract and evidence boundary

1. Read `/input/task.md`, `/input/case.json`, and the actual supplied files. Inspect
   PDFs or Office files themselves; never infer scientific content from filenames,
   domain labels, abstracts alone when full text is available, or prior knowledge.
2. Identify the requested action (draft, revise, restructure, complete citations,
   translate, or audit), audience, language, length, section format, citation style,
   required artifacts, `case_id`, and every original `output_contract` field and type.
3. Inventory source identifiers, verified bibliographic metadata, full-text/abstract
   availability, and usable page/section/table locators. Keep source facts, the current
   authors' results, and your synthesis distinct. Do not silently resolve conflicts.
4. Work under `/app/work`. Save all requested deliverables under `/app/output`. If the
   contract gives no manuscript name, use `introduction_related_work.md`; if it gives
   a name or editable format, follow it exactly and render required previews.

## 2. Save a usable partial result early

Before detailed polishing, save a contract-shaped draft manuscript and
`/app/output/result.json`. Preserve `case_id`, every original output-contract field,
and each field's required type. Add `status`, `sources`, `uncertainty`, and
`change_records`, or use existing contract fields that unambiguously carry those
meanings. Update these files incrementally; auxiliary analysis must never displace the
main manuscript.

Use `success` only when all required artifacts are present and no material factual,
citation, or format gap remains. Use `partial` for a usable deliverable with specified
unresolved limits. Use `failed` when execution prevents a usable main deliverable.
Distinguish missing input, unreadable input, unverifiable information, and tool failure.

## 3. Build the minimum evidence model

Read [writing-method.md](references/writing-method.md) when drafting, comparing,
deriving a gap, aligning contributions, or checking claim strength.

For each cited work, record only what the available source supports:

- stable citation key and verified authors, year, title, and venue/source;
- source file plus page, section, table, or another precise locator;
- problem setting, method/technical route, data or evaluation context where relevant;
- findings with original qualifiers and key numbers needed by the manuscript;
- explicitly stated limitations, separately from limitations inferred by your synthesis;
- exact manuscript claim(s) the source supports.

Never invent a DOI, author, year, result, quotation, limitation, or locator. Do not use
an abstract to imply full-text verification. External lookup is optional, not a required
pipeline: use it only when the task permits and supplied evidence is insufficient, match
the record to the same work, and label what remains verified only at abstract/metadata
level. Do not manufacture coverage of foundational or recent work absent from the
allowed evidence base.

For the current manuscript, map each proposed contribution to its actual method,
figure/table, experiment, analysis, or stated conclusion. An intended experiment,
unshown ablation, or expected improvement is not an established result.

## 4. Draft by argument, not by paper summary

Unless the requested genre forbids headings, make four functions easy to identify and
connect; they may be paragraphs within the required Introduction/Related Work sections
rather than extra headings.

1. **Research background:** establish the concrete problem, technical constraints, and
   present significance through cited findings, not generic importance claims.
2. **Related work:** group by problem formulation, method/technical route, or evaluation
   setting. Compare works within shared dimensions and state trade-offs and conditions;
   do not concatenate one-summary-per-paper paragraphs or use chronology as the default.
3. **Research gap:** derive the gap from shared limitations, uncovered conditions, or
   conflicting findings in the cited evidence. Mark the synthesis as an inference where
   appropriate, then state how this study addresses that specific gap. Avoid universal
   novelty claims unless the evidence warrants them.
4. **Contributions:** give a small set of concrete, checkable statements corresponding
   to actual methods and results. Preserve scope, comparators, metrics, and qualifiers;
   do not turn an implementation detail into an unsupported conceptual advance.

Place citations immediately after the particular claims they support. Ensure every
reference cited in the manuscript resolves to one evidence record and every evidence
record used in the manuscript has matching metadata. Use the requested citation and
reference style; do not impose a style when none is requested.

For revision, preserve supported text, the requested voice, and formatting; record
substantive original-to-revised changes and reasons. For bilingual output, align
paragraphs, claims, numbers, qualifiers, and citation keys across languages without
introducing new facts. For a structured-writing task, preserve the requested structure
rather than forcing a prose template.

## 5. Deliver evidence and boundaries

Unless the original contract specifies other files, retain:

- `introduction_related_work.md`: clean, editable main manuscript, without audit notes
  or unresolved-placeholder clutter;
- `evidence.md`: compact claim-source mapping, grouping rationale, gap derivation, and
  contribution-evidence alignment, with concrete locators;
- `change_records.md` for revision/translation tasks, or equivalent structured entries
  in `result.json` when the contract requires a single artifact;
- `result.json`: original contract fields plus honest status, source list, specific
  uncertainties, and change records.

Keep known gaps out of factual prose. If a needed claim cannot be supported, remove it,
rewrite it as a clearly bounded author hypothesis when the genre allows, or leave a
specific human-confirmation item outside the clean manuscript and set `partial` when
material. Report conflicts and unresolved metadata explicitly rather than choosing the
most convenient value.

## 6. Audit after the main manuscript is safe

Read [runtime-and-usage.md](references/runtime-and-usage.md) for invocation, output,
failure, and self-check details. Perform a manual pass first:

- requested genre, audience, language, length, files, and original contract are matched;
- background, grouped comparison, evidence-derived gap, contributions, and citations
  are all present when required by the task;
- each factual claim and number has adequate support and calibrated strength;
- grouping, gap logic, and contribution mappings are independently inspectable;
- no unsupported metadata, orphan citations, copied examples, secrets, or placeholders
  remain; all material uncertainties are specific and visible.

Then, if Python is available, optionally run the standard-library audit script from the
loaded Skill directory; see the usage reference for the exact command. It supplements,
not replaces, scientific review. If it is unavailable or fails, perform the equivalent
manual checks, record the limitation, and keep the valid main deliverables.

Finish only when the editable main result and `result.json` agree, source mappings are
traceable, status reflects unresolved limits, and all output files are under the
required output directory.
