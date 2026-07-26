"""Test the ``tools.core.ledger`` module."""

from __future__ import annotations

import pathlib

import pytest

from tools.core.ledger import generate_ledger, scan_claims, write_ledger

from .._helpers import write_claim

__all__ = [
    'test_empty_corpus_yields_a_valid_empty_ledger',
    'test_ledger_rows_render_claims_sorted_by_id',
    'test_generation_preserves_existing_frontmatter',
    'test_scan_prunes_evidence_and_library_subtrees',
    'test_scan_aggregates_every_frontmatter_problem',
]


def test_empty_corpus_yields_a_valid_empty_ledger(tmp_path: pathlib.Path) -> None:
    """Test that a claimless math tree generates a header-only ledger."""
    # write the ledger over an empty corpus
    math_root = tmp_path / 'math'
    math_root.mkdir()
    changed = write_ledger(math_root)
    assert changed is True
    # the file carries frontmatter, the heading, and an empty table
    content = (math_root / 'lemmas.md').read_text(encoding='utf-8')
    assert content.startswith('---\nname: lemmas\n')
    assert '| id | statement | area | status | tier | lean | link |' in content
    assert '| L' not in content
    # regeneration converges: a second write is a no-op
    assert write_ledger(math_root) is False


def test_ledger_rows_render_claims_sorted_by_id(tmp_path: pathlib.Path) -> None:
    """Test that claims render one row each, sorted by id, cells escaped."""
    # build a corpus across areas, doors, and tricky statements
    math_root = tmp_path / 'math'
    write_claim(
        math_root,
        'g0_cycles',
        3,
        'no_small_cycles',
        statement='No cycle has |min| below the verified bound.',
        status='proved',
        tier=2,
        lean='Collatz.L3.claim',
    )
    write_claim(
        math_root,
        'wall',
        1,
        'charter_reaches_one',
        statement='Line one.\nLine two.',
    )
    door_claim = math_root / 'g0_cycles' / 'L3_no_small_cycles' / 'doors'
    write_claim(door_claim, 'algebraic', 8, 'door_product', status='refuted', tier=0)
    # generate and split out the table rows
    content = generate_ledger(math_root)
    rows = [line for line in content.split('\n') if line.startswith('| L')]
    row_count = len(rows)
    assert row_count == 3
    # rows sort by id regardless of filesystem order
    assert rows[0].startswith('| L1 |')
    assert rows[1].startswith('| L3 |')
    assert rows[2].startswith('| L8 |')
    # multi-line statements fold and pipes escape
    assert '| Line one. Line two. |' in rows[0]
    assert 'No cycle has \\|min\\| below the verified bound.' in rows[1]
    # tier and lean render (empty while open, backticked when present)
    assert '| wall | open |  |  |' in rows[0]
    assert '| g0_cycles | proved | 2 | `Collatz.L3.claim` |' in rows[1]
    # links point at each claim's index, doors included
    assert '[L1_charter_reaches_one](wall/L1_charter_reaches_one/_index.md)' in rows[0]
    assert 'doors/algebraic/L8_door_product/_index.md' in rows[2]


def test_generation_preserves_existing_frontmatter(tmp_path: pathlib.Path) -> None:
    """Test that regeneration keeps a swept ledger's frontmatter byte-for-byte.

    The wiki sweep owns the ledger's ``created:``/``updated:`` stamps;
    regeneration rewriting them would make the
    regenerate-and-diff-empty gate flap.
    """
    # write a ledger, then let a "sweep" stamp its frontmatter
    math_root = tmp_path / 'math'
    write_claim(math_root, 'wall', 1, 'first')
    write_ledger(math_root)
    ledger = math_root / 'lemmas.md'
    stamped = ledger.read_text(encoding='utf-8').replace(
        'sources: []\n',
        'sources: []\ncreated: 2026-01-01T00:00:00Z\nupdated: 2026-01-01T00:00:00Z\n',
    )
    ledger.write_text(stamped, encoding='utf-8')
    # regeneration is now a no-op that keeps the stamps
    assert write_ledger(math_root) is False
    content = ledger.read_text(encoding='utf-8')
    assert 'created: 2026-01-01T00:00:00Z' in content
    # a corpus change rewrites the body but still keeps the stamps
    write_claim(math_root, 'wall', 2, 'second')
    assert write_ledger(math_root) is True
    content = ledger.read_text(encoding='utf-8')
    assert 'created: 2026-01-01T00:00:00Z' in content
    assert '| L2 |' in content


def test_scan_prunes_evidence_and_library_subtrees(tmp_path: pathlib.Path) -> None:
    """Test that claim-shaped folders under ``evidence/`` and ``library/`` are ignored."""
    # build one real claim with decoys in pruned subtrees
    math_root = tmp_path / 'math'
    claim = write_claim(math_root, 'wall', 1, 'real')
    write_claim(claim / 'evidence' / 'util', 'fixtures', 99, 'decoy')
    write_claim(math_root, 'library', 98, 'catalog_decoy')
    # only the real claim scans
    claims = scan_claims(math_root)
    ids = [claim.id for claim in claims]
    assert ids == [1]


def test_scan_aggregates_every_frontmatter_problem(tmp_path: pathlib.Path) -> None:
    """Test that one scan reports all malformed claims in a single failure."""
    # build a corpus where every claim is broken differently
    math_root = tmp_path / 'math'
    write_claim(math_root, 'wall', 1, 'good')
    write_claim(math_root, 'wall', 2, 'bad_status', status='conjectured')
    write_claim(math_root, 'wall', 3, 'open_with_tier', tier=1)
    write_claim(math_root, 'wall', 4, 'tier2_no_lean', status='proved', tier=2)
    write_claim(math_root, 'wall', 5, 'mismatch', folder_id=6)
    write_claim(math_root, 'g0_cycles', 1, 'duplicate')
    empty = math_root / 'wall' / 'L7_missing_statement'
    empty.mkdir(parents=True)
    (empty / '_index.md').write_text(
        '---\nid: L7\nstatus: open\n---\n', encoding='utf-8'
    )
    # the scan raises once, naming every problem
    with pytest.raises(ValueError) as error:
        scan_claims(math_root)
    message = f'{error.value}'
    assert "invalid status 'conjectured'" in message
    assert 'tier must be absent while status is open' in message
    assert 'tier 2 requires a lean declaration' in message
    assert "id 'L5' does not match folder id 'L6'" in message
    assert 'duplicate id L1' in message
    assert 'missing statement' in message
    problem_count = len(message.split('\n'))
    assert problem_count == 6, message
