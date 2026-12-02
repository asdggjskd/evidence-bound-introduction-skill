#!/usr/bin/env python3
"""Artifact-aware structural audit for evidence-bound writing outputs.

This standard-library checker implements a documented JSON-Schema subset. It does
not certify scientific correctness, prose quality, citation support, or full JSON
Schema compliance.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

PATH_KEYS = {
    "path",
    "file_path",
    "artifact_path",
    "output_path",
    "manuscript_path",
    "document_path",
    "evidence_path",
    "report_path",
    "preview_path",
}
PATH_LIKE_FIELDS = {"manuscript", "document", "evidence", "report", "preview"}
FILE_SUFFIXES = {
    ".md",
    ".json",
    ".jsonl",
    ".txt",
    ".tex",
    ".bib",
    ".docx",
    ".pptx",
    ".html",
    ".csv",
    ".pdf",
    ".png",
    ".jpg",
    ".jpeg",
    ".yaml",
    ".yml",
}
SKIP_PATH_BRANCHES = {"sources", "source_catalog"}
UNSUPPORTED_SCHEMA_KEYS = {
    "$ref",
    "allOf",
    "anyOf",
    "oneOf",
    "not",
    "patternProperties",
    "dependentRequired",
    "contains",
    "if",
    "then",
    "else",
}


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8-sig") as handle:
        return json.load(handle)


def same_json(left: Any, right: Any) -> bool:
    return json.dumps(left, sort_keys=True, ensure_ascii=False) == json.dumps(
        right, sort_keys=True, ensure_ascii=False
    )


def matches_type(value: Any, expected: str) -> bool:
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    if expected == "string":
        return isinstance(value, str)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "null":
        return value is None
    return True


def validate_schema(
    schema: Any,
    value: Any,
    location: str,
    errors: list[str],
    warnings: list[str],
    warned: set[str],
) -> None:
    if not isinstance(schema, dict):
        return

    for key in sorted(UNSUPPORTED_SCHEMA_KEYS.intersection(schema)):
        marker = f"{location}:{key}"
        if marker not in warned:
            warnings.append(f"{location}: schema keyword {key} requires manual validation")
            warned.add(marker)

    if "enum" in schema and isinstance(schema["enum"], list):
        if not any(same_json(value, option) for option in schema["enum"]):
            errors.append(f"{location}: value is not in the contract enum")

    expected = schema.get("type")
    expected_types = [expected] if isinstance(expected, str) else expected
    if isinstance(expected_types, list) and expected_types:
        if not all(isinstance(item, str) for item in expected_types):
            errors.append(f"{location}: contract type must be a string or string array")
            return
        if not any(matches_type(value, item) for item in expected_types):
            errors.append(
                f"{location}: expected type {' or '.join(expected_types)}, got {type(value).__name__}"
            )
            return

    if isinstance(value, dict):
        properties = schema.get("properties", {})
        properties = properties if isinstance(properties, dict) else {}
        required = schema.get("required", [])
        if isinstance(required, list):
            for key in required:
                if isinstance(key, str) and key not in value:
                    errors.append(f"{location}: required key is missing: {key}")
        for key, child in value.items():
            if key in properties:
                validate_schema(
                    properties[key], child, f"{location}.{key}", errors, warnings, warned
                )
            elif schema.get("additionalProperties") is False:
                errors.append(f"{location}: additional property is forbidden: {key}")
            elif isinstance(schema.get("additionalProperties"), dict):
                validate_schema(
                    schema["additionalProperties"],
                    child,
                    f"{location}.{key}",
                    errors,
                    warnings,
                    warned,
                )

    if isinstance(value, list):
        if "minItems" in schema and isinstance(schema["minItems"], int):
            if len(value) < schema["minItems"]:
                errors.append(f"{location}: fewer than minItems={schema['minItems']}")
        if "maxItems" in schema and isinstance(schema["maxItems"], int):
            if len(value) > schema["maxItems"]:
                errors.append(f"{location}: more than maxItems={schema['maxItems']}")
        if isinstance(schema.get("items"), dict):
            for index, item in enumerate(value):
                validate_schema(
                    schema["items"], item, f"{location}[{index}]", errors, warnings, warned
                )

    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and isinstance(schema["minimum"], (int, float)):
            if value < schema["minimum"]:
                errors.append(f"{location}: value is below minimum={schema['minimum']}")
        if "maximum" in schema and isinstance(schema["maximum"], (int, float)):
            if value > schema["maximum"]:
                errors.append(f"{location}: value is above maximum={schema['maximum']}")

    if isinstance(value, str):
        if "minLength" in schema and isinstance(schema["minLength"], int):
            if len(value) < schema["minLength"]:
                errors.append(f"{location}: shorter than minLength={schema['minLength']}")
        if "maxLength" in schema and isinstance(schema["maxLength"], int):
            if len(value) > schema["maxLength"]:
                errors.append(f"{location}: longer than maxLength={schema['maxLength']}")


def looks_like_artifact_path(key: str, value: Any) -> bool:
    if not isinstance(value, str) or not value.strip() or "\n" in value or "\r" in value:
        return False
    candidate = value.strip()
    suffix = Path(candidate).suffix.lower()
    if key in PATH_KEYS or key.endswith("_path") or key.endswith("_file"):
        return True
    return key in PATH_LIKE_FIELDS and suffix in FILE_SUFFIXES


def collect_artifact_paths(
    value: Any, errors: list[str], branch: str = "result"
) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    if isinstance(value, dict):
        for key, child in value.items():
            child_branch = f"{branch}.{key}"
            if key in SKIP_PATH_BRANCHES:
                continue
            if looks_like_artifact_path(key, child):
                found.append((child_branch, child.strip()))
            elif isinstance(child, (dict, list)):
                found.extend(collect_artifact_paths(child, errors, child_branch))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            if isinstance(child, (dict, list)):
                found.extend(collect_artifact_paths(child, errors, f"{branch}[{index}]"))
    return found


def audit(output_dir: Path, case_path: Path | None) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    checked: list[str] = []
    warned: set[str] = set()
    result_path = output_dir / "result.json"

    try:
        result = load_json(result_path)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return {
            "schema_version": "evidence-bound-audit/v2",
            "structural_ok": False,
            "errors": [f"result.json is unreadable or invalid: {type(exc).__name__}: {exc}"],
            "warnings": [],
            "manual_review_required": True,
        }

    if not isinstance(result, dict):
        return {
            "schema_version": "evidence-bound-audit/v2",
            "structural_ok": False,
            "errors": ["result.json must contain a top-level object"],
            "warnings": [],
            "manual_review_required": True,
        }

    case: dict[str, Any] = {}
    contract: dict[str, Any] = {}
    if case_path is not None:
        try:
            loaded_case = load_json(case_path)
            if not isinstance(loaded_case, dict):
                errors.append("case JSON must contain a top-level object")
            else:
                case = loaded_case
                raw_contract = case.get("output_contract", {})
                if isinstance(raw_contract, dict):
                    contract = raw_contract
                else:
                    errors.append("output_contract must be an object when present")
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            errors.append(f"case JSON is unreadable or invalid: {type(exc).__name__}: {exc}")

    if "case_id" in case and result.get("case_id") != case.get("case_id"):
        errors.append("case_id does not match the case JSON")
    if "case_id" not in result:
        errors.append("case_id is missing from result.json")

    if contract:
        properties = contract.get("properties", {})
        if isinstance(properties, dict):
            for key in properties:
                if key not in result:
                    errors.append(f"original top-level output_contract field is missing: {key}")
        validate_schema(contract, result, "result", errors, warnings, warned)

    status = result.get("status")
    status_schema = contract.get("properties", {}).get("status", {}) if contract else {}
    status_enum = status_schema.get("enum") if isinstance(status_schema, dict) else None
    if not isinstance(status_enum, list) and status not in {"success", "partial", "failed"}:
        warnings.append("nonstandard or missing status requires manual contract review")
    if status in {"partial", "failed"}:
        explanatory_keys = ("uncertainty", "status_reason", "limitations", "error", "errors")
        if not any(result.get(key) for key in explanatory_keys):
            errors.append(f"{status} status must identify the unmet requirement or failure")

    for location, raw_path in collect_artifact_paths(result, errors):
        candidate = Path(raw_path)
        if candidate.is_absolute():
            errors.append(f"{location}: artifact path must be relative: {raw_path}")
            continue
        resolved = (output_dir / candidate).resolve()
        try:
            resolved.relative_to(output_dir.resolve())
        except ValueError:
            errors.append(f"{location}: artifact path escapes the output directory: {raw_path}")
            continue
        if not resolved.is_file():
            errors.append(f"{location}: declared artifact does not exist: {raw_path}")
            continue
        if resolved.stat().st_size == 0:
            warnings.append(f"{location}: declared artifact is empty: {raw_path}")
        checked.append(candidate.as_posix())

    if not checked:
        warnings.append("no declared file artifact was detected; inline-only output requires manual review")

    return {
        "schema_version": "evidence-bound-audit/v2",
        "structural_ok": not errors,
        "case_id": result.get("case_id"),
        "status": status,
        "checked_artifacts": sorted(set(checked)),
        "errors": errors,
        "warnings": sorted(set(warnings)),
        "manual_review_required": True,
        "scientific_correctness_certified": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--case", dest="case_path", type=Path)
    args = parser.parse_args()
    report = audit(args.output_dir, args.case_path)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["structural_ok"] else 2


if __name__ == "__main__":
    sys.exit(main())
