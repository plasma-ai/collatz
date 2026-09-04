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
    'test_estate_paths_are_set_aside_and_a_foreign_estate_never_admits_others',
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
def repo(
    tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> pathlib.Path:
    """Build a two-branch scratch repository with a minimal corpus.

    ``main`` holds one claim and a current ledger; the ``lane`` branch
    is ready for candidate work. The heavy C6/baseline battery legs
    (wiki lint, reflint, display-gate, pytest, pre-commit) are stubbed
    green — the screen's own check logic is the subject under test.
    """
    write_claim(tmp_path / 'math', 'wall', 1, 'first')
    write_page(tmp_path / 'wiki' / 'anatomy.md', '# anatomy')
    write_ledger(tmp_path / 'math')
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
    write_claim(repo / 'math', 'wall', 2, 'second')
    write_ledger(repo / 'math')
    lane_commit(repo, 'mint L2')
    result = run_screen(
        repo,
        owner='wall',
        docket='math/wall',
        target='main',
        candidate='lane',
        id_block='2:5',
        custody=('math/wall=wall',),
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
    write_page(repo / 'math' / 'g1_tower' / 'stray.md', '# stray')
    lane_commit(repo, 'stray write')
    # unwaived: the foreign path blocks
    result = run_screen(
        repo,
        owner='wall',
        docket='math/wall',
        target='main',
        candidate='lane',
        custody=('math/wall=wall',),
    )
    assert result.exit_code == 1
    assert any(
        '[BLOCK] C1 scope' in line and 'math/g1_tower/stray.md' in line
        for line in result.lines
    )
    # a recorded admission converts the finding into a WAIVED verdict line
    result = run_screen(
        repo,
        owner='wall',
        docket='math/wall',
        target='main',
        candidate='lane',
        custody=('math/wall=wall',),
        admissions=(
            Admission(
                check='C1',
                path='math/g1_tower/stray.md',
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
    write_claim(repo / 'math', 'wall', 9, 'ninth')
    write_ledger(repo / 'math')
    lane_commit(repo, 'mint L9')
    # outside the allocated block
    result = run_screen(
        repo,
        owner='wall',
        docket='math/wall',
        target='main',
        candidate='lane',
        id_block='2:5',
        custody=('math/wall=wall',),
    )
    assert result.exit_code == 1
    assert any('outside allocated block 2:5' in line for line in result.lines)
    # no block given: unverifiable fails safe to BLOCK, never a silent pass
    result = run_screen(
        repo,
        owner='wall',
        docket='math/wall',
        target='main',
        candidate='lane',
        custody=('math/wall=wall',),
    )
    assert result.exit_code == 1
    assert any('UNVERIFIABLE' in line for line in result.lines)


def test_tier_increase_flags_and_refuted_deletion_blocks(
    repo: pathlib.Path,
) -> None:
    """Test C4 flagging a tier move and C7 blocking refuted-card removal."""
    # land a refuted claim on main first
    write_claim(repo / 'math', 'wall', 3, 'third', status='refuted')
    write_ledger(repo / 'math')
    git(repo, 'add', '-A')
    git(repo, 'commit', '-qm', 'refuted L3')
    git(repo, 'checkout', '-q', 'lane')
    git(repo, 'merge', '-q', 'main')
    # the lane proves L1 at tier 1 and deletes the refuted card
    index = repo / 'math' / 'wall' / 'L1_first' / '_index.md'
    index.write_text(
        index.read_text(encoding='utf-8').replace(
            'status: open', 'status: proved\ntier: 1'
        ),
        encoding='utf-8',
    )
    subprocess.run(
        ['rm', '-r', str(repo / 'math' / 'wall' / 'L3_third')], check=True
    )
    write_ledger(repo / 'math')
    lane_commit(repo, 'tier move and deletion')
    result = run_screen(
        repo,
        owner='wall',
        docket='math/wall',
        target='main',
        candidate='lane',
        custody=('math/wall=wall',),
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
    """Test C2 blocking a custodial card edit while ladder filings pass."""
    git(repo, 'checkout', '-q', 'lane')
    index = repo / 'math' / 'wall' / 'L1_first' / '_index.md'
    index.write_text(
        index.read_text(encoding='utf-8') + '\nEdited prose.\n', encoding='utf-8'
    )
    write_ledger(repo / 'math')
    lane_commit(repo, 'custody touch')
    result = run_screen(
        repo,
        owner='g0',
        docket='math/wall',
        target='main',
        candidate='lane',
        custody=('math/wall=g2p',),
    )
    assert result.exit_code == 1
    assert any('[BLOCK] C2 custody' in line for line in result.lines)


def test_estate_paths_are_set_aside_and_a_foreign_estate_never_admits_others(
    repo: pathlib.Path,
) -> None:
    """Test that estate paths leave the delta while a stray beside them blocks."""
    git(repo, 'checkout', '-q', 'lane')
    estate = repo / '.fractal' / 'main.lane' / 'memory' / 'notes.md'
    estate.parent.mkdir(parents=True)
    estate.write_text('estate scratch\n', encoding='utf-8')
    lane_commit(repo, 'estate write')
    # the estate alone: excluded from the delta, C1 passes, and the count is said
    result = run_screen(
        repo,
        owner='wall',
        docket='math/wall',
        target='main',
        candidate='lane',
        custody=('math/wall=wall',),
    )
    assert result.exit_code == 0, result.lines
    assert any('1 estate path(s) excluded' in line for line in result.lines)
    assert any('[PASS] C1 scope' in line for line in result.lines)
    # a stray beside the estate still blocks: exclusion is per path, not per lane
    git(repo, 'checkout', '-q', 'lane')
    write_page(repo / 'math' / 'g1_tower' / 'stray.md', '# stray')
    lane_commit(repo, 'stray beside the estate')
    result = run_screen(
        repo,
        owner='wall',
        docket='math/wall',
        target='main',
        candidate='lane',
        custody=('math/wall=wall',),
    )
    assert result.exit_code == 1
    assert any(
        '[BLOCK] C1 scope' in line and 'math/g1_tower/stray.md' in line
        for line in result.lines
    )
