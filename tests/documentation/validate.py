#!/usr/bin/env python3
"""Validate local documentation links, code fences, Mermaid declarations, and JSON."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError, ValidationError as JsonSchemaValidationError


ROOT = Path(__file__).resolve().parents[2]
MARKDOWN_LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)")
HTML_REFERENCE = re.compile(r"""(?:src|href)\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
MERMAID_TYPES = ("flowchart ", "graph ", "sequenceDiagram", "stateDiagram-v2", "classDiagram")
MERMAID_EDGE = re.compile(r"(?:-->|<--|<-->|->>|-\.->|==>)")
SECRET_PATTERNS = (
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{30,}\b"),
    re.compile(r"\bsk-[A-Za-z0-9]{24,}\b"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
)
REQUIRED_PATHS = (
    "README.md",
    "docs/README.md",
    "docs/03-engine-domains/core/specification.md",
    "docs/03-engine-domains/inference/specification.md",
    "docs/03-engine-domains/compute/specification.md",
    "docs/03-engine-domains/runtime/specification.md",
    "docs/06-integration/aether-integration.md",
    "docs/06-integration/aarab-integration.md",
    "docs/07-security/threat-model.md",
    "schemas/README.md",
    "tests/documentation/requirements.txt",
    ".github/workflows/documentation.yml",
    "brand-assets/aion/aion-icon.png",
    ".github/ISSUE_TEMPLATE/architecture-proposal.yml",
)


class ValidationError(Exception):
    """A documentation validation failure."""


def markdown_files() -> list[Path]:
    return sorted(path for path in ROOT.rglob("*.md") if ".git" not in path.parts)


def validate_fences(path: Path, text: str) -> None:
    lines = text.splitlines()
    active: tuple[str, int, str, int] | None = None
    for line_index, line in enumerate(lines):
        line_number = line_index + 1
        match = FENCE.match(line)
        if not match:
            continue
        marker, info = match.groups()
        if active is None:
            language = info.strip().split(maxsplit=1)[0].lower() if info.strip() else ""
            active = (marker[0], len(marker), language, line_index)
            continue
        char, length, language, start_index = active
        if marker[0] == char and len(marker) >= length and not info.strip():
            if language == "mermaid":
                body = lines[start_index + 1 : line_index]
                declaration = next((entry.strip() for entry in body if entry.strip()), "")
                if not any(declaration.startswith(kind) for kind in MERMAID_TYPES):
                    raise ValidationError(f"{path.relative_to(ROOT)}:{start_index + 1}: invalid Mermaid diagram declaration")
                if len(body) < 2:
                    raise ValidationError(f"{path.relative_to(ROOT)}:{start_index + 1}: empty Mermaid diagram")
                if not any(MERMAID_EDGE.search(entry) for entry in body):
                    raise ValidationError(f"{path.relative_to(ROOT)}:{start_index + 1}: Mermaid diagram has no edge or transition")
            active = None
        elif marker[0] == char and len(marker) >= length:
            raise ValidationError(f"{path.relative_to(ROOT)}:{line_number}: closing fence has trailing text")
    if active is not None:
        raise ValidationError(f"{path.relative_to(ROOT)}: unclosed code fence")


def outside_fences(text: str) -> str:
    result: list[str] = []
    in_fence: tuple[str, int] | None = None
    for line in text.splitlines():
        match = FENCE.match(line)
        if match:
            marker, _ = match.groups()
            if in_fence is None:
                in_fence = (marker[0], len(marker))
            elif marker[0] == in_fence[0] and len(marker) >= in_fence[1]:
                in_fence = None
            result.append("")
        else:
            result.append("" if in_fence else line)
    return "\n".join(result)


def validate_link(path: Path, target: str) -> None:
    parsed = urlsplit(target)
    if parsed.scheme or target.startswith("//"):
        return
    target_path = unquote(parsed.path)
    if not target_path:
        return
    resolved = (path.parent / target_path).resolve()
    if not resolved.exists():
        raise ValidationError(f"{path.relative_to(ROOT)}: broken local link: {target}")


def validate_markdown(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    validate_fences(path, text)
    visible = outside_fences(text)
    for target in MARKDOWN_LINK.findall(visible):
        validate_link(path, target)
    for target in HTML_REFERENCE.findall(visible):
        validate_link(path, target)


def validate_schema(path: Path, schemas: dict[Path, dict]) -> None:
    schema = schemas[path]
    Draft202012Validator.check_schema(schema)
    if path.name == "workload-request.schema.json":
        example = ROOT / "examples/configurations/workload-request.json"
        Draft202012Validator(schema).validate(json.loads(example.read_text(encoding="utf-8")))


def scan_for_secrets(path: Path) -> None:
    try:
        content = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return
    for pattern in SECRET_PATTERNS:
        if pattern.search(content):
            raise ValidationError(f"{path.relative_to(ROOT)}: possible secret pattern detected")


def main() -> int:
    errors: list[str] = []
    for relative_path in REQUIRED_PATHS:
        if not (ROOT / relative_path).exists():
            errors.append(f"required repository path is missing: {relative_path}")

    for path in markdown_files():
        try:
            validate_markdown(path)
        except (OSError, UnicodeError, ValidationError) as error:
            errors.append(str(error))

    schemas: dict[Path, dict] = {}
    for path in sorted(ROOT.rglob("*.json")):
        try:
            value = json.loads(path.read_text(encoding="utf-8"))
            if path.is_relative_to(ROOT / "schemas"):
                schemas[path] = value
        except (OSError, UnicodeError, json.JSONDecodeError) as error:
            errors.append(f"{path.relative_to(ROOT)}: invalid JSON: {error}")

    for path in schemas:
        try:
            validate_schema(path, schemas)
        except (
            OSError,
            UnicodeError,
            json.JSONDecodeError,
            SchemaError,
            JsonSchemaValidationError,
        ) as error:
            errors.append(f"{path.relative_to(ROOT)}: invalid JSON Schema or example: {error}")

    for suffix in (".md", ".json", ".py", ".yml", ".yaml"):
        for path in ROOT.rglob(f"*{suffix}"):
            if ".git" not in path.parts:
                try:
                    scan_for_secrets(path)
                except (OSError, UnicodeError, ValidationError) as error:
                    errors.append(str(error))

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    json_count = len(list(ROOT.rglob("*.json")))
    print(
        f"Documentation checks passed: {len(markdown_files())} Markdown files, "
        f"{json_count} JSON files, and {len(schemas)} JSON Schemas."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
