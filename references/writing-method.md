# Writing and synthesis method

This reference defines evidence semantics. Task mode and output shape are governed by `SKILL.md` and `mode-playbooks.md`.

## Source catalog and compact claim ledger

A source catalog establishes identity and access, not scientific findings:

| key | verified metadata | actual file | accessible content | evidence level |
|---|---|---|---|---|
| S1 | only fields verified in the same work | supplied path | pages/sections actually read | full_text / abstract_only / bibliographic_only |
| C0 | current manuscript or notes | supplied path | relevant sections/tables | current_work |

Use one claim-centric ledger instead of repeating each source in several tables:

| claim ID | manuscript anchor / short proposition | type | source + exact locator | support | qualifier or repair |
|---|---|---|---|---|---|
| L1 | related-work proposition | external fact | S1, section/table/page | direct / partial / unsupported | condition or citation repair |
| G1 | bounded gap proposition | gap inference | L1, L3 | inferred | evidence boundary |
| C1 | current-work contribution | current work | C0, section/table/figure | direct / partial | permitted claim strength |
| E1 | revision or citation operation | edit | original sentence + source | operation | before/after or unresolved |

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
