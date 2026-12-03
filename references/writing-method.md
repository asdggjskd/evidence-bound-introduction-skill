# Writing and synthesis method

This reference defines evidence semantics. Task mode and output shape are governed by `SKILL.md` and `mode-playbooks.md`.

## Source catalog and compact claim ledger

A source catalog establishes identity and access, not scientific findings:

| key | verified metadata | actual file | accessible content | evidence level |
|---|---|---|---|---|
| S1 | only fields verified in the same work | supplied path | pages/sections actually read | full_text / abstract_only / bibliographic_only |
| C0 | current manuscript or notes | supplied path | relevant sections/tables | current_work |

## Coverage obligations and source selection

Inventory the entire supplied corpus before selecting citations. Deduplicate identical works and record metadata conflicts rather than silently choosing a convenient record. For each source, identify its actual role from content: foundational method, representative route, direct comparator, recent progress, supporting context, adverse evidence, or irrelevant/duplicate material.

Coverage is need-driven, not quota-driven. Build obligations from:

- routes and mechanisms required to understand the current manuscript;
- direct baselines, comparators, datasets, metrics, and conditions used in current-work claims;
- key/representative works and recent progress explicitly requested or present in the corpus;
- adverse, null, conflicting, or scope-limiting findings that affect the argument;
- required authors, year, title, venue, DOI, and citation/reference format.

A work is recent only when its verified date is recent relative to the manuscript/corpus context. A work is key or representative only when the task, current manuscript, citation network, or actual content supports that role. Do not infer importance from a filename or recency alone.

Use a compact coverage table:

| obligation | candidate sources | selected claim IDs | manuscript location | status | exclusion/limitation reason |
|---|---|---|---|---|---|

Every excluded source receives a short reason when it was required, representative, or initially selected. Irrelevant and truly duplicate items need only concise deduplication/exclusion entries. Do not cite the whole corpus mechanically and do not hide adverse evidence.

## Sentence-level evidence graph

Use one claim-centric graph instead of repeating each source in several tables. Each row must be specific enough to generate or audit a sentence without reopening the source for basic slots:

| claim ID | rhetorical role | subject / condition / comparator / metric | source + exact locator | support | citation key | qualifier or repair |
|---|---|---|---|---|---|---|
| L1 | route comparison | route A / condition X / baseline B / metric Q | S1, section/table/page | direct | [1] | preserve condition and units |
| G1 | gap inference | supplied routes and shared limitation | L1, L3 | inferred | adjacent cited claims | supplied-corpus boundary |
| C1 | current contribution | current method/result and its actual comparator | C0, section/table/figure | direct | current-work evidence | no unsupported superiority |
| E1 | edit operation | original sentence and authorized change | original + source | operation | affected citation | before/after or unresolved |

For each planned paragraph, list its rhetorical role and claim IDs before prose. Do not write a result sentence with missing comparator, condition, metric, or qualifier when the source supplies those slots. If a slot is absent in the source, do not fill it by inference; decide whether the narrower proposition is useful or the requirement remains unmet.

Locators and claim IDs stay in this ledger, not in a clean manuscript unless explicitly requested. Grouping notes, gap chains, and contribution maps cite claim IDs instead of duplicating source summaries.

## Related-work synthesis

First choose defensible groups from actual similarities: route, mechanism, data modality, objective, evaluation setting, or application constraint. Then select dimensions that distinguish the works within a group:

- method/mechanism and assumptions;
- data, population, task, and evaluation conditions;
- strengths supported by results;
- explicit limitations and trade-offs;
- reproducibility or applicability evidence when actually reported.

Prefer comparative sentences that explain how works differ and why the difference matters. Do not synthesize an equivalence that the sources do not support. If works are too heterogeneous, use a short sequence of precise summaries instead of an artificial route table.

A fact should have one primary rhetorical role. A later gap paragraph may refer to the synthesized limitation but should not repeat all numerical results already presented in the comparison.

## Gap logic

Use this bounded chain:

`related-work claim IDs → common limitation or unresolved difference → inference label and boundary → current-work response → current-work evidence`

The first two elements belong to the cited literature. The inference and proposed response are not source facts and must be labeled by strength and grammar, not by decorative disclaimers.

Permitted gap types include an explicit source limitation, an explicit conflict, or a bounded inference about the supplied corpus. `Abstract_only` and `bibliographic_only` sources do not establish absent experiments, failure, cost, or clinical superiority. Absence from a supplied excerpt is not proof of absence from the field.

If no supported gap exists, omit it when optional or report the unmet requirement when mandatory. Never use universal novelty wording such as “首次”, “fill the blank”, or “no study has” without systematic evidence.

## Current-work contribution alignment

For each proposed contribution, identify the current-work artifact that proves it: method description, analysis, figure, table, experiment, or reported result. Record:

`contribution sentence | current-work locator | evidence actually present | permitted strength | unsupported expansion removed`

Do not turn another paper's result into the current paper's contribution. Do not convert a design goal into a demonstrated advantage, a planned analysis into a completed experiment, or an unreported evaluation into a performance claim.

A contribution may describe what the study does without claiming superiority. Superiority requires a valid comparator and reported evidence; novelty requires evidence beyond an author's optimistic phrasing.

## Claim strength and numerical fidelity

Use the wording justified by the evidence:

- direct observation: `shows`, `reports`, `demonstrates` only within the actual conditions;
- preliminary evidence: explicitly retain the source's preliminary qualifier;
- inference: mark it as an inference or bounded synthesis once, without presenting it as a source quotation;
- prospect: `may`, `could`, or `is expected to` where no completed result is supplied.

Preserve subject, population, dataset, condition, comparator, metric, units, direction, and uncertainty. Do not silently convert percentages, change comparators, or generalize from one condition to all conditions. Keep an adverse or null result when it changes the conclusion.

Quotations must be exact and short. Paraphrases must not be placed in quotation marks. A citation beside one clause does not automatically support every clause in a compound sentence.

## Citation and metadata integrity

For each citation, verify proposition-level support, not topical similarity. For each reference, verify metadata from the same work. Never guess authors, year, title, venue, DOI, URL, volume, or pages. If required metadata is unavailable, omit only the unavailable field when the style permits and disclose the unmet requirement externally; otherwise use `partial`.

Cross-check author spelling/order, year, title, venue, and persistent identifier across the source and reference entry. Duplicate records with the same verified identity must not inflate coverage. Conflicting years or venues remain unresolved until the same work supplies evidence; never select the more convenient value silently.

Record compact coverage counts where useful: supplied items, unique works, selected works, cited works, unresolved citations, orphan references, and unfulfilled explicit coverage obligations. These are audit counts, not quality scores.

Maintain these bidirectional checks:

- in-text citation → reference entry → claim row → exact source locator;
- reference entry → at least one in-text citation, unless an uncited bibliography was requested;
- supplied required source → used claim row or concise exclusion reason;
- selected claim row → manuscript use or explicit unused/excluded reason.

Do not cite every supplied item mechanically. Record exclusions for irrelevant, duplicate, metadata-only, or unverifiable materials. Do not hide a conflicting source merely because it weakens the intended argument.

## Bidirectional repair after editing

Revision, condensation, and translation can detach a qualifier or citation even when individual sentences remain grammatical. After each substantive pass:

1. recheck changed sentences forward against the claim ledger;
2. recheck the full artifact for unresolved and orphan citations;
3. compare bilingual claim/citation sets when applicable;
4. confirm that clean prose contains no evidence-audit commentary;
5. record only substantive repairs in `change_records`.

The final standalone read must make sense without opening the evidence ledger. The ledger supplies verification, not missing scientific context.
