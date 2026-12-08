#!/usr/bin/env python3
"""Basic pre-commit hygiene check. This is not a complete secret scanner."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".git", ".venv", "venv", "__pycache__"}
PATTERNS = [
    (re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"), "private-key marker"),
    (re.compile(r"(?i)\b(api[_-]?key|access[_-]?token|secret|password)\s*[:=]\s*['\"][^'\"]{8,}"), "possible credential assignment"),
    (re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b"), "email address (review whether personal)"),
]

issues = []
for path in ROOT.rglob("*"):
    if not path.is_file() or any(part in SKIP for part in path.parts):
        continue
    if ".git" in path.parts:
        continue
    try:
        data = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        continue
    for number, line in enumerate(data.splitlines(), 1):
        for pattern, label in PATTERNS:
            if pattern.search(line):
                issues.append(f"{path.relative_to(ROOT)}:{number}: {label}")

if issues:
    print("Review before making the repository public:")
    print("\n".join(issues))
    sys.exit(1)

print("Basic hygiene scan passed. This does NOT guarantee the repository is free of secrets or personal data.")
