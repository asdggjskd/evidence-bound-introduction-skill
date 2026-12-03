#!/usr/bin/env python3
"""Deterministic citation/reference diagnostics for numeric and BibTeX styles.

This tool checks mechanical key resolution and optional metadata records. It does
not verify proposition-level scientific support or reliably parse author-year
citations. Manual evidence review remains mandatory.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

NUMERIC_REFERENCE_PATTERNS = (
    re.compile(r"^\s*\[(\d+)\]\s+", re.MULTILINE),
    re.compile(r"^\s*(\d+)[.)]\s+", re.MULTILINE),
)
NUMERIC_CITATION = re.compile(r"(?<!!)\[(\d+(?:\s*(?:,|–|—|-)\s*\d+)*)\](?!\()")
BIB_CITATION = re.compile(
    r"\\cite[A-Za-z]*\*?(?:\s*\[[^\]]*\]){0,2}\s*\{([^}]*)\}"
)
BIB_REFERENCE = re.compile(r"@\w+\s*\{\s*([^,\s]+)\s*,")
AUTHOR_YEAR = re.compile(r"[（(][^()（）\n]*(?:19|20)\d{2}[a-z]?[^()（）\n]*[）)]")
CODE_FENCE = re.compile(r"```.*?```", re.DOTALL)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def expand_numeric_group(group: str) -> tuple[set[int], list[str]]:
    values: set[int] = set()
    errors: list[str] = []
    for raw_part in group.split(","):
        part = raw_part.strip()
        range_match = re.fullmatch(r"(\d+)\s*[–—-]\s*(\d+)", part)
        if range_match:
            start, end = (int(item) for item in range_match.groups())
            if start > end or end - start > 200:
                errors.append(f"invalid or implausible numeric citation range: {part}")
            else:
                values.update(range(start, end + 1))
        elif part.isdigit():
            values.add(int(part))
        elif part:
            errors.append(f"unparsed numeric citation component: {part}")
    return values, errors


def numeric_items(text: str) -> tuple[set[int], set[int], list[str]]:
    reference_spans: list[tuple[int, int]] = []
    references: set[int] = set()
    for pattern in NUMERIC_REFERENCE_PATTERNS:
        for match in pattern.finditer(text):
            references.add(int(match.group(1)))
            reference_spans.append(match.span())
    citations: set[int] = set()
    errors: list[str] = []
    for match in NUMERIC_CITATION.finditer(text):
        if any(start <= match.start() < end for start, end in reference_spans):
            continue
        values, parse_errors = expand_numeric_group(match.group(1))
        citations.update(values)
        errors.extend(parse_errors)
    return citations, references, errors


def bibtex_items(text: str) -> tuple[set[str], set[str]]:
    citations = {
        key.strip()
        for match in BIB_CITATION.finditer(text)
        for key in match.group(1).split(",")
        if key.strip()
    }
    references = {match.group(1).strip() for match in BIB_REFERENCE.finditer(text)}
    return citations, references


def load_metadata(path: Path | None) -> tuple[list[dict[str, Any]], list[str]]:
    if path is None:
        return [], []
    try:
        data = json.loads(read_text(path))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return [], [f"reference metadata is unreadable: {type(exc).__name__}: {exc}"]
    if isinstance(data, dict) and isinstance(data.get("references"), list):
        data = data["references"]
    elif isinstance(data, dict):
        converted = []
        for key, record in data.items():
            if isinstance(record, dict):
                converted.append({"key": key, **record})
        data = converted
    if not isinstance(data, list) or not all(isinstance(item, dict) for item in data):
        return [], ["reference metadata must be an array of objects or an object mapping"]
    return data, []


def metadata_diagnostics(
    records: list[dict[str, Any]], require_doi: bool
) -> tuple[set[str], list[str], list[str], list[str]]:
    keys: set[str] = set()
    errors: list[str] = []
    warnings: list[str] = []
    duplicate_keys: set[str] = set()
    identities: dict[str, str] = {}
    required_fields = ("title", "authors", "year", "venue")
    for index, record in enumerate(records):
        key = str(record.get("key", record.get("citation_key", ""))).strip()
        label = key or f"record[{index}]"
        if not key:
            errors.append(f"metadata record {index} has no citation key")
        elif key in keys:
            duplicate_keys.add(key)
        else:
            keys.add(key)
        for field in required_fields:
            value = record.get(field)
            if value is None or value == "" or value == []:
                errors.append(f"metadata {label}: required field is missing: {field}")
        authors = record.get("authors")
        if authors is not None and not isinstance(authors, (str, list)):
            errors.append(f"metadata {label}: authors must be a string or array")
        if isinstance(authors, list) and not all(isinstance(item, str) for item in authors):
            errors.append(f"metadata {label}: every author must be a string")
        year = record.get("year")
        if year is not None and not re.fullmatch(r"(?:19|20)\d{2}[a-z]?", str(year)):
            errors.append(f"metadata {label}: year is not a verified four-year form")
        if require_doi and not str(record.get("doi", "")).strip():
            errors.append(f"metadata {label}: DOI is required but missing")
        title = str(record.get("title", "")).strip().casefold()
        year_text = str(year or "")
        if title and year_text:
            identity = f"{title}|{year_text}"
            if identity in identities and identities[identity] != key:
                warnings.append(
                    f"possible duplicate work in metadata keys {identities[identity]} and {key}"
                )
            else:
                identities[identity] = key
    return keys, errors, warnings, sorted(duplicate_keys)


def audit(
    manuscript: Path,
    evidence: Path | None,
    metadata_path: Path | None,
    allow_uncited: bool,
    require_doi: bool,
) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    try:
        text = CODE_FENCE.sub("", read_text(manuscript))
    except (OSError, UnicodeError) as exc:
        return {
            "schema_version": "citation-audit/v1",
            "structural_ok": False,
            "errors": [f"manuscript is unreadable: {type(exc).__name__}: {exc}"],
            "warnings": [],
            "manual_review_required": True,
            "scientific_support_certified": False,
        }

    numeric_citations, numeric_references, numeric_errors = numeric_items(text)
    errors.extend(numeric_errors)
    bib_citations, bib_references = bibtex_items(text)
    records, metadata_load_errors = load_metadata(metadata_path)
    errors.extend(metadata_load_errors)
    metadata_keys, metadata_errors, metadata_warnings, duplicate_keys = metadata_diagnostics(
        records, require_doi
    )
    errors.extend(metadata_errors)
    errors.extend(f"duplicate metadata key: {key}" for key in duplicate_keys)
    warnings.extend(metadata_warnings)

    evidence_text = ""
    if evidence is not None:
        try:
            evidence_text = read_text(evidence)
        except (OSError, UnicodeError) as exc:
            errors.append(f"evidence file is unreadable: {type(exc).__name__}: {exc}")

    numeric_metadata_keys = {int(key) for key in metadata_keys if key.isdigit()}
    reference_keys = numeric_references | numeric_metadata_keys
    unresolved_numeric = sorted(numeric_citations - reference_keys)
    orphan_numeric = sorted(numeric_references - numeric_citations)
    unresolved_bib = sorted(bib_citations - bib_references - metadata_keys)
    orphan_bib = sorted(bib_references - bib_citations)

    for key in unresolved_numeric:
        errors.append(f"numeric citation [{key}] has no reference or metadata record")
    for key in unresolved_bib:
        errors.append(f"BibTeX citation {key} has no reference or metadata record")
    if not allow_uncited:
        for key in orphan_numeric:
            errors.append(f"numeric reference [{key}] is not cited")
        for key in orphan_bib:
            errors.append(f"BibTeX reference {key} is not cited")
    elif orphan_numeric or orphan_bib:
        warnings.append("uncited references were explicitly allowed and retained")

    numeric_evidence_missing: list[int] = []
    bib_evidence_missing: list[str] = []
    if evidence is not None and evidence_text:
        numeric_evidence_missing = sorted(
            key for key in numeric_citations if not re.search(rf"\[{key}\]", evidence_text)
        )
        bib_evidence_missing = sorted(
            key
            for key in bib_citations
            if not re.search(rf"(?<![\w]){re.escape(key)}(?![\w])", evidence_text)
        )
        for key in numeric_evidence_missing:
            errors.append(f"numeric citation [{key}] has no citation-key mapping in evidence")
        for key in bib_evidence_missing:
            errors.append(f"BibTeX citation {key} has no citation-key mapping in evidence")

    if not numeric_citations and not bib_citations:
        if AUTHOR_YEAR.search(text):
            warnings.append("author-year citations require manual author/year and support reconciliation")
        else:
            warnings.append("no supported numeric or BibTeX citations detected; manual review required")
    if numeric_citations and not numeric_references and not metadata_records_note(metadata_path):
        warnings.append("numeric references may be supplied outside the manuscript; no metadata file was provided")
    if bib_citations and not bib_references and metadata_path is None:
        warnings.append("BibTeX reference entries may be in a separate .bib file; no metadata file was provided")

    return {
        "schema_version": "citation-audit/v1",
        "structural_ok": not errors,
        "numeric": {
            "citations": sorted(numeric_citations),
            "references": sorted(numeric_references),
            "unresolved": unresolved_numeric,
            "orphan": orphan_numeric,
            "evidence_mapping_missing": numeric_evidence_missing,
        },
        "bibtex": {
            "citations": sorted(bib_citations),
            "references": sorted(bib_references),
            "unresolved": unresolved_bib,
            "orphan": orphan_bib,
            "evidence_mapping_missing": bib_evidence_missing,
        },
        "metadata": {
            "records": len(records),
            "keys": sorted(metadata_keys),
            "require_doi": require_doi,
        },
        "allow_uncited": allow_uncited,
        "errors": errors,
        "warnings": warnings,
        "manual_review_required": True,
        "scientific_support_certified": False,
    }


def metadata_records_note(path: Path | None) -> bool:
    return path is not None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manuscript", type=Path)
    parser.add_argument("--evidence", type=Path)
    parser.add_argument("--reference-metadata", type=Path)
    parser.add_argument("--allow-uncited", action="store_true")
    parser.add_argument("--require-doi", action="store_true")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    report = audit(
        args.manuscript,
        args.evidence,
        args.reference_metadata,
        args.allow_uncited,
        args.require_doi,
    )
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered, encoding="utf-8", newline="\n")
    print(rendered, end="")
    return 0 if report["structural_ok"] else 2


if __name__ == "__main__":
    sys.exit(main())
