# Minimal synthetic v4 example

All works, values, and requirements below are synthetic. This example tests task shape and traceability; it is not domain knowledge or an official case.

## Task

Write exactly two paragraphs of Introduction/Related Work prose in Chinese, followed by a numeric reference list. Compare the two supplied routes, state only a bounded gap for the supplied corpus, and align contributions with the current-work note. Produce a manuscript, one compact evidence ledger, and `result.json`. No DOI or external metadata completion is requested.

## Supplied evidence

- Source S1, full synthetic note: route A reports an improvement over its baseline under condition X; cost was not measured; evaluation under real conditions was not performed.
- Source S2, full synthetic note: route B reports faster inference under condition Y; it explicitly retains a coverage limitation.
- Current-work note C0: method M is implemented; an ablation on synthetic data is reported; no real-data evaluation is present.

The source notes provide titles but no authors, year, venue, or DOI. Those fields must remain absent rather than guessed.

## Main manuscript: two prose paragraphs

在合成条件 X 与 Y 下，路线 A 和路线 B 分别体现了不同的优化取向。路线 A 相对其基线取得改进，但所供结果限于条件 X，且未报告成本[1]；路线 B 在条件 Y 下提高了推理速度，同时保留覆盖范围限制[2]。因此，这两项工作不能被概括为已经在真实场景中同时解决性能、成本与覆盖问题。

就本例所供语料而言，可将未解决问题限定为：现有结果分别受评价条件或覆盖范围约束，尚不能据此推断真实场景中的综合表现。本文采用方法 M，并给出合成数据上的消融分析；这些证据支持对方法行为的条件化分析，不支持真实数据有效性或成本优势的主张[3]。

## References

[1] Synthetic route A note. Supplied full-text synthetic material.
[2] Synthetic route B note. Supplied full-text synthetic material.
[3] Current-work synthetic note. Supplied method and ablation material.

Local paths, section locators, and evidence IDs do not appear in the clean manuscript. They remain in the ledger.

## Compact evidence ledger

Source catalog:

| key | verified identity | access | level |
|---|---|---|---|
| S1 | Synthetic route A note | supplied note, results and limitations sections | full_text |
| S2 | Synthetic route B note | supplied note, results and limitations sections | full_text |
| C0 | Current-work synthetic note | supplied method and ablation sections | current_work |

Claim ledger:

| ID | manuscript anchor / proposition | type | locator | support | qualifier or repair |
|---|---|---|---|---|---|
| L1 | paragraph 1: A improves over baseline | external fact | S1 results | direct | condition X only |
| L2 | paragraph 1: A has no cost result | source boundary | S1 limitations | direct | do not infer high cost |
| L3 | paragraph 1: B is faster with limited coverage | external fact | S2 results and limitations | direct | condition Y only |
| G1 | paragraph 2: bounded corpus gap | gap inference | L1–L3 | inferred | supplied corpus only |
| C1 | paragraph 2: method M is used | current work | C0 method | direct | no novelty claim |
| C2 | paragraph 2: synthetic ablation is reported | current work | C0 ablation | direct | no real-data claim |

Gap chain: `L1–L3 → bounded condition/coverage limitation → M plus synthetic ablation → C1/C2`. No separate source-by-source retelling is needed.

## Result semantics

`status` is `success`: exactly two prose paragraphs, references, comparison, bounded gap, and aligned contributions were delivered. The absence of real-data evaluation is a disclosed scientific boundary, not an unmet requirement of this synthetic task.

`uncertainty` may state that bibliographic fields and real-data results were not supplied. It must not claim these are completed. `change_records` contains one concise creation record, not separate file-save or status-transition events.

If the same task explicitly required author–year citations or DOIs, the unchanged evidence would instead produce `partial`, because those explicit requirements could not be met from the supplied metadata.
