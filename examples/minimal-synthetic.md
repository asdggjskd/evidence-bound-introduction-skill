# 最小调用示例（全部为合成材料）

本示例仅说明接口与完整流程。以下论文、作者、结果和文件均为虚构，不是正式案例、
真实科研结论或可引用文献。

## 1. 合成输入

`task.md`：

```text
依据 /input 中的两份相关研究和当前研究底稿，撰写中文引言与相关工作。
须包含研究背景、按方法路线组织的比较、研究空白和贡献，保留具体来源定位。
输出可编辑 Markdown、证据映射和 result.json。
```

`case.json`：

```json
{
  "case_id": "syn-intro-001",
  "output_contract": {
    "type": "object",
    "required": ["manuscript", "sources", "status"],
    "properties": {
      "manuscript": {"type": "string"},
      "sources": {"type": "array"},
      "status": {"type": "string"}
    }
  }
}
```

`syn_route_a.txt`：

```text
[SYN1] A. Example、B. Sample，2023，《Route A Study》，Synthetic Journal。
第 2 节：在合成条件 X 下，路线 A 使用机制 M1；与合成基线 B0 相比，指标 Q 提高 2 个单位。
第 5 节：作者指出该结果仅在条件 X 下验证，尚未评价条件 Y。
```

`syn_route_b.txt`：

```text
[SYN2] C. Example，2024，《Route B Study》，Synthetic Proceedings。
第 3 节：路线 B 使用机制 M2，并在条件 X 与 Y 下采用数据集 D1 评价。
第 4 节：在条件 Y 下观察到指标 Q 的改善；第 6 节指出计算成本高于路线 A。
```

`current_study.txt`：

```text
当前研究构建方法 M3，联合使用 M1 与 M2。表 1 在合成数据集 D2 上比较 M3 与 B0，
报告指标 Q 提高 1 个单位；尚未评价计算成本，也未在真实数据上验证。
```

## 2. 调用方式

```text
Use the evidence-bound-introduction Skill to complete /input/task.md. Read the actual
case and source files, save the manuscript and evidence mapping under /app/output, and
preserve the original output_contract in /app/output/result.json.
```

不需要安装依赖或运行固定脚本。主稿和合同形状的 `result.json` 应先保存，再执行证据与
格式核对；可按需运行 `scripts/audit.py`。

## 3. 示意主产物（合成）

`introduction_related_work.md`：

```markdown
## 引言与相关工作

现有合成材料围绕条件 X 与 Y 下的指标 Q 展开。路线 A 通过机制 M1 改善条件 X 下的
指标 Q，但其作者仅报告了该条件下的验证，并明确指出条件 Y 尚未评价[SYN1]。这一结果
说明机制 M1 在限定条件下有效，但不能据此推断其跨条件适用性。

路线 B 采用机制 M2，并在条件 X 与 Y 上使用数据集 D1 进行评价，其中条件 Y 下的指标 Q
亦有改善；与此同时，作者报告其计算成本高于路线 A[SYN2]。因此，两条路线在所供材料中
呈现出适用范围与计算成本之间的不同取舍，而非简单的优劣关系。

综合上述两项研究，在各自评价设定下同时利用 M1 与 M2 的效果仍缺乏证据。本文据此构建
联合方法 M3；合成数据集 D2 上，M3 相对基线 B0 的指标 Q 提高 1 个单位。该结果仅支持
M3 在 D2 与当前比较设定下有效，尚不能说明其计算成本或在真实数据上的表现。
```

## 4. 示意证据映射（合成）

`evidence.md`：

```markdown
| citation_key | metadata | locator | route/finding | supports |
|---|---|---|---|---|
| SYN1 | A. Example、B. Sample（2023），Route A Study，Synthetic Journal | syn_route_a.txt，第 2、5 节 | 路线 A；条件 X 下 Q 提高 2 个单位；作者声明未评价 Y | 第 1 段全部事实性论断 |
| SYN2 | C. Example（2024），Route B Study，Synthetic Proceedings | syn_route_b.txt，第 3、4、6 节 | 路线 B；X/Y 下评价；Y 下 Q 改善；成本高于 A | 第 2 段全部事实性论断 |

分组依据：机制路线 M1 与 M2；共同比较维度为评价条件和计算成本。
空白推导：SYN1 的未评价条件与 SYN2 的跨条件评价、成本限制共同界定了证据边界；“联合
M1 与 M2 的效果仍缺乏证据”仅限所供两项研究，不构成“从未有人研究”的断言。
贡献对照：M3 的构建对应 current_study.txt 的方法底稿；Q 提高 1 个单位对应表 1；
未评价成本与真实数据，因此不作相关贡献声明。
```

## 5. 示意结构化结果（合成）

`result.json`：

```json
{
  "case_id": "syn-intro-001",
  "manuscript": "introduction_related_work.md",
  "sources": [
    {"citation_key": "SYN1", "file": "syn_route_a.txt", "locator": "第 2、5 节"},
    {"citation_key": "SYN2", "file": "syn_route_b.txt", "locator": "第 3、4、6 节"},
    {"citation_key": "CURRENT", "file": "current_study.txt", "locator": "方法底稿、表 1"}
  ],
  "status": "success",
  "uncertainty": [
    "计算成本与真实数据表现未由当前材料评价，因此未形成相应贡献论断。"
  ],
  "change_records": [
    {"type": "draft", "summary": "按 M1/M2 路线组织比较，并将空白限定于所供材料。"}
  ],
  "evidence": "evidence.md"
}
```

该示例中的 `success` 仅表示合成合同的必需产物齐备且已知边界已披露，不表示真实论文的
文献覆盖或科学结论已经得到外部验证。若任务要求对计算成本作出结论，则现有材料不足，
状态应改为 `partial`，并明确所需补充证据。
