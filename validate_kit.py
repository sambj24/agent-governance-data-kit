#!/usr/bin/env python3
"""Validate agent governance data kit files. Stdlib only.

Checks example CSV and JSON files against the kit schemas at a light
level: required fields present, taxonomy IDs exist, dates parse,
booleans parse. Exit 0 clean, 1 errors found, 2 usage error.
"""
import csv
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent

TAXONOMY_FIELDS = {
    "agent_type": "agent-types",
    "autonomy_level": "autonomy-levels",
    "classification": "data-classifications",
    "data_classification": "data-classifications",
    "human_gate_type": "human-gate-types",
    "evidence_type": "evidence-types",
    "severity": "finding-severity",
    "family": "control-families",
}
TOOL_TIER_FILE = "tool-risk-tiers"
DATE_HINTS = ("date", "last_recertified", "kill_switch_tested")
BOOL_VALUES = {"true", "false", "yes", "no", "1", "0", ""}


def load_taxonomy_ids(root):
    ids = {}
    tax_dir = root / "taxonomy"
    if not tax_dir.is_dir():
        return ids
    for path in sorted(tax_dir.glob("*.json")):
        if path.name == "index.json":
            continue
        data = json.loads(path.read_text())
        ids[data["taxonomy"]] = {t["id"] for t in data["terms"]}
    return ids


def load_schemas(root):
    schemas = {}
    for path in sorted((root / "schemas").glob("*.schema.json")):
        data = json.loads(path.read_text())
        schemas[data["title"]] = data
    return schemas


def check_value(field, value, taxonomy_ids, errors, where):
    if value is None:
        return
    text = str(value).strip()
    if field in TAXONOMY_FIELDS and text:
        valid = taxonomy_ids.get(TAXONOMY_FIELDS[field], set())
        if text not in valid:
            errors.append(f"{where}: {field}={text} not in {TAXONOMY_FIELDS[field]}")
    if field == "risk_tier" and text.startswith("TRT-"):
        if text not in taxonomy_ids.get(TOOL_TIER_FILE, set()):
            errors.append(f"{where}: risk_tier={text} not in {TOOL_TIER_FILE}")
    if any(h in field for h in DATE_HINTS) and text:
        try:
            date.fromisoformat(text)
        except ValueError:
            errors.append(f"{where}: {field}={text} is not YYYY-MM-DD")
    if field.endswith("_enabled") or field in ("baa_signed", "logging_enabled"):
        if text.lower() not in BOOL_VALUES:
            errors.append(f"{where}: {field}={text} is not a boolean")


def validate_csv(path, schemas, taxonomy_ids, errors):
    entity = {
        "agent-inventory": "agent",
        "tool-inventory": "tool",
        "data-elements": "data-element",
        "evidence-register": "evidence",
        "findings": "finding",
        "risk-acceptances": "risk-acceptance",
        "stakeholder-map": "stakeholder",
    }.get(path.stem)
    with open(path, newline="") as fh:
        rows = list(csv.DictReader(fh))
    schema = schemas.get(entity) if entity else None
    for i, row in enumerate(rows, start=2):
        where = f"{path.name} row {i}"
        if schema:
            for req in schema.get("required", []):
                if req in row and not str(row.get(req) or "").strip():
                    # Owner gaps are real findings in examples; flag as error
                    # only when the column exists and is empty for ID fields.
                    if req.endswith("_id"):
                        errors.append(f"{where}: required {req} is empty")
        for field, value in row.items():
            if field:
                check_value(field, value, taxonomy_ids, errors, where)
    return len(rows)


def validate_json(path, schemas, taxonomy_ids, errors):
    data = json.loads(path.read_text())
    entity = path.stem
    schema = schemas.get(entity)
    if schema and isinstance(data, dict):
        for req in schema.get("required", []):
            if req not in data or data[req] in ("", None):
                errors.append(f"{path.name}: required {req} missing")
    if isinstance(data, dict):
        for field, value in data.items():
            check_value(field, value, taxonomy_ids, errors, path.name)
    return 1


def validate(target, root=ROOT):
    taxonomy_ids = load_taxonomy_ids(root)
    schemas = load_schemas(root)
    errors = []
    files = 0
    rows = 0
    target = Path(target)
    paths = sorted(target.rglob("*")) if target.is_dir() else [target]
    for path in paths:
        if path.suffix == ".csv":
            rows += validate_csv(path, schemas, taxonomy_ids, errors)
            files += 1
        elif path.suffix == ".json":
            rows += validate_json(path, schemas, taxonomy_ids, errors)
            files += 1
    return files, rows, errors


def main(argv):
    if len(argv) != 2:
        print("usage: validate_kit.py <file-or-directory>", file=sys.stderr)
        return 2
    target = Path(argv[1])
    if not target.exists():
        print(f"not found: {target}", file=sys.stderr)
        return 2
    files, rows, errors = validate(target)
    for e in errors:
        print(f"ERROR {e}")
    print(f"checked {files} files, {rows} records, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
