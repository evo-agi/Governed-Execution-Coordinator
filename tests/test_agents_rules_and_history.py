"""AGENTS.md holds the repository rules; its old status record lives in history/.

Until commit aa8104f, AGENTS.md also carried a running, tranche-by-tranche
implementation-status record. That file is kept byte for byte in
history/agents-md-at-aa8104f.md, where the older contract tests now read the
identities they pin. These tests check the split itself: the history copy is
exact, AGENTS.md keeps the rules and points to the copy, and no status record
grows back into AGENTS.md.
"""

import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENTS = ROOT / "AGENTS.md"
HISTORY = ROOT / "history" / "agents-md-at-aa8104f.md"
HISTORY_README = ROOT / "history" / "README.md"
HISTORY_IDENTITY = (
    88179,
    "c5b2fb6482d62c1557e520181e6fe4c479af6e1903d5317fd576da900f33da38",
)
SECTIONS = (
    "## Ownership",
    "## Core invariants",
    "## P1 Prohibitions",
    "## Change Rules",
    "## Vertical-slice governing narrowing",
    "## Where each contract lives",
    "## Status and history",
)


def _compact(text: str) -> str:
    return " ".join(text.split())


def _section(text: str, heading: str, next_heading: str) -> str:
    return text.split(heading + "\n", 1)[1].split(next_heading + "\n", 1)[0]


def test_history_copy_is_agents_md_at_aa8104f_byte_for_byte() -> None:
    assert not HISTORY.is_symlink()
    payload = HISTORY.read_bytes()
    assert (len(payload), hashlib.sha256(payload).hexdigest()) == HISTORY_IDENTITY


def test_agents_md_opens_with_the_source_of_truth_rule_and_keeps_its_sections() -> None:
    text = AGENTS.read_text(encoding="utf-8")
    assert text.startswith(
        "# NWP Coordinator Agent Rules\n\n"
        "If `.docs/` exists, always treat `.docs/` as the source of truth.\n"
    )
    for heading in SECTIONS:
        assert text.count(heading + "\n") == 1, heading
    positions = [text.index(heading + "\n") for heading in SECTIONS]
    assert positions == sorted(positions)


def test_agents_md_keeps_the_p1_prohibitions_and_change_rules_word_for_word() -> None:
    agents = AGENTS.read_text(encoding="utf-8")
    history = HISTORY.read_text(encoding="utf-8")
    assert _compact(_section(agents, "## P1 Prohibitions", "## Change Rules")) == _compact(
        _section(history, "## P1 Prohibitions", "## Change Rules")
    )
    old_change_rules = _section(
        history, "## Change Rules", "## Vertical-slice governing narrowing"
    )
    new_change_rules = _compact(
        _section(agents, "## Change Rules", "## Vertical-slice governing narrowing")
    )
    assert new_change_rules.startswith(_compact(old_change_rules))
    assert new_change_rules.endswith(
        "Keep this file to rules and navigation. Record implementation status in the "
        "owning `.docs/` document and in "
        "`.docs/autonomous-software-development-operating-model.md`, not here."
    )


def test_agents_md_points_to_the_history_copy() -> None:
    text = AGENTS.read_text(encoding="utf-8")
    assert text.count("](history/agents-md-at-aa8104f.md)") == 2
    status = _compact(text.split("## Status and history\n", 1)[1])
    assert "The contract tests pin its exact bytes, so it is never edited." in status
    assert "Where it and `.docs/` differ, `.docs/` wins." in status


def test_agents_md_carries_no_status_record() -> None:
    text = AGENTS.read_text(encoding="utf-8")
    # The status record cited full commit IDs and fenced its successor
    # entries with HTML comment markers; rules and navigation need neither.
    assert re.findall(r"\b[0-9a-f]{40}\b", text) == []
    assert "<!--" not in text


def test_every_docs_file_agents_md_names_exists() -> None:
    text = AGENTS.read_text(encoding="utf-8")
    named = set(re.findall(r"`(\.docs/[^`*]+\.md)`", text))
    assert len(named) >= 20
    assert sorted(path for path in named if not (ROOT / path).is_file()) == []


def test_history_readme_names_the_copy_and_its_identity() -> None:
    text = HISTORY_README.read_text(encoding="utf-8")
    assert "](agents-md-at-aa8104f.md)" in text
    assert "88,179 bytes" in text
    assert HISTORY_IDENTITY[1] in text
    assert "so it is never edited" in text
