"""AGENTS.md holds the repository rules; its old status record lives in history/.

At commit aa8104f, AGENTS.md also carried a running, tranche-by-tranche
implementation-status record. That file is kept byte for byte in
history/agents-md-at-aa8104f.md, where the older contract tests now read the
identities they pin. These tests check the split itself: the history copy is
exact; AGENTS.md is the rules carried word for word from that copy plus the
navigation text written for it, paragraph by paragraph; no status record grows
back into it; its navigation names every `.docs/` document; and history/README.md
keeps its exact bytes.

To change AGENTS.md, change AGENTS_LAYOUT below in the same commit.
"""

import fnmatch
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
HISTORY_README_IDENTITY = (
    946,
    "d913f13bbbac83c4ccdc28b55df1b92070ff37abd2379420de7ec58695671fe8",
)

INTRO = """\
This file holds the standing rules for working in this repository, a summary
of what the repository owns, and pointers to where each contract lives. At
commit `aa8104f` (2026-11-04), the last before this split, it also carried a
running, tranche-by-tranche record of implementation status; that record is
kept, byte for byte, in
[`history/agents-md-at-aa8104f.md`](history/agents-md-at-aa8104f.md).
It is a historical record, not a rule source and not current status.
"""

CORE_INVARIANTS_LEAD = """\
## Core invariants

These invariants are summaries; the `.docs/` owners named under "Where each
contract lives" govern them.
"""

STATUS_RULE = """\
Keep this file to rules and navigation. Record implementation status in the
owning `.docs/` document and in
`.docs/autonomous-software-development-operating-model.md`, not here.
"""

# The VS1B paragraph's first three sentences were status; its rule sentences stay.
VS1B_STATUS_SENTENCES = (
    "VS1B now implements exact route-neutral initialization, the "
    "nine-row/eight-entry genesis family, verification, replay, and readback-only "
    "recovery. C2B3D now privately establishes the ten-row/nine-entry author-effect "
    "family and verifies its original graph plus bounded current effect/delivery "
    "heads. Its pending authority and planned delivery are not execution permission. "
)

# A status clause naming the full VS1A commit ID; full commit IDs stay in history.
VS1A_COMMIT_CLAUSE = (
    "VS1A is committed at `4ffbc5f8881339dce210a50b05200e3f8e837284`; "
)

WHERE_EACH_CONTRACT_LIVES = """\
## Where each contract lives

Each `.docs/` document states its own classification or status near its top;
read that before relying on it.

- Composition and current status:
  `.docs/autonomous-software-development-operating-model.md` (C1 operating
  model).
- Architecture overview: `.docs/architecture.md`.
- Authority split with Execution Substrate, Bridge, Maintenance Agent,
  Infrastructure Manager and Control Plane: `.docs/authority-boundaries.md`.
- Durable state: `.docs/durable-state-model.md` and
  `.docs/c2b-durable-development-state.md`. In the latter, Section 35 owns the
  program-initialization contract, Section 36 the vertical-slice narrowing,
  Section 37 the pre-I/O VS1A shared cleanup foundation, Section 38 VS1B
  route-neutral program genesis, Sections 39 and 40 the author-effect contract
  and its private implementation, Section 41 cognitive proposal and
  pre-execution selection, and Section 42 that selection's private runtime.
  `.docs/c2b2-migration-0002.md`, `.docs/c2b2-pure-durable-row-values.md`,
  `.docs/c2b2-private-readers.md` and `.docs/c2b3-program-initialization.md`
  cover the C2B2 and C2B3 slices.
- SQLite backend: `.docs/sqlite-state-backend-adr.md`,
  `.docs/sqlite-schema-v1.md`, `.docs/sqlite-bootstrap-and-migrations.md`,
  `.docs/sqlite-operations-and-recovery.md` and `.docs/sqlite-threat-model.md`.
- Writer and lease authority: `.docs/writer-session-authority.md` and
  `.docs/lease-identity-and-authorization.md`.
- Transition and global-stop persistence: `.docs/p1-1-transition-event-algebra.md`,
  `.docs/b3-transition-persistence-contract.md`, the other `.docs/b3*` and
  `.docs/b4*` documents, and `.docs/b3-tests-only-coherent-fixtures.md` for the
  tests-only fixtures.
- First-slice semantics: `.docs/c2a-first-slice-semantic-protocol-contract.md`
  and `.docs/c2a1-pure-semantic-values.md`.
- Progression and worker boundaries:
  `.docs/software-development-progression-boundary.md`,
  `.docs/worker-execution-boundary.md` and
  `.docs/operational-progression-boundary.md`.
- Remote-worker phase (RW0): `.docs/rw0-remote-worker-contact-phase-entry.md`,
  the other `.docs/rw0-*` documents, and
  `.docs/section41-post-execution-proposal-family.md`.
- Historical P1 tranche: `.docs/a2-p1-contract.md`.
- Repository naming: `.docs/repository-naming.md`.
"""

