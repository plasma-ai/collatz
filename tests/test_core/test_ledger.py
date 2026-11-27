"""Test the ``tools.core.ledger`` module."""

from __future__ import annotations

import pathlib
from typing import Optional

import pytest

from tools.core.ledger import generate_views, scan_claims, stale_views, write_views

from .._helpers import write_claim

__all__ = [
    'test_empty_corpus_yields_valid_empty_views',
    'test_ledger_rows_render_claims_sorted_by_id',
    'test_standing_rows_render_names_links_and_shared_cells',
    'test_standing_marks_the_status_cell',
    'test_assumes_marks_the_lean_cell_at_every_tier_and_status',
    'test_generation_preserves_existing_frontmatter',
    'test_stale_views_names_each_missing_or_stale_view',
    'test_scan_ignores_evidence_subtrees_and_pages_outside_theory',
    'test_scan_rejects_claims_outside_legal_homes',
    'test_scan_aggregates_every_frontmatter_problem',
    'test_a_closed_claim_requires_a_tier',
    'test_a_tier_outside_the_vocabulary_fails_the_scan',
    'test_lean_pins_name_one_of_the_claims_own_triple',
    'test_assumes_requires_one_value_and_the_own_proof_pin',
]


def test_empty_corpus_yields_valid_empty_views(tmp_path: pathlib.Path) -> None:
    """Test that a claimless math tree generates header-only views."""
    # write the views over an empty corpus
    math_root = tmp_path / 'wiki'
    math_root.mkdir()
    assert write_views(math_root) == ['lemmas.md', 'standing.md']
    # the ledger carries frontmatter, the heading, and an empty table
    content = (math_root / 'lemmas.md').read_text(encoding='utf-8')
    assert content.startswith('---\nname: lemmas\n')
    assert '| id | statement | area | status | tier | lean | link |' in content
    assert '| L' not in content
    # so does the standing view
    standing = (math_root / 'standing.md').read_text(encoding='utf-8')
    assert standing.startswith('---\nname: standing\n')
    assert '| id | claim | area | status | tier | lean |' in standing
    rows = [line for line in standing.split('\n') if line.startswith('| L')]
    assert rows == []
    # regeneration converges: a second write is a no-op
    assert write_views(math_root) == []


def test_ledger_rows_render_claims_sorted_by_id(tmp_path: pathlib.Path) -> None:
    """Test that claims render one row each, sorted by id, cells escaped."""
    # build a corpus across areas, subgroup homes, and tricky statements
    math_root = tmp_path / 'wiki'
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
    subgroup = math_root / 'theory' / 'g0_cycles' / 'algebraic'
    write_claim(subgroup, 'product', 8, 'deep_product', status='refuted', tier=0)
    # generate and split out the table rows
    content = generate_views(math_root)['lemmas.md']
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
    # links point at each claim's index, nested subgroup homes included,
    # and the area still derives from the top-level folder
    assert (
        '[L1_charter_reaches_one](theory/wall/L1_charter_reaches_one/_index.md)'
        in rows[0]
    )
    assert 'algebraic/product/L8_deep_product/_index.md' in rows[2]
    assert '| g0_cycles | refuted | 0 |' in rows[2]


