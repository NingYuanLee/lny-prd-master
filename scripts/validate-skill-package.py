#!/usr/bin/env python3
"""Validate the lightweight LNY requirement-analysis skill package."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / "lny-prd"
REQUIRED_FILES = (
    "SKILL.md",
    "agents/openai.yaml",
    "references/analysis-guide.md",
    "references/record-format.md",
    "references/prototype.md",
    "references/legacy-migration.md",
    "scripts/install-skill.ps1",
    "kit/mui-kit.css",
    "kit/proto-page.js",
    "kit/proto-shell.css",
    "kit/proto-shell.js",
    "kit/md-icons.js",
)
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---", re.S)
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def main() -> int:
    errors: list[str] = []
    bundle_path = ROOT / "skill-bundle.json"
    try:
        bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"LNY requirement-analysis package validation failed\n- {bundle_path}: {exc}")
        return 1
    expected = {
        "schema_version": 2,
        "bundle_id": "lny-prd",
        "skills": ["lny-prd"],
        "source_dir": "lny-prd",
        "install_contract": "junction",
    }
    for key, value in expected.items():
        if bundle.get(key) != value:
            errors.append(f"skill-bundle.json: {key} must be {value!r}")
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(bundle.get("bundle_version", ""))):
        errors.append("skill-bundle.json: bundle_version must use X.Y.Z")
    for rel in REQUIRED_FILES:
        if not (SKILL_ROOT / rel).is_file():
            errors.append(f"missing required file: lny-prd/{rel}")
    if (SKILL_ROOT / "modules").exists():
        errors.append("lny-prd/modules must be removed (old heavy workflow modules)")
    skill_path = SKILL_ROOT / "SKILL.md"
    try:
        skill_text = skill_path.read_text(encoding="utf-8")
    except OSError as exc:
        errors.append(f"{skill_path}: {exc}")
        skill_text = ""
    match = FRONTMATTER_RE.match(skill_text)
    if not match:
        errors.append("lny-prd/SKILL.md: missing or malformed frontmatter")
    else:
        fields: dict[str, str] = {}
        for line in match.group(1).splitlines():
            if ":" in line and not line.startswith(" "):
                key, value = line.split(":", 1)
                fields[key.strip()] = value.strip().strip("'\"")
        if fields.get("name") != "lny-prd":
            errors.append("lny-prd/SKILL.md: frontmatter name must be lny-prd")
        if not fields.get("description"):
            errors.append("lny-prd/SKILL.md: description must be non-empty")
    for phrase in ("内容描述", "验收标准", "明确不做", "attachments/", "iteration.md", "requirement.md"):
        if phrase not in skill_text:
            errors.append(f"lny-prd/SKILL.md: missing required wording: {phrase}")
    yaml_path = SKILL_ROOT / "agents" / "openai.yaml"
    try:
        yaml_text = yaml_path.read_text(encoding="utf-8")
    except OSError:
        yaml_text = ""
    for field in ("display_name", "short_description", "default_prompt"):
        if not re.search(rf"^\s+{field}:\s*\".+\"\s*$", yaml_text, re.M):
            errors.append(f"lny-prd/agents/openai.yaml: interface.{field} must be a quoted non-empty value")
    if "$lny-prd" not in yaml_text:
        errors.append("lny-prd/agents/openai.yaml: default_prompt must mention $lny-prd")
    if "allow_implicit_invocation: true" not in yaml_text:
        errors.append("lny-prd/agents/openai.yaml: implicit invocation must be enabled")
    record_path = SKILL_ROOT / "references" / "record-format.md"
    record_text = record_path.read_text(encoding="utf-8") if record_path.is_file() else ""
    for heading in ("## 内容描述", "## 验收标准", "## 明确不做"):
        if heading not in record_text:
            errors.append(f"lny-prd/references/record-format.md: missing heading {heading}")
    for path in SKILL_ROOT.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for link in LINK_RE.finditer(text):
            raw = link.group(1).split("#", 1)[0].strip()
            if not raw or re.match(r"^(?:https?://|mailto:)", raw):
                continue
            target = (path.parent / raw).resolve()
            if not target.exists():
                errors.append(f"{path}: broken local link {raw}")
    if errors:
        print("LNY requirement-analysis package validation failed")
        for error in errors:
            print(f"- {error}")
        return 1
    print("LNY requirement-analysis package validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
