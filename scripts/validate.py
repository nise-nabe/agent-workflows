#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
errors = []

json_files = [
    root / "plugins/agent-workflows/.cursor-plugin/plugin.json",
    root / "plugins/agent-workflows/.devin-plugin/plugin.json",
    root / "plugins/agent-workflows/.github/plugin/plugin.json",
    root / "plugins/agent-workflows/.codex-plugin/plugin.json",
    root / ".cursor-plugin/marketplace.json",
    root / ".github/plugin/marketplace.json",
    root / ".agents/plugins/marketplace.json",
]
for path in json_files:
    try:
        json.loads(path.read_text())
    except Exception as exc:
        errors.append(f"{path.relative_to(root)}: invalid JSON: {exc}")

skills_root = root / "plugins/agent-workflows/skills"
skills = sorted(p for p in skills_root.iterdir() if p.is_dir()) if skills_root.exists() else []
if not skills:
    errors.append("no skills found")

names = set()
for skill_dir in skills:
    path = skill_dir / "SKILL.md"
    if not path.exists():
        errors.append(f"{skill_dir.name}: missing SKILL.md")
        continue
    text = path.read_text()
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        errors.append(f"{skill_dir.name}: missing frontmatter")
        continue
    frontmatter = match.group(1)
    name_match = re.search(r"^name:\s*([^\n]+)$", frontmatter, re.M)
    if not name_match:
        errors.append(f"{skill_dir.name}: missing frontmatter name")
        continue
    name = name_match.group(1).strip()
    if name != skill_dir.name:
        errors.append(f"{skill_dir.name}: frontmatter name is {name!r}")
    if name in names:
        errors.append(f"duplicate skill name {name}")
    names.add(name)
    if "description:" not in frontmatter:
        errors.append(f"{skill_dir.name}: missing frontmatter description")

for forbidden in ("armeria-intellij-plugin", "typespec-intellij-plugin", "gradle-tapi-mcp-server"):
    for path in skills_root.glob("*/SKILL.md"):
        if forbidden in path.read_text():
            errors.append(f"{path.relative_to(root)}: repository-specific reference {forbidden}")

if errors:
    for error in errors:
        print(f"error: {error}", file=sys.stderr)
    sys.exit(1)

print(f"validated {len(json_files)} JSON files and {len(skills)} skills")