def test_standing_rows_render_names_links_and_shared_cells(
    tmp_path: pathlib.Path,
) -> None:
    """Test that standing rows link readable names and share the ledger's cells.

    The standing table is the ledger without statements: the readable
    name is the folder slug with its underscores spaced, and the
    status, tier, and lean cells read exactly as the ledger's do, so
    the two views never disagree about a claim's standing.
    """
    # build claims across the cell variations, a nested home included
    math_root = tmp_path / 'wiki'
    write_claim(
        math_root,
        'wall',
        24,
        'windowed_descent_schema',
        status='proved',
        standing='stale',
        tier=1,
        lean='Collatz.L24.claim',
    )
    write_claim(
        math_root,
        'g0_cycles',
        3,
        'no_small_cycles',
        statement='No cycle has |min| below the verified bound.',
    )
    subgroup = math_root / 'theory' / 'g0_cycles' / 'algebraic'
    write_claim(subgroup, 'product', 8, 'deep_product', status='refuted', tier=0)
    # both views come from one scan, keyed by filename in view order
    views = generate_views(math_root)
    assert list(views) == ['lemmas.md', 'standing.md']
    # the standing view carries its frontmatter, heading, and lookup recipe
    standing = views['standing.md']
    assert standing.startswith('---\nname: standing\n')
    assert '\n# standing\n' in standing
    assert 'The ledger `lemmas.md` carries the exact statements' in standing
    assert "`grep '^| L527 |' wiki/lemmas.md`" in standing
    assert '| id | claim | area | status | tier | lean |' in standing
    # rows sort by id, link readable names, and carry no statements
    rows = [line for line in standing.split('\n') if line.startswith('| L')]
    assert rows == [
        '| L3 | [no small cycles](theory/g0_cycles/L3_no_small_cycles/_index.md)'
        ' | g0_cycles | open |  |  |',
        '| L8 | [deep product]'
        '(theory/g0_cycles/algebraic/product/L8_deep_product/_index.md)'
        ' | g0_cycles | refuted | 0 |  |',
        '| L24 | [windowed descent schema]'
        '(theory/wall/L24_windowed_descent_schema/_index.md)'
        ' | wall | proved (stale) | 1 | `Collatz.L24.claim` |',
    ]
    assert 'No cycle has' not in standing


@pytest.mark.parametrize(
    argnames=('standing', 'cells'),
    argvalues=[
        # absent standing renders the plain status cell
        (None, '| wall | proved | 0 |'),
        # a stale standing marks the status cell visibly
        ('stale', '| wall | proved (stale) | 0 |'),
    ],
)
def test_standing_marks_the_status_cell(
    tmp_path: pathlib.Path, standing: Optional[str], cells: str
) -> None:
    """Test that a stale standing marks its row in both views while absent stays normal."""
    # build one proved claim with the standing under test
    math_root = tmp_path / 'wiki'
    write_claim(
        math_root, 'wall', 1, 'marked', status='proved', standing=standing, tier=0
    )
    # each view's status cell carries exactly the expected marking
    views = generate_views(math_root)
    for content in views.values():
        row = next(line for line in content.split('\n') if line.startswith('| L1 |'))
        assert cells in row, row


@pytest.mark.parametrize(
    argnames=('status', 'tier', 'role', 'assumes', 'cells'),
    argvalues=[
        # an absent assumption renders the plain lean cell
        ('proved', 2, 'claim', None, '| proved | 2 | `Collatz.L1.claim` |'),
        # the compiler mark rides the lean cell at every tier and status
        (
            'proved',
            2,
            'claim',
            'compiler',
            '| proved | 2 | `Collatz.L1.claim` (compiler) |',
        ),
        (
            'proved',
            0,
            'claim',
            'compiler',
            '| proved | 0 | `Collatz.L1.claim` (compiler) |',
        ),
        (
            'open',
            None,
            'claim',
            'compiler',
            '| open |  | `Collatz.L1.claim` (compiler) |',
        ),
        (
            'refuted',
            0,
            'refutation',
            'compiler',
            '| refuted | 0 | `Collatz.L1.refutation` (compiler) |',
        ),
    ],
)
def test_assumes_marks_the_lean_cell_at_every_tier_and_status(
    tmp_path: pathlib.Path,
    status: str,
    tier: Optional[int],
    role: str,
    assumes: Optional[str],
    cells: str,
) -> None:
    """Test that a compiler assumption marks the lean cell in both views."""
    # build one claim pinned to its own proof declaration with the assumption
    math_root = tmp_path / 'wiki'
    write_claim(
        math_root,
        'wall',
        1,
        'marked',
        status=status,
        tier=tier,
        assumes=assumes,
        lean=f'Collatz.L1.{role}',
    )
    # each view's lean cell carries exactly the expected marking
    views = generate_views(math_root)
    for content in views.values():
        row = next(line for line in content.split('\n') if line.startswith('| L1 |'))
        assert cells in row, row


