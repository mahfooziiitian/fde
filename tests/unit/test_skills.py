import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]


def test_skill_catalog():
    index = (ROOT / "docs/reference/agent-skills.md").read_text()
    names = set()
    for file in (ROOT / ".agents/skills").glob("*/SKILL.md"):
        prefix, front, body = file.read_text().split("---", 2)
        assert not prefix.strip()
        data = yaml.safe_load(front)
        name = data["name"]
        assert name == file.parent.name and name not in names
        names.add(name)
        assert data["description"].startswith("Use when ")
        for target in re.findall(r"\]\(([^)]+)\)", body):
            if "://" not in target:
                assert (file.parent / target.split("#")[0]).resolve().exists(), target
        assert "## Example" in body
        assert "**Prompt**" in body and "## Output" in body and "- [ ]" in body
    assert names and names == set(re.findall(r"^\| `([\w-]+)` \|", index, re.M))