STATUS_AND_HISTORY = """\
## Status and history

Current implementation status is recorded in
`.docs/autonomous-software-development-operating-model.md` and in each owning
`.docs/` document.
[`history/agents-md-at-aa8104f.md`](history/agents-md-at-aa8104f.md)
is this file as it stood at commit `aa8104f`, with every tranche's status
entry up to the RW0 active-cancel pre-effect safety closure. The contract tests
pin its exact bytes, so it is never edited. Where it and `.docs/` differ,
`.docs/` wins.

Some `.docs/` passages and test identities written before the move still say
`AGENTS.md` when they mean those pinned bytes, for example the P11 paragraphs
of `.docs/rw0-b2-capability.md` and the P11 row of the protected-content
registry in `tests/test_rw0_b2_capability_boundaries.py`. Those documents are
byte-pinned and that registry row is pinned by the bootstrap-guard test, so
they keep the old name; read it as the history copy.
"""

# AGENTS.md, in order. ("history", first, last) carries lines first..last of the
# history copy word for word. ("history", first, last, old, new) carries that one
# paragraph with the words `old` replaced by `new`. A str is text written for
# the current file. Paragraphs are compared with whitespace collapsed, so
# re-wrapping is free; deleting, adding, moving or rewording any paragraph fails.
AGENTS_LAYOUT = (
    ("history", 1, 3),  # title and the source-of-truth rule
    INTRO,
    ("history", 5, 18),  # "## Ownership" and C1 contract language
    ("history", 27, 100),  # Bridge, targets and ownership rules
    ("history", 132, 137),  # global-stop scope
    CORE_INVARIANTS_LEAD,
    ("history", 173, 177),  # Generation-2 initialization and migration preflight
    ("history", 211, 235),  # schemas, transition algebra and writer sessions
    ("history", 563, 565),  # global-stop algebra
    ("history", 612, 644),  # "## P1 Prohibitions" and "## Change Rules"
    STATUS_RULE,
    ("history", 646, 659),  # "## Vertical-slice governing narrowing"
    ("history", 660, 668, VS1B_STATUS_SENTENCES, ""),
    ("history", 670, 844),  # "## Pre-I/O VS1A cleanup invariant"
    ("history", 845, 852, VS1A_COMMIT_CLAUSE, ""),
    ("history", 854, 886),  # rest of the VS1A section; 888-903 is status
    WHERE_EACH_CONTRACT_LIVES,
    STATUS_AND_HISTORY,
)


def _compact(text: str) -> str:
    return " ".join(text.split())


def _paragraphs(text: str) -> list[str]:
    return [_compact(part) for part in re.split(r"\n\s*\n", text) if part.strip()]


def _expected_paragraphs() -> list[str]:
    old = HISTORY.read_text(encoding="utf-8").split("\n")
    expected = []
    for entry in AGENTS_LAYOUT:
        if isinstance(entry, str):
            expected.extend(_paragraphs(entry))
            continue
        _, first, last, *edit = entry
        # Each range starts and ends on a paragraph boundary.
        assert first == 1 or old[first - 2] == "" or old[first - 1] == "", entry[:3]
        assert old[last - 1] == "" or old[last] == "", entry[:3]
        carried = _paragraphs("\n".join(old[first - 1:last]))
        if edit:
            words, replacement = edit
            assert len(carried) == 1 and carried[0].count(words) == 1, entry[:3]
            carried = [carried[0].replace(words, replacement)]
        expected.extend(carried)
    return expected


def test_history_copy_is_agents_md_at_aa8104f_byte_for_byte() -> None:
    assert not HISTORY.is_symlink()
    payload = HISTORY.read_bytes()
    assert (len(payload), hashlib.sha256(payload).hexdigest()) == HISTORY_IDENTITY


def test_agents_md_is_the_carried_rules_plus_its_navigation_text() -> None:
    assert not AGENTS.is_symlink()
    actual = _paragraphs(AGENTS.read_text(encoding="utf-8"))
    expected = _expected_paragraphs()
    for index, (have, want) in enumerate(zip(actual, expected)):
        assert have == want, f"AGENTS.md paragraph {index + 1} differs from AGENTS_LAYOUT"
    assert len(actual) == len(expected), "AGENTS.md has a different number of paragraphs"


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


def test_where_each_contract_lives_names_every_docs_document() -> None:
    text = AGENTS.read_text(encoding="utf-8")
    section = text.split("## Where each contract lives\n", 1)[1].split("\n## ", 1)[0]
    patterns = set(re.findall(r"`(\.docs/[^`]+)`", section))
    documents = sorted(
        path.relative_to(ROOT).as_posix() for path in (ROOT / ".docs").glob("*.md")
    )
    assert len(documents) >= 20
    unnamed = [
        path
        for path in documents
        if not any(fnmatch.fnmatchcase(path, pattern) for pattern in patterns)
    ]
    assert unnamed == [], "add these under 'Where each contract lives' in AGENTS.md"


def test_history_readme_names_the_copy_and_keeps_its_exact_bytes() -> None:
    assert not HISTORY_README.is_symlink()
    payload = HISTORY_README.read_bytes()
    text = payload.decode("utf-8")
    assert "](agents-md-at-aa8104f.md)" in text
    assert "88,179 bytes" in text
    assert HISTORY_IDENTITY[1] in text
    assert "so it is never edited" in text
    assert (len(payload), hashlib.sha256(payload).hexdigest()) == HISTORY_README_IDENTITY
