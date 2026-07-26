"""Test the ``tools.core.reflint`` module."""

from __future__ import annotations

import json
import pathlib

import pytest

from tools.core.ledger import write_ledger
from tools.core.reflint import lint_references

from .._helpers import write_claim, write_page

__all__ = [
    'test_clean_repository_lints_clean_with_a_lean_note',
    'test_broken_and_absolute_references_are_findings',
    'test_code_blocks_and_external_targets_never_count',
    'test_dangling_wikilinks_are_findings',
    'test_wikilink_code_and_placeholder_targets_never_count',
    'test_generated_ledger_must_regenerate_to_an_empty_diff',
    'test_lean_manifest_and_tier_two_claims_name_each_other',
    'test_manifest_kernel_dependencies_must_be_disclosed',
    'test_manifest_surface_joins_coherently_with_claim_status',
]


@pytest.fixture
def repo(tmp_path: pathlib.Path) -> pathlib.Path:
    """Build a minimal healthy repository: math and wiki roots, current ledger."""
    # build the two wiki roots with a cross-root link each way
    write_page(
        tmp_path / 'wiki' / 'anatomy.md',
        '# anatomy',
        '',
        'Claims live in [math](../math/lemmas.md).',
    )
    write_claim(tmp_path / 'math', 'wall', 1, 'first')
    write_page(
        tmp_path / 'math' / 'wall' / 'L1_first' / '_proof.md',
        '# proof',
        '',
        'The law is [anatomy](../../../wiki/anatomy.md); see the',
        '[statement](_index.md) and the [ledger](../../lemmas.md).',
    )
    # generate the current ledger
    write_ledger(tmp_path / 'math')
    return tmp_path


def test_clean_repository_lints_clean_with_a_lean_note(repo: pathlib.Path) -> None:
    """Test that a healthy repository reports no issues and one skip note."""
    report = lint_references(repo)
    assert report.issues == ()
    assert report.notes == ('lean/ absent; manifest cross-check skipped',)
    assert report.clean is True


def test_broken_and_absolute_references_are_findings(repo: pathlib.Path) -> None:
    """Test that unresolvable and absolute targets report file:line findings."""
    # add a page with one broken, one absolute, and one anchored-broken link
    write_page(
        repo / 'wiki' / 'method.md',
        '# method',
        '',
        'See [missing](no_such_page.md) for nothing.',
        '',
        'See [absolute](/etc/hosts) for leakage.',
        'See [anchored](../math/nope.md#section) for anchors.',
    )
    report = lint_references(repo)
    assert report.clean is False
    issue_count = len(report.issues)
    assert issue_count == 3, report.issues
    # findings carry the file, line, and offending target
    assert "wiki/method.md:3: broken reference 'no_such_page.md'" in report.issues
    assert "wiki/method.md:5: absolute path reference '/etc/hosts'" in report.issues
    assert (
        "wiki/method.md:6: broken reference '../math/nope.md#section'" in report.issues
    )


def test_code_blocks_and_external_targets_never_count(repo: pathlib.Path) -> None:
    """Test that fenced blocks, inline code, anchors, and URLs are out of scope."""
    # add a page whose only link-shaped text is exempt
    write_page(
        repo / 'wiki' / 'examples.md',
        '# examples',
        '',
        'Visit [the site](https://example.org) or [mail us](mailto:a@b.c).',
        'Jump to [the top](#examples).',
        '',
        '```markdown',
        'A fenced [example](broken_in_fence.md) link.',
        '```',
        '',
        'An inline `[example](broken_in_span.md)` link.',
    )
    report = lint_references(repo)
    assert report.issues == ()


def test_dangling_wikilinks_are_findings(repo: pathlib.Path) -> None:
    """Test that unresolvable wikilink targets report file:line findings."""
    # a sibling page and an asset for the resolving links to arrive at
    write_page(repo / 'wiki' / 'notes' / 'sibling.md', '# sibling')
    (repo / 'wiki' / 'notes' / 'chart.pdf').write_text('stub', encoding='utf-8')
    # one page linking every form: root- and page-relative, labeled
    # (plain and table-escaped pipes), anchored, asset, and dangling
    write_page(
        repo / 'wiki' / 'notes' / 'method.md',
        '# method',
        '',
        'The law is [[anatomy]]; see [[anatomy#tiers|the tiers]] and',
        'the sibling [[sibling]] beside this page.',
        '',
        '| door | page |',
        '| ---- | ---- |',
        '| law  | [[anatomy\\|the corpus law]] |',
        '',
        'The chart asset is [[notes/chart.pdf]]; the missing page is',
        '[[no_such_page]] and the missing asset is [[notes/gone.pdf]].',
    )
    report = lint_references(repo)
    assert report.clean is False
    issue_count = len(report.issues)
    assert issue_count == 2, report.issues
    # findings carry the file, line, and offending target
    assert "wiki/notes/method.md:11: dangling wikilink 'no_such_page'" in report.issues
    assert (
        "wiki/notes/method.md:11: dangling wikilink 'notes/gone.pdf'" in report.issues
    )


