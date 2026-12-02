# Runtime, dependencies, exceptions, and audit usage

Skill version 2.0.0.

## Invocation

Invoke this Skill for drafting, revising, translating, formatting, or citation-auditing an Introduction or Related Work section. Compound requests may combine modes. The explicit task and output schema determine the deliverable; a full prose draft is not the default for every case.

Do not trigger for standalone Methods/Results writing, unrelated copyediting, or a request with no academic Introduction/Related Work component.

## Standard harness layout

When present:

- read `/input/case.json`, `/input/task.md`, and referenced source files;
- use `/app/work` for intermediate notes;
- write the main artifact, requested evidence/ledger artifacts, and `result.json` under `/app/output`.

The installed Skill is normally `/skills/weekly-skill`, but no workflow depends on that absolute path. Use paths relative to the Skill directory for references and the optional auditor.

## Dependencies

No package installation, network access, external search, or mandatory script pipeline is required. The workflow depends on the agent reading the task and actual sources, then producing and reconciling the requested artifacts.

Use an available PDF/Markdown/Office parser when necessary. If one parser fails, an available alternative may be tried once. Record inaccessible pages, abstract-only evidence, missing metadata, and unavailable optional previews. Do not spend the writing budget on dependency installation when a readable supplied representation exists.

`scripts/audit.py` uses only the Python standard library. Run it with UTF-8 mode when the host locale is uncertain.

## Saving and runtime allocation

1. Parse the contract and mode once.
2. Inventory needed sources once and save a compact claim ledger.
3. Save a usable main artifact and contract-shaped `result.json` before deep polishing.
4. Produce one complete draft or authorized revision.
5. Run one bidirectional reconciliation and targeted repairs.
6. Run the structural audit and a standalone artifact read; reserve the final portion of the available runtime for these checks and final saving.

Do not repeatedly regenerate the manuscript and evidence package. Do not let external searching, metadata enrichment, or optional preview generation displace a saved usable result.

## Result and artifact exceptions

Preserve `case_id` and every original top-level `output_contract` field and type. Recursively honor implemented nested requirements, item types, and enums. The general provenance fields may be stored only where the schema permits them; if a strict schema forbids them, put scientific traceability in a permitted evidence artifact and record the conflict rather than inventing aliases.

Artifact paths must resolve to real files. Structured-only tasks need no fictitious `introduction_related_work.md`. Inline manuscript strings must remain inline when the schema requires content rather than a path.

Status is requirement-based:

- non-blocking scientific/source limitations can coexist with `success`;
- an unmet explicit requirement with a usable main artifact requires `partial`;
- no usable main artifact requires `failed`.

A partial or failed result still identifies the actual problem. Never fabricate a source, citation, completed edit, rendered preview, or experimental result to obtain a success state.

## Structural audit

From the Skill directory:

```bash
PYTHONUTF8=1 python scripts/audit.py /path/to/output --case /path/to/case.json
```

Windows PowerShell equivalent:

```powershell
$env:PYTHONUTF8 = '1'
python scripts/audit.py 'C:\path\to\output' --case 'C:\path\to\case.json'
```

The output directory must contain `result.json`. `--case` is recommended because it enables case identity and schema checks.

The auditor checks the implemented JSON-Schema subset: common primitive/container types, object properties and required keys, array items, enums, numeric/string bounds, `additionalProperties: false`, original top-level contract-field retention, result status, resolvable declared artifact paths, and basic status/uncertainty consistency. It does not require a default manuscript for structured-only outputs.

It may warn about unsupported schema constructs or ambiguous artifact declarations; those require manual inspection. It does **not** certify scientific correctness, prose quality, exact paragraph count, citation support, reference metadata, bilingual semantic equivalence, or full JSON Schema compliance.

## Scientific acceptance checks

After the structural audit, manually inspect:

- exact task mode, edit permissions, language, length, and section/paragraph constraints;
- clean standalone prose without evidence IDs, local locators, workflow commentary, or unnecessary repetition;
- grouped comparison and bounded gap/contribution logic where requested;
- every changed or delivered claim against its exact source;
- citation/reference resolution in both directions;
- bilingual claim, number, qualifier, and citation alignment where applicable;
- schema fields and artifact paths not covered by the auditor.

A failed structural check requires repair or an honest partial result. A passed structural check is only a release prerequisite, not proof of scientific validity.

## Validation and examples

`examples/minimal-synthetic.md` demonstrates the compact ledger, clean citation presentation, and requirement-based status. `examples/synthetic-ab.md` illustrates the v2 behavioral contrast on explicitly synthetic text. Neither contains official case material or predicts official scores.
