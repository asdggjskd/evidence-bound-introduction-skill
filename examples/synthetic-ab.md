# Synthetic A/B behavior comparison

This is an explicitly synthetic design example, not an official benchmark and not evidence of a score increase. It makes the v4 behavioral change inspectable without embedding prepared answers for any fixed case.

## Shared synthetic input

Task: produce exactly one Related Work paragraph comparing route A and route B, with numeric citations. S1 reports A under condition X and no cost measurement. S2 reports B under condition Y and an explicit coverage limitation. No universal gap or current-work contribution is requested.

## Anti-pattern: template-first output

The following behaviors are incorrect even if the prose is fluent:

- creating separate Background, Related Work, Gap, and Contributions headings;
- repeating A's condition and B's limitation in every section;
- writing citations such as `[S1, local file, section 2]` in the manuscript;
- adding “the supplied excerpt does not prove…” as repeated workflow commentary;
- deriving a universal novelty claim from two sources;
- duplicating every source summary in source notes, grouping notes, gap notes, and an audit table;
- delaying a complete manuscript while perfecting auxiliary tables or rendering every PDF page;
- polishing prose by introducing new claims or changing citation meaning.

The central failure is not merely verbosity: the output shape exceeds the task, citation presentation is not publication-ready, and evidence roles become difficult to audit.

## Required v4 behavior

Requirements profile:

- action: `draft`;
- modifier: exactly one prose paragraph;
- comparison: A versus B on condition and explicit limitation;
- prohibited additions: universal gap, contributions, extra prose paragraphs, inline audit locators;
- deliverables: clean paragraph, reference list, compact claim ledger, contract-valid result;
- workflow: acquire page-located evidence, save the complete paragraph early, then perform one correctness-preserving argument-polish pass.

Clean manuscript paragraph:

路线 A 在条件 X 下取得所报告的结果，但未提供成本测量[1]；路线 B 在条件 Y 下提高推理速度，同时保留明确的覆盖范围限制[2]。二者分别揭示了不同评价条件下的性能表现与适用边界，不能据此推断任一方法已在真实场景中同时解决成本与覆盖问题。

Compact ledger:

| ID | proposition | source/locator | support | boundary |
|---|---|---|---|---|
| L1 | A under X; no cost measurement | S1 results/limitations | direct | condition X; no cost inference |
| L2 | B under Y; limited coverage | S2 results/limitations | direct | condition Y |
| I1 | bounded comparison sentence | L1, L2 | inferred | supplied sources only |

The ledger has one row per proposition and does not restate the same evidence in additional per-source and gap tables.

## Release interpretation

A structural JSON audit alone would not detect the anti-pattern's paragraph violation or scientific overreach. Acceptance therefore requires both the structural audit and a standalone task-shape/evidence review.

The same source limitations can coexist with `success` here because they are accurately disclosed and the task does not request cost, real-condition evaluation, or universal novelty. If the task explicitly required a cost comparison or DOI completion that the sources cannot support, `partial` would be required instead.