def test_wikilink_code_and_placeholder_targets_never_count(
    repo: pathlib.Path,
) -> None:
    """Test that fenced blocks, inline code, and placeholders are out of scope."""
    # add a page whose only wikilink-shaped text is exempt
    write_page(
        repo / 'wiki' / 'examples.md',
        '# examples',
        '',
        'A door row names [[math/…/L9_missing/_index]] by placeholder,',
        'and a recipe names [[<area>/<claim>/_index]] by slot.',
        '',
        '```markdown',
        'A fenced [[broken_in_fence]] link.',
        '```',
        '',
        '  ```',
        '  An indented fenced [[broken_in_indented_fence]] link.',
        '  ```',
        '',
        '````markdown',
        'A four-backtick fenced [[broken_in_long_fence]] link.',
        '````',
        '',
        'An inline `[[broken_in_span]]` link.',
    )
    report = lint_references(repo)
    assert report.issues == ()


def test_generated_ledger_must_regenerate_to_an_empty_diff(
    repo: pathlib.Path,
) -> None:
    """Test that a missing or stale ledger is a finding until regenerated."""
    # a stale ledger (corpus grew after generation) is a finding
    write_claim(repo / 'math', 'wall', 2, 'second')
    report = lint_references(repo)
    assert any('stale generated ledger' in issue for issue in report.issues)
    # a missing ledger is a finding too
    (repo / 'math' / 'lemmas.md').unlink()
    report = lint_references(repo)
    assert any('missing generated ledger' in issue for issue in report.issues)
    # regeneration clears both
    write_ledger(repo / 'math')
    report = lint_references(repo)
    assert report.clean is True, report.issues
    # a malformed claim surfaces as findings instead of a crash
    write_claim(repo / 'math', 'wall', 3, 'broken', status='wrong')
    report = lint_references(repo)
    assert any(
        "math/wall/L3_broken/_index.md: invalid status 'wrong'" in issue
        for issue in report.issues
    ), report.issues


def test_lean_manifest_and_tier_two_claims_name_each_other(
    repo: pathlib.Path,
) -> None:
    """Test the two-way check between tier-2 claims and the lean manifest."""
    # promote the claim to tier 2 and stand up a lean corpus
    claim_index = repo / 'math' / 'wall' / 'L1_first' / '_index.md'
    content = claim_index.read_text(encoding='utf-8')
    content = content.replace(
        'status: open', 'status: proved\ntier: 2\nlean: Collatz.L1.claim'
    )
    claim_index.write_text(content, encoding='utf-8')
    write_ledger(repo / 'math')
    (repo / 'lean').mkdir()
    # a lean corpus without its manifest is a finding
    report = lint_references(repo)
    assert any('missing manifest' in issue for issue in report.issues)
    # a matched manifest (object form) lints clean, with no skip note
    manifest = repo / 'lean' / 'Manifest.json'
    manifest.write_text(
        json.dumps(
            {
                'declarations': [
                    {'name': 'Collatz.L1.statement'},
                    {'name': 'Collatz.L1.claim'},
                ]
            }
        ),
        encoding='utf-8',
    )
    report = lint_references(repo)
    assert report.clean is True, report.issues
    assert report.notes == ()
    # a tier-2 claim missing from the manifest is a finding (array form)
    manifest.write_text(json.dumps(['Collatz.L1.statement']), encoding='utf-8')
    report = lint_references(repo)
    assert any(
        "'Collatz.L1.claim' not in lean/Manifest.json" in issue
        for issue in report.issues
    ), report.issues
    # a claim-surface declaration without any claim is a finding;
    # non-surface declarations never require one
    manifest.write_text(
        json.dumps(
            [
                'Collatz.L1.statement',
                'Collatz.L1.claim',
                'Collatz.L9.statement',
                'Collatz.Core.aux',
            ]
        ),
        encoding='utf-8',
    )
    report = lint_references(repo)
    assert any('has no claim L9' in issue for issue in report.issues), report.issues
    assert not any('Collatz.Core.aux' in issue for issue in report.issues)
    # a malformed manifest is a finding, not a crash
    manifest.write_text('{"declarations": 3}', encoding='utf-8')
    report = lint_references(repo)
    assert any('expected a JSON array' in issue for issue in report.issues)


