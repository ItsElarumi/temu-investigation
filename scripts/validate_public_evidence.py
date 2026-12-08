#!/usr/bin/env python3
"""Validate public evidence-register and archive-manifest consistency."""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "evidence" / "evidence-register.csv"
MANIFEST = ROOT / "evidence" / "source-archive-manifest.csv"
LOCAL_ONLY_DIRS = (
    ROOT / "evidence/source-archive/official-notices-2026-12-08",
    ROOT / "evidence/source-archive/originals-2026-12-08",
    ROOT / "evidence/source-archive/verification-downloads-2026-12-08",
)
SHA256 = re.compile(r"^[0-9a-f]{64}$")


def read_csv(path: Path, required: set[str]) -> tuple[list[dict[str, str]], list[str]]:
    errors: list[str] = []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        headers = reader.fieldnames or []
        missing = required - set(headers)
        if missing:
            errors.append(f"{path.relative_to(ROOT)}: missing columns {sorted(missing)}")
        rows = []
        for line_number, row in enumerate(reader, start=2):
            if None in row:
                errors.append(f"{path.relative_to(ROOT)}:{line_number}: extra CSV fields")
                continue
            if any(value is None for value in row.values()):
                errors.append(f"{path.relative_to(ROOT)}:{line_number}: missing CSV fields")
                continue
            rows.append(row)
    return rows, errors


evidence, errors = read_csv(
    EVIDENCE, {"evidence_id", "original_url", "status"}
)
manifest, manifest_errors = read_csv(
    MANIFEST, {"evidence_id", "archive_status", "archive_path", "sha256"}
)
errors.extend(manifest_errors)

def check_unique(rows: list[dict[str, str]], label: str) -> set[str]:
    ids = [row["evidence_id"].strip() for row in rows]
    seen: set[str] = set()
    duplicates: set[str] = set()
    for evidence_id in ids:
        if not evidence_id:
            errors.append(f"{label}: blank evidence_id")
        elif evidence_id in seen:
            duplicates.add(evidence_id)
        seen.add(evidence_id)
    if duplicates:
        errors.append(f"{label}: duplicate IDs {sorted(duplicates)}")
    return seen

evidence_ids = check_unique(evidence, "evidence register")
manifest_ids = check_unique(manifest, "archive manifest")

if evidence_ids != manifest_ids:
    errors.append(
        "Register ID mismatch: "
        f"missing from manifest={sorted(evidence_ids - manifest_ids)}; "
        f"missing from evidence register={sorted(manifest_ids - evidence_ids)}"
    )

for row in manifest:
    if row["archive_status"].strip() == "ARCHIVED_VERIFIED":
        if not row["archive_path"].strip():
            errors.append(f"{row['evidence_id']}: ARCHIVED_VERIFIED has no archive_path")
        if not SHA256.fullmatch(row["sha256"].strip()):
            errors.append(f"{row['evidence_id']}: ARCHIVED_VERIFIED has invalid SHA-256")

for directory in LOCAL_ONLY_DIRS:
    if directory.exists() and any(path.is_file() for path in directory.rglob("*")):
        errors.append(
            f"Local-only archive directory contains tracked/public files: "
            f"{directory.relative_to(ROOT)}"
        )

if errors:
    print("PUBLIC EVIDENCE VALIDATION FAILED")
    print("\n".join(f"- {item}" for item in errors))
    sys.exit(1)

print(
    "Public evidence validation passed: "
    f"{len(evidence)} evidence records, {len(manifest)} manifest records, "
    f"{len(evidence_ids)} matching unique IDs."
)
print(
    "ARCHIVED_VERIFIED records have archive paths and 64-character SHA-256 values. "
    "Local-only archive directories are absent/empty."
)
