"""python -m pytest -q : every skill loads, every link lands, and nothing private slipped in."""
import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SKILLS = sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md"))
PAGES = [ROOT / "README.md", ROOT / "CHANGELOG.md", *[s / "SKILL.md" for s in SKILLS]]
PRIVATE = re.compile(
    r"[A-Za-z]:[\\/]+(Users|Code)\b|/mnt/[a-z]/|_workstation|local/working|\.asks\b|HANDOFF\.md|"
    r"[\w.+-]+@[\w-]+\.(com|net|org)\b|ghp_\w{20}|github_pat_|\bsk-[\w-]{20}|BEGIN [A-Z ]*PRIVATE KEY",
    re.I,
)


def read(path):
    return path.read_text(encoding="utf-8")


def private(text):
    return [m[0] for m in PRIVATE.finditer(text)]


@pytest.mark.parametrize("skill", SKILLS, ids=lambda p: p.name)
def test_skill_loads(skill):
    _, front, body = read(skill / "SKILL.md").split("---\n", 2)
    name, about = front.split("\n", 1)
    assert name == f"name: {skill.name}"
    key, text = about.split(" ", 1)
    assert key == "description:"
    if text.startswith(">-\n"):
        text = " ".join(text[3:].split())
    else:   # plain YAML on one line: these would end the text early
        assert text.count("\n") == 1 and not re.search(r": | #|^[\[{\"'&*!|>%@`]", text)
    assert 40 < len(text) <= 1024
    assert body.strip().startswith("#")


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.parent.name + "/" + p.name)
def test_links_land(page):
    for link in re.findall(r"\]\(([^)#\s]+)", read(page)):
        if "://" not in link:
            assert (page.parent / link).resolve().exists(), link


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.parent.name + "/" + p.name)
def test_nothing_private(page):
    assert private(read(page)) == []


def test_the_private_check_can_fail():
    drive = "F:" + "\\Code\\x"
    assert private(drive) and private("someone" + "@example.com") and not private("plain words")


def test_counts_and_lists_agree():
    names = {s.name for s in SKILLS}
    assert set(re.findall(r"skills/([\w-]+)/SKILL\.md", read(ROOT / "README.md"))) == names
    assert set(re.findall(r"\.\./([\w-]+)/SKILL\.md", read(ROOT / "skills/master/SKILL.md"))) == names - {"master"}
    plugin = json.loads(read(ROOT / ".claude-plugin/plugin.json"))
    market = json.loads(read(ROOT / ".claude-plugin/marketplace.json"))["plugins"][0]
    assert plugin["name"] == market["name"] and plugin["description"] == market["description"]
    for text in (read(ROOT / "README.md"), plugin["description"]):
        assert f"{len(names)} skills" in text


def test_the_u_example_runs():
    code = [b for b in re.findall(r"```python\n(.*?)```", read(ROOT / "skills/u/SKILL.md"), re.S) if "ubits_for" in b]
    assert len(code) == 1
    exec(code[0], {})