@pytest.mark.parametrize(
    ('page_deps', 'manifest_deps', 'issue'),
    [
        # a disclosed kernel dependency lints clean
        (['L1'], ['L1'], None),
        # an undisclosed kernel dependency is a finding naming both ends
        ([], ['L1'], 'kernel dependency L1'),
        # the page may disclose more than the kernel graph records
        (['L1', 'L9'], ['L1'], None),
        # a row without recorded dependencies gates nothing
        ([], [], None),
    ],
)
def test_manifest_kernel_dependencies_must_be_disclosed(
    tmp_path: pathlib.Path,
    page_deps: list[str],
    manifest_deps: list[str],
    issue: str | None,
) -> None:
    """Test that manifest-recorded kernel dependencies appear in depends_on."""
    # two proved claims; L2's kernel proof consumes L1 per the manifest
    write_claim(
        tmp_path / 'math', 'wall', 1, 'first',
        status='proved', lean='Collatz.L1.claim',
    )
    write_claim(
        tmp_path / 'math', 'wall', 2, 'second',
        status='proved', lean='Collatz.L2.claim',
        depends_on=page_deps or None,
    )
    write_ledger(tmp_path / 'math')
    # the manifest records both surfaces and L2's kernel dependencies
    (tmp_path / 'lean').mkdir()
    (tmp_path / 'lean' / 'Manifest.json').write_text(
        json.dumps(
            {
                'declarations': [
                    f'Collatz.L{claim_id}.{leaf}'
                    for claim_id in (1, 2)
                    for leaf in ('statement', 'claim')
                ],
                'claims': [
                    {'id': 'L1', 'depends': []},
                    {'id': 'L2', 'depends': manifest_deps},
                ],
            }
        ),
        encoding='utf-8',
    )
    # undisclosed dependencies are findings on the claim page
    report = lint_references(tmp_path)
    if issue is None:
        assert report.clean is True, report.issues
    else:
        assert any(
            issue in found and 'L2_second' in found for found in report.issues
        ), report.issues


@pytest.mark.parametrize(
    ('status', 'lean', 'declared', 'issue', 'note'),
    [
        # the open shell pattern: a statement-only surface with its pin
        ('open', 'Collatz.L1.statement', ['statement'], None, None),
        # a proof may land ahead of promotion: advisory note, not a finding
        (
            'open',
            'Collatz.L1.statement',
            ['statement', 'claim'],
            None,
            'proven in Lean while status is open',
        ),
        # proved and refuted claims surface their strongest declaration
        ('proved', 'Collatz.L1.claim', ['statement', 'claim'], None, None),
        (
            'refuted',
            'Collatz.L1.refutation',
            ['statement', 'refutation'],
            None,
            None,
        ),
        # the statement declaration anchors every surfaced claim
        ('proved', 'Collatz.L1.claim', ['claim'], 'lacks its statement', None),
        # the wiki status must warrant what the manifest declares
        (
            'proved',
            'Collatz.L1.claim',
            ['statement', 'claim', 'refutation'],
            'declares both claim and refutation',
            None,
        ),
        (
            'open',
            'Collatz.L1.statement',
            ['statement', 'refutation'],
            "status is 'open' (expected refuted)",
            None,
        ),
        (
            'refuted',
            'Collatz.L1.statement',
            ['statement'],
            'status refuted but no refutation declaration',
            None,
        ),
        (
            'proved',
            'Collatz.L1.statement',
            ['statement'],
            'status proved but no claim declaration',
            None,
        ),
        # a surfaced claim must pin one of its own declared names
        ('open', None, ['statement'], 'carries no lean declaration', None),
        (
            'open',
            'Collatz.L2.statement',
            ['statement'],
            "does not name one of the claim's own declarations",
            None,
        ),
        (
            'open',
            'Collatz.L1.claim',
            ['statement'],
            "does not name one of the claim's own declarations",
            None,
        ),
    ],
)
def test_manifest_surface_joins_coherently_with_claim_status(
    tmp_path: pathlib.Path,
    status: str,
    lean: str | None,
    declared: list[str],
    issue: str | None,
    note: str | None,
) -> None:
    """Test that surfaced claims must exist, pin, and match their status."""
    # build one claim, its current ledger, and the declared manifest surface
    write_claim(tmp_path / 'math', 'wall', 1, 'first', status=status, lean=lean)
    write_ledger(tmp_path / 'math')
    (tmp_path / 'lean').mkdir()
    names = [f'Collatz.L1.{leaf}' for leaf in declared]
    (tmp_path / 'lean' / 'Manifest.json').write_text(
        json.dumps(names), encoding='utf-8'
    )
    # coherent surfaces lint clean; incoherent ones name the offense
    report = lint_references(tmp_path)
    if issue is None:
        assert report.clean is True, report.issues
    else:
        assert any(issue in found for found in report.issues), report.issues
    if note is None:
        assert report.notes == ()
    else:
        assert any(note in found for found in report.notes), report.notes