@pytest.mark.parametrize('view', ['lemmas.md', 'standing.md'])
def test_generation_preserves_existing_frontmatter(
    tmp_path: pathlib.Path, view: str
) -> None:
    """Test that regeneration keeps a swept view's frontmatter byte-for-byte.

    The wiki sweep owns each view's ``created:``/``updated:`` stamps;
    regeneration rewriting them would make the
    regenerate-and-diff-empty gate flap.
    """
    # write the views, then let a "sweep" stamp one file's frontmatter
    math_root = tmp_path / 'wiki'
    write_claim(math_root, 'wall', 1, 'first')
    write_views(math_root)
    page = math_root / view
    stamped = page.read_text(encoding='utf-8').replace(
        'sources: []\n',
        'sources: []\ncreated: 2026-01-01T00:00:00Z\nupdated: 2026-01-01T00:00:00Z\n',
    )
    page.write_text(stamped, encoding='utf-8')
    # regeneration is now a no-op that keeps the stamps
    assert write_views(math_root) == []
    content = page.read_text(encoding='utf-8')
    assert 'created: 2026-01-01T00:00:00Z' in content
    # a corpus change rewrites the body but still keeps the stamps
    write_claim(math_root, 'wall', 2, 'second')
    assert write_views(math_root) == ['lemmas.md', 'standing.md']
    content = page.read_text(encoding='utf-8')
    assert 'created: 2026-01-01T00:00:00Z' in content
    assert '| L2 |' in content


def test_stale_views_names_each_missing_or_stale_view(tmp_path: pathlib.Path) -> None:
    """Test that staleness is reported per view and repaired per view."""
    # current views report nothing stale
    math_root = tmp_path / 'wiki'
    write_claim(math_root, 'wall', 1, 'first')
    write_views(math_root)
    assert stale_views(math_root) == []
    # a hand edit to the standing view alone is caught alone
    ledger = math_root / 'lemmas.md'
    standing = math_root / 'standing.md'
    edited = standing.read_text(encoding='utf-8') + 'hand edit\n'
    standing.write_text(edited, encoding='utf-8')
    assert stale_views(math_root) == ['standing.md']
    # and repaired alone, by name: the current ledger keeps its modification time
    ledger_mtime = ledger.stat().st_mtime_ns
    assert write_views(math_root) == ['standing.md']
    assert ledger.stat().st_mtime_ns == ledger_mtime
    assert stale_views(math_root) == []
    # a missing ledger is stale too, reported in view order beside a stale standing
    ledger.unlink()
    standing.write_text(edited, encoding='utf-8')
    assert stale_views(math_root) == ['lemmas.md', 'standing.md']
    # regeneration repairs both, in view order, and converges
    assert write_views(math_root) == ['lemmas.md', 'standing.md']
    assert stale_views(math_root) == []
    assert write_views(math_root) == []


def test_scan_ignores_evidence_subtrees_and_pages_outside_theory(
    tmp_path: pathlib.Path,
) -> None:
    """Test that claim-shaped folders under ``evidence/`` or outside ``theory/`` are ignored."""
    # build one real claim with decoys under evidence/ and outside theory/
    math_root = tmp_path / 'wiki'
    claim = write_claim(math_root, 'wall', 1, 'real')
    write_claim(claim / 'evidence' / 'util', 'fixtures', 99, 'decoy')
    write_claim(math_root / 'research', 'wall', 97, 'research_decoy')
    # only the real claim scans
    claims = scan_claims(math_root)
    ids = [claim.id for claim in claims]
    assert ids == [1]


