"""Test the ``tools.core.screen`` module."""

from __future__ import annotations

import os
import pathlib
import subprocess

import pytest

import tools.core.screen
from tools.core.ledger import write_ledger
from tools.core.screen import Admission, run_screen

from .._helpers import write_claim, write_page

__all__ = [
    'test_clean_candidate_passes_every_check',
    'test_out_of_docket_paths_block_and_admissions_waive',
    'test_fresh_mint_outside_block_and_missing_block_fail_safe',
    'test_tier_increase_flags_and_refuted_deletion_blocks',
    'test_custody_blocks_a_non_custodian_card_touch',
    'test_excluded_prefixes_are_explicit_and_never_admit_other_paths',
    'test_research_is_exempt_from_custody_but_theory_approaches_are_not',
    'test_research_pages_do_not_mint_claim_ids',
    'test_precommit_screens_every_changed_non_deleted_file',
]


def git(cwd: pathlib.Path, *args: str) -> subprocess.CompletedProcess:
    """Run git in ``cwd``, isolated from machine-global config."""
    env = dict(os.environ)
    env['GIT_CONFIG_GLOBAL'] = os.devnull
    env['GIT_CONFIG_SYSTEM'] = os.devnull
    result = subprocess.run(
        ['git', '-c', 'user.name=t', '-c', 'user.email=t@t', *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        env=env,
    )
    assert result.returncode == 0, (args, result.stdout, result.stderr)
    return result


@pytest.fixture
def repo(tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> pathlib.Path:
    """Build a two-branch scratch repository with a minimal corpus.

    ``main`` holds one claim and a current ledger; the ``lane`` branch
    is ready for candidate work. The heavy C6/baseline battery legs
    (wiki lint, reflint, display-gate, pytest, pre-commit) are stubbed
    green — the screen's own check logic is the subject under test.
    """
    write_claim(tmp_path / 'collatz', 'wall', 1, 'first')
    write_page(tmp_path / 'wiki' / 'anatomy.md', '# anatomy')
    write_ledger(tmp_path / 'collatz')
    git(tmp_path, 'init', '-q', '-b', 'main')
    git(tmp_path, 'add', '-A')
    git(tmp_path, 'commit', '-qm', 'seed')
    git(tmp_path, 'branch', 'lane')
    # stub the external battery legs green; the ledger legs stay real
    monkeypatch.setattr(
        tools.core.screen,
        '_run_tool',
        lambda name, *args, cwd: subprocess.CompletedProcess(
            args=(name, *args), returncode=0, stdout='', stderr=''
        ),
    )
    return tmp_path


def lane_commit(repo: pathlib.Path, message: str) -> None:
    """Commit the working tree onto the ``lane`` branch."""
    git(repo, 'checkout', '-q', 'lane')
    git(repo, 'add', '-A')
    git(repo, 'commit', '-qm', message)
    git(repo, 'checkout', '-q', 'main')


def test_clean_candidate_passes_every_check(repo: pathlib.Path) -> None:
    """Test that an in-docket candidate with a fresh mint in block passes."""
    git(repo, 'checkout', '-q', 'lane')
    write_claim(repo / 'collatz', 'wall', 2, 'second')
    write_ledger(repo / 'collatz')
    lane_commit(repo, 'mint L2')
    result = run_screen(
        repo,
        owner='wall',
        docket='collatz/theory/wall',
        target='main',
        candidate='lane',
        id_block='2:5',
        custody=('collatz/theory/wall=wall',),
    )
    assert result.exit_code == 0, result.lines
    assert any('[PASS] C1 scope' in line for line in result.lines)
    assert any('[PASS] C3 ids' in line and '1 mint(s)' in line for line in result.lines)
    assert any('FINAL: PASS' in line for line in result.lines)


def test_out_of_docket_paths_block_and_admissions_waive(
    repo: pathlib.Path,
) -> None:
    """Test C1 blocking on foreign paths and the recorded-waiver mechanism."""
    git(repo, 'checkout', '-q', 'lane')
    write_page(repo / 'collatz' / 'theory' / 'g1_tower' / 'stray.md', '# stray')
    lane_commit(repo, 'stray write')
    # unwaived: the foreign path blocks
    result = run_screen(
        repo,
        owner='wall',
        docket='collatz/theory/wall',
        target='main',
        candidate='lane',
        custody=('collatz/theory/wall=wall',),
    )
    assert result.exit_code == 1
    assert any(
        '[BLOCK] C1 scope' in line and 'collatz/theory/g1_tower/stray.md' in line
        for line in result.lines
    )
    # a recorded admission converts the finding into a WAIVED verdict line
    result = run_screen(
        repo,
        owner='wall',
        docket='collatz/theory/wall',
        target='main',
        candidate='lane',
        custody=('collatz/theory/wall=wall',),
        admissions=(
            Admission(
                check='C1',
                path='collatz/theory/g1_tower/stray.md',
                warrant='captain ruled the stray in (radio ABC123)',
            ),
        ),
    )
    assert result.exit_code == 0, result.lines
    assert any(
        '[WAIVED] C1' in line and 'captain ruled' in line for line in result.lines
    )
    assert any('FINAL: PASS' in line for line in result.lines)


def test_fresh_mint_outside_block_and_missing_block_fail_safe(
    repo: pathlib.Path,
) -> None:
    """Test the block-bounds law: out-of-block mints and no-block both block."""
    git(repo, 'checkout', '-q', 'lane')
    write_claim(repo / 'collatz', 'wall', 9, 'ninth')
    write_ledger(repo / 'collatz')
    lane_commit(repo, 'mint L9')
    # outside the allocated block
    result = run_screen(
        repo,
        owner='wall',
        docket='collatz/theory/wall',
        target='main',
        candidate='lane',
        id_block='2:5',
        custody=('collatz/theory/wall=wall',),
    )
    assert result.exit_code == 1
    assert any('outside allocated block 2:5' in line for line in result.lines)
    # no block given: unverifiable fails safe to BLOCK, never a silent pass
    result = run_screen(
        repo,
        owner='wall',
        docket='collatz/theory/wall',
        target='main',
        candidate='lane',
        custody=('collatz/theory/wall=wall',),
    )
    assert result.exit_code == 1
    assert any('UNVERIFIABLE' in line for line in result.lines)


def test_tier_increase_flags_and_refuted_deletion_blocks(
    repo: pathlib.Path,
) -> None:
    """Test C4 flagging a tier move and C7 blocking refuted-card removal."""
    # land a refuted claim on main first
    write_claim(repo / 'collatz', 'wall', 3, 'third', status='refuted')
    write_ledger(repo / 'collatz')
    git(repo, 'add', '-A')
    git(repo, 'commit', '-qm', 'refuted L3')
    git(repo, 'checkout', '-q', 'lane')
    git(repo, 'merge', '-q', 'main')
    # the lane proves L1 at tier 1 and deletes the refuted card
    index = repo / 'collatz' / 'theory' / 'wall' / 'L1_first' / '_index.md'
    index.write_text(
        index.read_text(encoding='utf-8').replace(
            'status: open', 'status: proved\ntier: 1'
        ),
        encoding='utf-8',
    )
    subprocess.run(
        ['rm', '-r', str(repo / 'collatz' / 'theory' / 'wall' / 'L3_third')], check=True
    )
    write_ledger(repo / 'collatz')
    lane_commit(repo, 'tier move and deletion')
    result = run_screen(
        repo,
        owner='wall',
        docket='collatz/theory/wall',
        target='main',
        candidate='lane',
        custody=('collatz/theory/wall=wall',),
    )
    assert result.exit_code == 1
    assert any(
        '[FLAG] C4 tiers' in line and 'tier 0 -> 1' in line for line in result.lines
    )
    assert any(
        '[BLOCK] C7 refuted' in line and 'refuted card deleted' in line
        for line in result.lines
    )


def test_custody_blocks_a_non_custodian_card_touch(repo: pathlib.Path) -> None:
    """Test C2 blocking a custodial claim edit by another contributor."""
    git(repo, 'checkout', '-q', 'lane')
    index = repo / 'collatz' / 'theory' / 'wall' / 'L1_first' / '_index.md'
    index.write_text(
        index.read_text(encoding='utf-8') + '\nEdited prose.\n', encoding='utf-8'
    )
    write_ledger(repo / 'collatz')
    lane_commit(repo, 'custody touch')
    result = run_screen(
        repo,
        owner='g0',
        docket='collatz/theory/wall',
        target='main',
        candidate='lane',
        custody=('collatz/theory/wall=g2p',),
    )
    assert result.exit_code == 1
    assert any('[BLOCK] C2 custody' in line for line in result.lines)


def test_excluded_prefixes_are_explicit_and_never_admit_other_paths(
    repo: pathlib.Path,
) -> None:
    """Test that only explicitly excluded paths leave the screened delta."""
    git(repo, 'checkout', '-q', 'lane')
    estate = repo / '.fractal' / 'main.lane' / 'memory' / 'notes.md'
    estate.parent.mkdir(parents=True)
    estate.write_text('estate scratch\n', encoding='utf-8')
    lane_commit(repo, 'estate write')
    # No implicit harness exemption: an unrequested estate write blocks.
    result = run_screen(
        repo,
        owner='wall',
        docket='collatz/theory/wall',
        target='main',
        candidate='lane',
        custody=('collatz/theory/wall=wall',),
    )
    assert result.exit_code == 1, result.lines
    assert any('[BLOCK] C1 scope' in line for line in result.lines)
    # An explicit prefix excludes the estate, with its scope and count disclosed.
    result = run_screen(
        repo,
        owner='wall',
        docket='collatz/theory/wall',
        target='main',
        candidate='lane',
        custody=('collatz/theory/wall=wall',),
        exclude_prefix=('.fractal/',),
    )
    assert result.exit_code == 0, result.lines
    assert any(
        '1 path(s) excluded under prefixes: .fractal/' in line for line in result.lines
    )
    assert any('[PASS] C1 scope' in line for line in result.lines)
    # a stray beside the estate still blocks: exclusion is per path, not per lane
    git(repo, 'checkout', '-q', 'lane')
    write_page(repo / 'collatz' / 'theory' / 'g1_tower' / 'stray.md', '# stray')
    write_page(repo / '.fractal-looking' / 'stray.md', '# another stray')
    lane_commit(repo, 'stray beside the estate')
    result = run_screen(
        repo,
        owner='wall',
        docket='collatz/theory/wall',
        target='main',
        candidate='lane',
        custody=('collatz/theory/wall=wall',),
        exclude_prefix=('.fractal/',),
    )
    assert result.exit_code == 1
    assert any(
        '[BLOCK] C1 scope' in line and 'collatz/theory/g1_tower/stray.md' in line
        for line in result.lines
    )
    assert any(
        '[BLOCK] C1 scope' in line and '.fractal-looking/stray.md' in line
        for line in result.lines
    )


@pytest.mark.parametrize(
    ('path', 'blocked'),
    [
        ('collatz/research/wall/idea.md', False),
        ('collatz/theory/wall/L1_first/leads/idea.md', True),
    ],
)
def test_research_is_exempt_from_custody_but_theory_approaches_are_not(
    repo: pathlib.Path, path: str, blocked: bool
) -> None:
    """Test the research boundary replaces the old lead/route exemptions."""
    git(repo, 'checkout', '-q', 'lane')
    write_page(repo / path, '# Idea')
    lane_commit(repo, 'record an approach')
    result = run_screen(
        repo,
        owner='contributor',
        docket='collatz',
        target='main',
        candidate='lane',
        custody=('collatz=maintainer',),
    )
    assert ('C2' in result.blocks) is blocked, result.lines


def test_research_pages_do_not_mint_claim_ids(repo: pathlib.Path) -> None:
    """Test claim-id and tier checks only interpret theory claim pages."""
    git(repo, 'checkout', '-q', 'lane')
    write_claim(repo / 'collatz' / 'research', 'wall', 99, 'idea', tier=1)
    lane_commit(repo, 'research metadata')
    result = run_screen(
        repo,
        owner='contributor',
        docket='collatz/research',
        target='main',
        candidate='lane',
    )
    assert result.exit_code == 0, result.lines
    assert any('no fresh mints' in line for line in result.lines)
    assert any('[PASS] C4 tiers' in line for line in result.lines)


def test_precommit_screens_every_changed_non_deleted_file(
    repo: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Test later batches can fail screening and deleted files are omitted."""
    write_page(repo / 'wiki' / 'deleted.md', '# Delete me')
    git(repo, 'add', '-A')
    git(repo, 'commit', '-qm', 'old page')
    git(repo, 'checkout', '-q', 'lane')
    git(repo, 'merge', '-q', 'main')
    (repo / 'wiki' / 'deleted.md').unlink()
    expected = set()
    for index in range(205):
        path = f'wiki/page_{index:03d}.md'
        write_page(repo / path, f'# Page {index}')
        expected.add(path)
    lane_commit(repo, 'many pages')
    batches = []

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        failed = False
        if name == 'pre-commit':
            assert args[:2] == ('run', '--files')
            batches.append(args[2:])
            failed = 'wiki/page_204.md' in args
        return subprocess.CompletedProcess(
            args=(name, *args),
            returncode=int(failed),
            stdout='bad final page' if failed else '',
            stderr='',
        )

    monkeypatch.setattr(tools.core.screen, '_run_tool', runner)
    result = run_screen(
        repo,
        owner='contributor',
        docket='wiki',
        target='main',
        candidate='lane',
    )
    covered = [path for batch in batches for path in batch]
    assert len(batches) == 2
    assert set(covered) == expected
    assert len(covered) == len(expected)
    assert 'C6' in result.blocks, result.lines
    assert any('bad final page' in line for line in result.lines)
