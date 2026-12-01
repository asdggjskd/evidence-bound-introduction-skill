# Writing and verification method

This reference defines the reusable reasoning behind the Skill. It supplies no
field-specific facts and must not be cited as a scientific source.

## Evidence record

Use one record per work or, when necessary, per distinct source location. A compact
Markdown table is sufficient for a small corpus; use subsections when cells would become
unreadable.

| Field | Required content |
|---|---|
| `citation_key` | Stable key actually used in the manuscript |
| `metadata` | Verified authors, year, title, venue/source; DOI only when confirmed for this work |
| `locator` | Real filename plus page/section/table/figure; state abstract-only when applicable |
| `problem_setting` | Studied task, conditions, population/system, or assumptions relevant to the claim |
| `route` | Method family or technical approach, expressed in the source's terminology |
| `evaluation` | Data, comparator, metric, or analysis needed to interpret the finding |
| `finding` | Faithful paraphrase with original qualifiers and necessary values |
| `source_limit` | Limitation stated by the source, with locator; empty when none is stated |
| `inferred_limit` | Your bounded inference, explicitly labeled and justified |
| `supports` | Manuscript paragraph/claim identifier(s), not merely a section name |

A citation supports only the proposition established at its locator. Adjacent citations
do not make an unsupported clause valid. When one sentence contains several factual
propositions, ensure the cited source(s) collectively support all of them or split the
sentence.

## Compare technical routes on common dimensions

Select two to five routes that explain the actual research problem. The materials may
suggest groupings such as model family, physical mechanism, data regime, supervision,
computational strategy, intervention, or observational design; do not force machine-
learning terminology onto other research types.

For each route, identify the shared comparison dimensions that matter to the gap, for
example assumptions, applicable conditions, data/evaluation, computational or experimental
cost, and demonstrated limitation. Then synthesize across works. A useful related-work
paragraph normally performs four operations:

1. defines the route and the problem it addresses;
2. compares representative works on one or more common dimensions, with citations at
   the specific claims;
3. states what the evidence establishes and where conditions or conclusions differ;
4. ends with the unresolved issue that motivates the next route or the research gap.

Do not infer that a method lacks a property merely because a paper does not mention it.
Use wording such as “the supplied studies do not establish … under …” when coverage is
limited to the supplied corpus.

## Derive the research gap

Complete a short chain before writing the gap paragraph:

`cited findings/limits → cross-work synthesis → unresolved condition or conflict →
specific response in the current study → evidence that the response exists`

The synthesis is an author inference unless a source explicitly states it. Keep the
inference bounded by the works and conditions reviewed. Do not equate “not discussed in
these papers” with “never studied”. When the materials do not establish a gap, say what
additional evidence is needed and set the appropriate partial status rather than
manufacturing novelty.

Conflicting results are not automatically a gap. First check whether differences in
setting, comparator, data, metric, implementation, or experimental conditions explain
the disagreement. Preserve material qualifiers and unfavorable results.

## Align contributions with current-paper evidence

Use one row per proposed contribution:

| Contribution candidate | Current-paper evidence | Permitted statement | Excluded overclaim |
|---|---|---|---|
| Concrete method/design/theoretical element | Section/equation/algorithm locator | What is actually constructed or derived | Unshown superiority or generality |
| Demonstrated empirical result | Figure/table/result locator | Observed effect with comparator, metric, scope, and qualifier | Expected or selective results |
| Analysis/resource/other contribution | Actual supplied artifact or analysis | Verifiable content and intended use | Availability, completeness, or impact not shown |

A method contribution need not claim a numerical improvement. An empirical contribution
must not be stronger than the reported comparison. If the supplied excerpt omits a
figure, control, or experimental detail needed to settle claim strength, flag that
specific gap instead of assuming it exists.

## Calibrate academic language

Use established-result verbs for observations established in the material, preliminary
verbs for preliminary evidence, and prospective verbs for expected benefits. Mark an
inference once where it enters and carry its scope through later statements. Avoid
“revolutionary”, “first”, “fills the blank”, “proves”, and similar claims unless the
provided evidence directly warrants them.

For formal Chinese, use impersonal constructions such as “本文” or “本研究”, full-width
punctuation, parallel technical phrasing, and 顿号 for enumerations. Define nonstandard
abbreviations at first use while retaining established Latin-script terms. Write
connected academic paragraphs in the manuscript rather than converting the argument
into checklists. For English, use the target venue's conventions and preserve the
source's hedges and scope. Translation changes expression, not evidentiary strength.

## Final cross-check

Read the clean manuscript independently from the notes and test these relationships:

- every key background assertion has a supporting citation;
- every route has a stated grouping basis and at least one cross-work comparison when
  the corpus contains multiple relevant works;
- every gap clause traces to cited limits or is visibly labeled as a bounded inference;
- every contribution has current-paper evidence and no stronger wording elsewhere;
- every in-text citation resolves to matching metadata, and every listed reference is
  cited unless the requested bibliography format explicitly includes uncited works;
- no key unfavorable result, limitation, or unresolved conflict has been omitted to make
  the narrative appear stronger.