def test_scan_rejects_claims_outside_legal_homes(tmp_path: pathlib.Path) -> None:
    """Test that claim-shaped folders inside ladders, claims or no area never mint rows."""
    # a legal claim alone scans into one row
    math_root = tmp_path / 'wiki'
    claim = write_claim(math_root, 'wall', 1, 'real')
    ids = [claim.id for claim in scan_claims(math_root)]
    assert ids == [1]
    # well-formed decoys land under each rung folder, inside the claim, and
    # directly under theory/ outside every area
    write_claim(claim, 'leads', 90, 'lead_decoy')
    write_claim(claim, 'routes', 91, 'route_decoy')
    write_claim(claim, 'doors', 92, 'door_decoy')
    write_claim(math_root / 'theory' / 'wall', 'L1_real', 93, 'nested_decoy')
    write_claim(math_root, 'theory', 94, 'area_decoy')
    # the scan raises loudly, naming every illegal home -- no false rows
    with pytest.raises(ValueError) as error:
        scan_claims(math_root)
    message = f'{error.value}'
    assert 'wall/L1_real/leads/L90_lead_decoy: claim-shaped folder under leads/' in (
        message
    )
    assert 'routes/L91_route_decoy: claim-shaped folder under routes/' in message
    assert 'doors/L92_door_decoy: claim-shaped folder under doors/' in message
    assert 'wall/L1_real/L93_nested_decoy: claim-shaped folder under L1_real/' in (
        message
    )
    assert 'theory/L94_area_decoy: claim needs an area folder' in message
    problem_count = len(message.split('\n'))
    assert problem_count == 5, message


def test_scan_aggregates_every_frontmatter_problem(tmp_path: pathlib.Path) -> None:
    """Test that one scan reports all malformed claims in a single failure."""
    # build a corpus where every claim is broken differently
    math_root = tmp_path / 'wiki'
    write_claim(math_root, 'wall', 1, 'good')
    write_claim(math_root, 'wall', 2, 'bad_status', status='conjectured')
    write_claim(math_root, 'wall', 3, 'open_with_tier', tier=1)
    write_claim(math_root, 'wall', 4, 'tier2_no_lean', status='proved', tier=2)
    write_claim(math_root, 'wall', 5, 'mismatch', folder_id=6)
    write_claim(math_root, 'wall', 8, 'bad_standing', standing='fresh')
    write_claim(math_root, 'g0_cycles', 1, 'duplicate')
    empty = math_root / 'theory' / 'wall' / 'L7_missing_statement'
    empty.mkdir(parents=True)
    (empty / '_index.md').write_text(
        '---\nid: L7\nstatus: open\n---\n', encoding='utf-8'
    )
    (math_root / 'theory' / 'wall' / 'L9_missing_index').mkdir()
    # the scan raises once, naming every problem
    with pytest.raises(ValueError) as error:
        scan_claims(math_root)
    message = f'{error.value}'
    assert "invalid status 'conjectured'" in message
    assert "invalid standing 'fresh' (expected stale or absent)" in message
    assert 'tier must be absent while status is open' in message
    assert 'tier 2 requires a lean declaration' in message
    assert "id 'L5' does not match folder id 'L6'" in message
    assert 'duplicate id L1' in message
    assert 'missing statement' in message
    assert 'wall/L9_missing_index: claim folder is missing _index.md' in message
    problem_count = len(message.split('\n'))
    assert problem_count == 8, message


@pytest.mark.parametrize('status', ['proved', 'refuted'])
def test_a_closed_claim_requires_a_tier(tmp_path: pathlib.Path, status: str) -> None:
    """Test that a proved or refuted claim without a tier fails the scan by name."""
    # build one closed claim with no tier
    math_root = tmp_path / 'wiki'
    write_claim(math_root, 'wall', 1, 'closed', status=status)
    # the scan raises once, naming the one problem
    with pytest.raises(ValueError) as error:
        scan_claims(math_root)
    assert f'{error.value}' == (
        'theory/wall/L1_closed/_index.md: closed claims require an explicit tier of'
        ' 0, 1 or 2'
    )


