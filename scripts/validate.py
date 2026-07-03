#!/usr/bin/env python3
"""Validate 10x-pm plugin structure. Run from repo root: python3 scripts/validate.py"""
import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("pyyaml required: pip install pyyaml")
    sys.exit(2)

ROOT = Path(__file__).resolve().parent.parent
errors = []


def check(cond, msg):
    if not cond:
        errors.append(msg)


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    check(text.startswith("---"), f"{path}: missing frontmatter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        errors.append(f"{path}: malformed frontmatter")
        return None
    try:
        return yaml.safe_load(parts[1])
    except yaml.YAMLError as e:
        errors.append(f"{path}: invalid YAML — {e}")
        return None


# plugin.json
manifest_path = ROOT / ".claude-plugin" / "plugin.json"
check(manifest_path.exists(), "missing .claude-plugin/plugin.json")
if manifest_path.exists():
    manifest = json.loads(manifest_path.read_text())
    check("name" in manifest, "plugin.json: missing name")
    check(
        re.fullmatch(r"[a-z0-9-]+", manifest.get("name", "")) is not None,
        "plugin.json: name must be kebab-case",
    )

# marketplace.json (optional but must be valid if present)
mp = ROOT / ".claude-plugin" / "marketplace.json"
if mp.exists():
    json.loads(mp.read_text())

# skills
skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
check(len(skills) > 0, "no skills found")
for s in skills:
    fm = frontmatter(s)
    if fm is None:
        continue
    check("name" in fm, f"{s}: frontmatter missing name")
    check(fm.get("name") == s.parent.name, f"{s}: name ≠ directory name")
    desc = fm.get("description") or ""
    check(len(desc) >= 50, f"{s}: description too short to trigger reliably")
    check("Use when" in desc, f"{s}: description missing 'Use when' trigger phrases")
    body = s.read_text(encoding="utf-8")
    check("Quality bar" in body, f"{s}: missing a Quality bar section")

# agents
agents = sorted((ROOT / "agents").glob("*.md"))
check(len(agents) > 0, "no agents found")
for a in agents:
    fm = frontmatter(a)
    if fm is None:
        continue
    check("name" in fm, f"{a}: frontmatter missing name")
    check("description" in fm, f"{a}: frontmatter missing description")
    check("<example>" in (fm.get("description") or ""), f"{a}: description missing <example> block")

print(f"checked: {len(skills)} skills, {len(agents)} agents")
if errors:
    print("\n".join(f"FAIL {e}" for e in errors))
    sys.exit(1)
print("all checks passed")
