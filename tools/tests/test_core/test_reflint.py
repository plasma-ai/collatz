"""Test the ``tools.core.reflint`` module."""

from __future__ import annotations

import json
import pathlib

import pytest

from tools.core.ledger import write_ledger
from tools.core.reflint import _lint_ladder, lint_references

from .._helpers import write_claim, write_page

__all__ = [
    'test_clean_repository_lints_clean_with_skip_notes',
    'test_machine_local_references_are_findings_in_tracked_files',
    'test_machine_local_sweep_exempts_estates_but_sweeps_helm',
    'test_depends_on_ids_must_name_existing_claims',
    'test_broken_and_absolute_references_are_findings',
    'test_code_blocks_and_external_targets_never_count',
    'test_dangling_wikilinks_are_findings',
    'test_wikilink_code_and_placeholder_targets_never_count',
    'test_generated_ledger_must_regenerate_to_an_empty_diff',
    'test_ladder_entry_status_must_match_its_rung',
    'test_duplicate_ladder_slugs_across_rungs_are_findings',
    'test_nested_ladders_under_lead_and_route_entries_are_findings',
    'test_live_corpus_ladder_lints_clean',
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


def write_entry(
    parent: pathlib.Path,
    rung: str,
    slug: str,
    status: str | None,
) -> pathlib.Path:
    """Write one ladder entry's ``_index.md`` on ``parent``'s ``rung`` folder."""
    # render the frontmatter (the status key omitted when None)
    lines = ['---', f'name: {slug}', 'tags: []', 'sources: []']
    if status is not None:
        lines.append(f'status: {status}')
    lines.extend(['---', '', f'# {slug}'])
    # write the entry index
    return write_page(parent / rung / slug / '_index.md', *lines)


def test_clean_repository_lints_clean_with_skip_notes(repo: pathlib.Path) -> None:
    """Test that a healthy repository reports no issues, only skip notes."""
    report = lint_references(repo)
    assert report.issues == ()
    assert 'lean/ absent; manifest cross-check skipped' in report.notes
    # a scratch tree is not a git checkout: the machine-local sweep skips
    assert 'not a git checkout; machine-local sweep skipped' in report.notes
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
    # a sibling page, an asset, and an extensionless artifact for the
    # resolving links to arrive at
    write_page(repo / 'wiki' / 'notes' / 'sibling.md', '# sibling')
    (repo / 'wiki' / 'notes' / 'chart.pdf').write_text('stub', encoding='utf-8')
    (repo / 'wiki' / 'notes' / 'SHA256SUMS').write_text('stub', encoding='utf-8')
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
        'The digests are [[notes/SHA256SUMS]] (an extensionless artifact,',
        'not a page); the missing artifact is [[notes/MISSINGSUMS]].',
        '',
        'The chart asset is [[notes/chart.pdf]]; the missing page is',
        '[[no_such_page]] and the missing asset is [[notes/gone.pdf]].',
    )
    report = lint_references(repo)
    assert report.clean is False
    issue_count = len(report.issues)
    assert issue_count == 3, report.issues
    # findings carry the file, line, and offending target
    assert "wiki/notes/method.md:14: dangling wikilink 'no_such_page'" in report.issues
    assert (
        "wiki/notes/method.md:14: dangling wikilink 'notes/gone.pdf'" in report.issues
    )
    # an extensionless target naming no page AND no artifact still flags
    assert (
        "wiki/notes/method.md:11: dangling wikilink 'notes/MISSINGSUMS'"
        in report.issues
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


@pytest.mark.parametrize(
    ('rung', 'status', 'issue'),
    [
        # lead and route entries carry exactly open or dead
        ('leads', 'open', None),
        ('leads', 'dead', None),
        ('leads', 'dormant', "invalid status 'dormant' (expected open | dead)"),
        ('routes', 'open', None),
        ('routes', 'walled', "invalid status 'walled' (expected open | dead)"),
        # door entries carry exactly open, walled, or dormant
        ('doors', 'open', None),
        ('doors', 'walled', None),
        ('doors', 'dormant', None),
        ('doors', 'dead', "invalid status 'dead' (expected open | walled | dormant)"),
        # every entry carries the status key at all
        ('leads', None, 'missing status (expected open | dead)'),
        ('doors', None, 'missing status (expected open | walled | dormant)'),
    ],
)
def test_ladder_entry_status_must_match_its_rung(
    repo: pathlib.Path,
    rung: str,
    status: str | None,
    issue: str | None,
) -> None:
    """Test that ladder entries carry their rung's exact status vocabulary."""
    # file one entry on the rung under the claim
    claim = repo / 'math' / 'wall' / 'L1_first'
    write_entry(claim, rung, 'idea', status)
    # legal statuses lint clean; illegal or missing ones name the entry
    report = lint_references(repo)
    if issue is None:
        assert report.clean is True, report.issues
    else:
        where = f'math/wall/L1_first/{rung}/idea/_index.md:1'
        assert report.issues == (f'{where}: {issue}',)


def test_duplicate_ladder_slugs_across_rungs_are_findings(
    repo: pathlib.Path,
) -> None:
    """Test that one slug on two rungs of one ladder is a finding."""
    # the same slug on two rungs of one claim, and once on a second claim
    claim = repo / 'math' / 'wall' / 'L1_first'
    write_entry(claim, 'leads', 'shared_idea', 'open')
    write_entry(claim, 'routes', 'shared_idea', 'open')
    write_entry(claim, 'doors', 'lone_idea', 'dormant')
    other = write_claim(repo / 'math', 'wall', 2, 'second')
    write_entry(other, 'doors', 'shared_idea', 'open')
    write_ledger(repo / 'math')
    # the collision is one finding on the later rung, naming the earlier;
    # the same slug on another claim's ladder never counts
    report = lint_references(repo)
    assert report.issues == (
        'math/wall/L1_first/routes/shared_idea/_index.md:1: duplicate ladder'
        " slug 'shared_idea' (also under math/wall/L1_first/leads/)",
    )


def test_nested_ladders_under_lead_and_route_entries_are_findings(
    repo: pathlib.Path,
) -> None:
    """Test that doors alone carry nested ladders; lead and route nests flag."""
    # a door's own leads/ and routes/ are legal (the claim shape again),
    # the rung folder's tool-owned card is exempt, and an entry's
    # evidence/ subtree is never descended into
    claim = repo / 'math' / 'wall' / 'L1_first'
    write_entry(claim, 'doors', 'gap_door', 'open')
    door = claim / 'doors' / 'gap_door'
    write_entry(door, 'leads', 'door_lead', 'open')
    write_entry(door, 'routes', 'door_route', 'dead')
    write_page(claim / 'doors' / '_index.md', '---', 'name: doors', '---')
    write_entry(door / 'evidence', 'leads', 'raw_decoy', 'bogus')
    report = lint_references(repo)
    assert report.clean is True, report.issues
    # a routes/ folder nested under a lead entry is a finding
    write_entry(claim, 'leads', 'seed_idea', 'open')
    write_entry(claim / 'leads' / 'seed_idea', 'routes', 'sub_idea', 'open')
    report = lint_references(repo)
    assert report.issues == (
        'math/wall/L1_first/leads/seed_idea/routes: nested routes/ inside a'
        ' leads entry (lead and route entries never carry their own ladders)',
    )


def test_live_corpus_ladder_lints_clean() -> None:
    """Test that the live corpus passes the ladder leg with zero findings."""
    # locate the live repository above this suite (absent when the
    # package is exercised outside the corpus checkout)
    root = pathlib.Path(__file__).resolve().parents[3]
    if not (root / 'math').is_dir():
        pytest.skip('no live math corpus above the suite')
    # the leg holds the corpus's 100%-clean ladder at zero findings
    issues = _lint_ladder(root)
    assert issues == [], issues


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
    assert [n for n in report.notes if 'machine-local' not in n] == []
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
        # the page may disclose more (existing) claims than the kernel
        # graph records
        (['L1', 'L3'], ['L1'], None),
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
    # two proved claims (plus a third for over-disclosure); L2's kernel
    # proof consumes L1 per the manifest
    write_claim(tmp_path / 'math', 'wall', 3, 'third')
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
        assert [n for n in report.notes if 'machine-local' not in n] == []
    else:
        assert any(note in found for found in report.notes), report.notes


def _init_git(root: pathlib.Path) -> None:
    """Initialize a git checkout at ``root`` with everything tracked."""
    import subprocess

    env = {'GIT_CONFIG_GLOBAL': '/dev/null', 'GIT_CONFIG_SYSTEM': '/dev/null'}
    for args in (
        ('init', '-q'),
        ('add', '-A'),
        ('-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-qm', 'seed'),
    ):
        subprocess.run(
            ['git', *args], cwd=root, check=True, capture_output=True,
            env={**__import__('os').environ, **env},
        )


def test_machine_local_references_are_findings_in_tracked_files(
    repo: pathlib.Path,
) -> None:
    """Test that the convention-8 sweep flags tracked machine-local text."""
    # offending strings are assembled, so this test file stays clean
    # under the sweep it tests
    home = '/Use' + 'rs/someone/plasma/collatz'
    node = '.frac' + 'tal/main.collatz.g0/memory/state.md'
    temp = '/priv' + 'ate/tmp/scratch.json'
    write_page(
        repo / 'math' / 'wall' / 'L1_first' / 'notes.md',
        '# notes',
        '',
        f'The driver ran from `{home}` reading {node}',
        f'with scratch at {temp}.',
    )
    # unmasked: a code fence hides nothing from this sweep
    (repo / 'math' / 'wall' / 'L1_first' / 'driver.py').write_text(
        f'WT = "{home}"\n', encoding='utf-8'
    )
    # generic harness mentions never count: no dotted node path, no finding
    write_page(
        repo / 'wiki' / 'harness.md',
        '# harness',
        '',
        'Node estates live across their own directories; the harness',
        'manages them.',
    )
    _init_git(repo)
    report = lint_references(repo)
    findings = [i for i in report.issues if 'machine-local' in i or 'cross-world' in i]
    assert any('notes.md:3' in f and 'home path' in f for f in findings)
    assert any('notes.md:4' in f and 'temp path' in f for f in findings)
    assert any('driver.py:1' in f and 'home path' in f for f in findings)
    assert not any('harness.md' in f for f in findings)


def test_machine_local_sweep_exempts_estates_but_sweeps_helm(
    repo: pathlib.Path,
) -> None:
    """Test that estate trees are exempt, with the note said, and helm/ is not."""
    node = '.frac' + 'tal/main.collatz.g1/memory/state.md'
    write_page(
        repo / 'helm' / 'chart.md', '# chart', '', f'The estate rides {node}.'
    )
    estate = repo / '.fractal' / 'main.collatz' / 'NODE.md'
    estate.parent.mkdir(parents=True)
    estate.write_text(f'seed at {node}\n', encoding='utf-8')
    _init_git(repo)
    report = lint_references(repo)
    assert any('chart.md:3' in i and 'cross-world' in i for i in report.issues)
    assert not any('NODE.md' in i for i in report.issues)
    assert any('machine-local sweep exempts' in n for n in report.notes)


def test_machine_local_sweep_exempts_package_skill_mirrors_but_sweeps_steps(
    repo: pathlib.Path,
) -> None:
    """Test that mirrored package skills are exempt and template steps are swept."""
    worktree = '.work' + 'trees/<branch>'
    mirror = repo / 'nodes' / 'scout' / 'skills' / 'fractal' / 'SKILL.md'
    mirror.parent.mkdir(parents=True)
    mirror.write_text(f'cd <child worktree>  # {worktree}\n', encoding='utf-8')
    step = repo / 'nodes' / 'scout' / 'steps' / '00-PREPARE.md'
    step.parent.mkdir(parents=True)
    step.write_text(f'read the sibling at {worktree}\n', encoding='utf-8')
    _init_git(repo)
    report = lint_references(repo)
    assert not any('skills/fractal/SKILL.md' in i for i in report.issues)
    assert any('00-PREPARE.md:1' in i and 'cross-world' in i for i in report.issues)
    assert any('package-skill mirrors' in n for n in report.notes)


def test_depends_on_ids_must_name_existing_claims(repo: pathlib.Path) -> None:
    """Test that a depends_on edge naming no existing claim is a finding."""
    write_claim(
        repo / 'math', 'wall', 2, 'second', depends_on=['L1', 'L999']
    )
    write_ledger(repo / 'math')
    report = lint_references(repo)
    assert any(
        'depends_on names no existing claim (L999)' in issue
        for issue in report.issues
    ), report.issues
    assert not any('(L1)' in issue for issue in report.issues)