@pytest.mark.parametrize('tier', ['3', 'one'])
def test_a_tier_outside_the_vocabulary_fails_the_scan(
    tmp_path: pathlib.Path, tier: str
) -> None:
    """Test that a tier outside 0/1/2 fails the scan by name."""
    # build one proved claim, then rewrite its tier outside the vocabulary
    math_root = tmp_path / 'wiki'
    folder = write_claim(math_root, 'wall', 1, 'tiered', status='proved', tier=0)
    index = folder / '_index.md'
    content = index.read_text(encoding='utf-8').replace('tier: 0', f'tier: {tier}')
    index.write_text(content, encoding='utf-8')
    # the scan raises once, naming the one problem
    with pytest.raises(ValueError) as error:
        scan_claims(math_root)
    assert f'{error.value}' == (
        f"theory/wall/L1_tiered/_index.md: invalid tier '{tier}' (expected 0/1/2)"
    )


@pytest.mark.parametrize(
    'lean',
    [
        # another claim's declaration, on an open claim that surfaces nowhere
        'Collatz.L2.statement',
        # an interior declaration of the claim's own namespace
        'Collatz.L1.interior',
        # a file path, not a declaration
        'lean/Collatz/L1.lean',
    ],
    ids=['foreign-claim', 'interior', 'path'],
)
def test_lean_pins_name_one_of_the_claims_own_triple(
    tmp_path: pathlib.Path, lean: str
) -> None:
    """Test that every present pin names one of the claim's own triple declarations."""
    # build one open claim pinned off its own triple
    math_root = tmp_path / 'wiki'
    write_claim(math_root, 'wall', 1, 'pinned', lean=lean)
    # the scan raises once, naming the one problem
    with pytest.raises(ValueError) as error:
        scan_claims(math_root)
    assert f'{error.value}' == (
        'theory/wall/L1_pinned/_index.md: lean must name one of its own triple'
        ' declarations'
    )


@pytest.mark.parametrize(
    argnames=('assumes', 'lean', 'problems'),
    argvalues=[
        # the key takes exactly one sanctioned value
        (
            'kernel',
            'Collatz.L1.claim',
            ["invalid assumes 'kernel' (expected compiler or absent)"],
        ),
        # and rides the claim's own proof declaration: never a statement,
        # foreign, or absent pin
        (
            'compiler',
            'Collatz.L1.statement',
            [
                "assumes: compiler requires lean to name the claim's own proof declaration"
            ],
        ),
        # a foreign pin also fails the triple check, so both problems report
        (
            'compiler',
            'Collatz.L2.claim',
            [
                'lean must name one of its own triple declarations',
                "assumes: compiler requires lean to name the claim's own proof declaration",
            ],
        ),
        (
            'compiler',
            None,
            [
                "assumes: compiler requires lean to name the claim's own proof declaration"
            ],
        ),
    ],
    ids=['unsanctioned-value', 'statement-pin', 'foreign-pin', 'missing-pin'],
)
def test_assumes_requires_one_value_and_the_own_proof_pin(
    tmp_path: pathlib.Path, assumes: str, lean: Optional[str], problems: list[str]
) -> None:
    """Test that a malformed or unpinned compiler assumption fails the scan by name."""
    # build one proved claim carrying the assumption under test
    math_root = tmp_path / 'wiki'
    write_claim(
        math_root,
        'wall',
        1,
        'assumed',
        status='proved',
        tier=0,
        assumes=assumes,
        lean=lean,
    )
    # the scan raises once, naming each problem
    with pytest.raises(ValueError) as error:
        scan_claims(math_root)
    assert f'{error.value}'.split('\n') == [
        f'theory/wall/L1_assumed/_index.md: {problem}' for problem in problems
    ]
