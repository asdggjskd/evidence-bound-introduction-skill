#!/usr/bin/env python3
"""Advisory structural audit for evidence-bound-introduction outputs.

Uses only the Python standard library. Scientific claims and citation quality require
human review; this script checks only the explicit structural conditions below.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


PLACEHOLDER = re.compile(
    r"\b(?:TODO|TBD|PLACEHOLDER|PENDING|citation\s+needed)\b|待补|待填写|待定|占位",
    re.IGNORECASE,
)
TYPE_MAP = {
    "object": dict,
    "array": list,
    "string": str,
    "boolean": bool,
    "number": (int, float),
    "integer": int,
    "null": type(None),
}


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def field_specs(contract: Any) -> dict[str, Any]:
    """Extract fields from common contract encodings without altering the contract."""
    if isinstance(contract, list):
        specs: dict[str, Any] = {}
        for item in contract:
            if isinstance(item, str):
                specs[item] = {}
            elif isinstance(item, dict):
                name = next(
                    (item[key] for key in ("name", "field", "key", "id") if isinstance(item.get(key), str)),
                    None,
                )
                if name:
                    specs[name] = item
        return specs
    if not isinstance(contract, dict):
        return {}
    for container_key in ("properties", "fields"):
        container = contract.get(container_key)
        if isinstance(container, dict):
            return {str(name): spec for name, spec in container.items()}
        if isinstance(container, list):
            return field_specs(container)
    if contract.get("type") in ("object", "array", "string", "number", "integer", "boolean", "null"):
        return {}
    metadata = {"description", "title", "version", "required", "additionalProperties", "$schema"}
    return {str(name): spec for name, spec in contract.items() if name not in metadata}


def matches_type(value: Any, declared: Any) -> bool | None:
    if isinstance(declared, list):
        outcomes = [matches_type(value, item) for item in declared]
        known = [outcome for outcome in outcomes if outcome is not None]
        return any(known) if known else None
    if not isinstance(declared, str):
        return None
    normalized = declared.lower().strip()
    aliases = {"str": "string", "int": "integer", "float": "number", "bool": "boolean", "dict": "object", "list": "array"}
    normalized = aliases.get(normalized, normalized)
    expected = TYPE_MAP.get(normalized)
    if expected is None:
        return None
    if normalized in ("number", "integer") and isinstance(value, bool):
        return False
    return isinstance(value, expected)


def audit(case: Any, result: Any, manuscript: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    if not isinstance(case, dict):
        errors.append("case JSON must be an object")
        return errors, warnings
    if not isinstance(result, dict):
        errors.append("result JSON must be an object")
        return errors, warnings

    case_id = case.get("case_id")
    if case_id is None:
        errors.append("case.json lacks case_id")
    elif result.get("case_id") != case_id:
        errors.append("result case_id does not match case.json")

    specs = field_specs(case.get("output_contract"))
    if not specs and case.get("output_contract") is not None:
        warnings.append("output_contract fields could not be inferred; inspect them manually")
    for name, spec in specs.items():
        if name not in result:
            errors.append(f"missing original output_contract field: {name}")
            continue
        declared = spec.get("type") if isinstance(spec, dict) else None
        type_check = matches_type(result[name], declared)
        if type_check is False:
            errors.append(f"field {name} does not match declared type {declared}")
        if result[name] in (None, "", [], {}):
            warnings.append(f"contract field {name} is empty; confirm this is honest and permitted")

    status = result.get("status")
    if status is None:
        warnings.append("no top-level status; confirm an equivalent contract field records it")
    elif status not in ("success", "partial", "failed"):
        errors.append("status must be one of: success, partial, failed")
    for name in ("sources", "uncertainty", "change_records"):
        if name not in result:
            warnings.append(f"no top-level {name}; confirm an equivalent contract field records it")
    if status == "success" and result.get("uncertainty"):
        warnings.append("success has nonempty uncertainty; confirm no material unresolved gap remains")
    if status == "partial" and not result.get("uncertainty"):
        warnings.append("partial result should identify its specific unresolved limits")

    if not manuscript.is_file():
        errors.append(f"manuscript not found: {manuscript}")
    else:
        try:
            text = manuscript.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"manuscript is not readable UTF-8: {exc}")
        else:
            if not text.strip():
                errors.append("manuscript is empty")
            matches = sorted({match.group(0) for match in PLACEHOLDER.finditer(text)})
            if matches:
                warnings.append("possible unfinished placeholders: " + ", ".join(matches))
    return errors, warnings


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", required=True, type=Path, help="Path to case.json")
    parser.add_argument("--result", required=True, type=Path, help="Path to result.json")
    parser.add_argument("--manuscript", required=True, type=Path, help="Path to the main editable manuscript")
    parser.add_argument("--out", required=True, type=Path, help="Path for the JSON audit report")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    report: dict[str, Any] = {
        "case": str(args.case),
        "result": str(args.result),
        "manuscript": str(args.manuscript),
        "errors": [],
        "warnings": [],
    }
    exit_code = 0
    try:
        case = load_json(args.case)
        result = load_json(args.result)
        errors, warnings = audit(case, result, args.manuscript)
        report["errors"] = errors
        report["warnings"] = warnings
        exit_code = 1 if errors else 0
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        report["errors"] = [f"audit input failure: {type(exc).__name__}: {exc}"]
        exit_code = 2
    report["error_count"] = len(report["errors"])
    report["warning_count"] = len(report["warnings"])
    report["structural_ok"] = not report["errors"]
    report["scientific_review"] = "not performed by this auditor"
    try:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except OSError as exc:
        print(f"could not write audit report: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
