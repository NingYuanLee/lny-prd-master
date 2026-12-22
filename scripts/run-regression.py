#!/usr/bin/env python3
"""Product-agnostic regression checks for the lightweight requirement-analysis skill."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "lny-prd"


def require(path: Path, phrases: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    for phrase in phrases:
        if phrase not in text:
            raise SystemExit(f"{path.relative_to(ROOT)} missing: {phrase}")


def main() -> int:
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "validate-skill-package.py")], cwd=ROOT
    )
    if result.returncode:
        return result.returncode
    require(
        SKILL / "SKILL.md",
        ["先聊清楚", "删掉测试", "主语测试", "不限定类型", "requirement.md", "attachments/", "spec"],
    )
    skill_text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    for retired in ("main_spec.md", "ui_manifest.md", "api_spec.md", "feature_spec.md", "Q-S", "Q-P"):
        if retired in skill_text:
            raise SystemExit(f"SKILL.md still mentions retired workflow: {retired}")
    require(
        SKILL / "references" / "record-format.md",
        ["## 内容描述", "## 验收标准", "## 明确不做", "attachments/", "不要求归类"],
    )
    require(
        SKILL / "references" / "legacy-migration.md",
        ["main_spec.md", "legacy-prd/", "只读参考"],
    )
    require(SKILL / "references" / "prototype.md", ["kit/", "演示质量", "attachments/"])
    for name in ("mui-kit.css", "proto-page.js", "proto-shell.css", "proto-shell.js", "md-icons.js"):
        path = SKILL / "kit" / name
        if not path.is_file() or path.stat().st_size < 1000:
            raise SystemExit(f"kit asset missing or empty: {name}")
    print("LNY requirement-analysis skill regression passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
