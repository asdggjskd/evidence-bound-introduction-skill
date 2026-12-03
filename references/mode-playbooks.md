# Case-mode playbooks

Select every action that the task actually requests. Modifiers such as bilingual, structured, or length-limited apply on top of the primary action. Explicit task wording overrides these defaults.

## Full or partial drafting

Use when the task asks for new Introduction/Related Work prose.

1. Translate the requested length, section organization, language, and citation style into hard constraints.
2. Inventory the whole supplied corpus and establish route, representative/recent-work, comparator, adverse-evidence, and metadata coverage obligations where applicable. Record exclusions instead of silently dropping sources.
3. For a genuinely full draft, plan background, comparison, gap, and contributions only to the requested extent. For a narrow paragraph or subsection, include only the functions that fit the request. Map every planned paragraph to claim IDs before prose.
4. Build comparison from shared dimensions and grouped works. Use individual summaries only when routes or evidence are incompatible.
5. Derive a gap only from explicit limitations and bounded inference. If the evidence cannot support one, do not write a generic gap merely to complete a template.
6. State current-work contributions only at the strength supported by the supplied manuscript or notes.
7. Save a clean draft before polishing; a reference list may be separate when requested or required by the citation style.

Never turn a one-paragraph request into multiple prose paragraphs or four rhetorical headings. Never add an unrequested contribution section.

## Revision

Use the supplied manuscript as the baseline, not as raw material for a wholesale rewrite.

- Freeze supported sentences, voice, structure, citation keys, and formatting unless the requested change requires otherwise.
- Identify the smallest edits that satisfy the stated goal: evidence correction, synthesis, concision, gap alignment, style, or another explicit target.
- Preserve correct citations and repair only mismatched or newly affected attribution.
- Record substantive changes as `location | before | after | reason | source/locator`.
- Recheck all changed claims and global citation resolution after editing.

Do not impose a new citation style, introduce new research claims, or add missing sections merely because a full-draft workflow contains them.

## Citation completion or repair

Scientific prose is frozen except where citation editing is explicitly authorized or a minimal sentence split is necessary for correct attribution.

For each cited proposition, record `support | partial | mismatch | unresolved`, the exact source locator, and the required action. Add a source only when it supports the proposition, not because it shares a topic. Verify metadata from the same work before using it.

Keep separate records for added, removed, replaced, unresolved, and reference-metadata changes. If an unsupported claim cannot be cited from the available corpus, leave the prose unchanged and report the exact unresolved requirement. Do not attach a non-supporting citation to make coverage appear complete.

For numeric or BibTeX-style output, use `scripts/citation_audit.py` to detect mechanical unresolved/orphan keys and metadata-table gaps. Review every diagnostic before editing. For author–year output, manually match the author/year pair and proposition unless a reliable local parser is already available.

## Citation audit without edit permission

Return findings only unless editing is separately requested. Check:

- proposition-level support and adjacent placement;
- unresolved citation keys and orphan references;
- numbers, conditions, polarity, and hedges;
- duplicate or conflicting metadata;
- citations that support only part of a compound sentence.

Do not silently delete mismatches, rewrite unsupported claims, or create a revised manuscript. A structured audit table may be the sole main artifact when requested.

## Translation and bilingual delivery

Maintain one internal claim map shared by both languages. Align paragraph order, citation keys, numbers, units, comparators, scope, and hedges. Use consistent terminology for established technical terms and define abbreviations where required.

Do not add facts, strengthen claims, repair scientific content, or introduce a reference in only one language unless separately authorized. A paragraph merge or split requires a task/venue reason and a change record. Reconcile both languages against the same evidence ledger, then compare their claim and citation sets directly.

## Structured or schema-led tasks

The schema is the primary writing surface.

- Follow exact field names, nesting, array item shape, enum values, ordering where specified, and `additionalProperties` behavior.
- Distinguish literal text from a path: a string containing manuscript text is not a filename, and a path must resolve to a real artifact.
- Use null or empty arrays only where permitted and truthful; otherwise report the unmet requirement.
- Do not invent a default prose manuscript for a structured-only task.
- Do not add claim IDs, quality scores, mode names, or convenience fields unless the schema permits them.

A manual contract checklist remains necessary for schema features the optional auditor does not implement.

## Format-only and editable-document tasks

Change formatting and produce required editable artifacts and previews without unsolicited scientific rewriting. Preserve content, citations, and reference order unless the formatting task explicitly changes them.

For required Office, slide, or diagram deliverables, verify the actual file and render a preview when tools allow. For Markdown-only tasks, do not spend the runtime producing unrequested Office or PDF files.

## Compound and failure cases

A task may require revision plus translation, or citation repair plus structured output. Apply each relevant policy and reconcile the combined result. When requirements conflict, preserve the explicit task/schema constraints and report the conflict rather than choosing silently.

If evidence is insufficient for only part of the task, save the supported portion and use `partial` with the exact unmet requirement. If no usable main deliverable can be produced, use `failed`. Never substitute generic scientific prose for missing evidence.
