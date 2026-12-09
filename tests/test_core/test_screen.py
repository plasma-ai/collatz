"""Test the ``tools.core.screen`` module."""

from __future__ import annotations

import json
import os
import pathlib
import shutil
import subprocess
import sys

import pytest

import tools.core.screen
from tools.constants import MATH_DIR, TOOLING_PATHS, WIKI_ROOTS
from tools.core.ledger import stale_views, write_views
from tools.core.screen import Admission, run_screen

from .._helpers import run_git, write_claim, write_page

__all__ = [
    'test_clean_candidate_passes_every_check',
    'test_out_of_docket_paths_block_and_admissions_waive',
    'test_fresh_mint_outside_block_and_missing_block_fail_safe',
    'test_invalid_id_blocks_fail_before_git',
    'test_malformed_candidate_metadata_blocks_with_a_complete_record',
    'test_baseline_failures_report_bounded_diagnostics',
    'test_baseline_lints_every_wiki_root',
    'test_c6_emits_one_verdict_and_preserves_owed_legs',
    'test_precommit_screens_only_the_paths_its_configuration_covers',
    'test_c6_enumeration_failure_blocks_without_running_hooks',
    'test_c6_unreadable_precommit_configuration_blocks_without_running_hooks',
    'test_c6_lints_every_present_wiki_root',
    'test_c6_blocks_on_a_stale_wikilink_note',
    'test_c6_blocks_a_stale_cross_root_link_in_an_untouched_root',
    'test_tier_increase_flags_and_refuted_deletion_blocks',
    'test_a_refuted_status_flip_blocks_and_a_mint_above_tier_zero_flags',
    'test_quoted_claim_fields_read_as_the_ledger_reads_them',
    'test_a_moved_claim_folder_is_judged_as_an_edit_of_its_card',
    'test_custody_blocks_a_non_custodian_card_touch',
    'test_excluded_prefixes_are_explicit_and_never_admit_other_paths',
    'test_research_is_exempt_from_custody_but_theory_approaches_are_not',
    'test_research_pages_do_not_mint_claim_ids',
    'test_precommit_screens_every_changed_non_deleted_file',
    'test_precommit_does_not_follow_committed_symlinks',
    'test_python_surface_changes_run_the_relocated_suite',
    'test_python_metadata_changes_flag_environment_validation',
    'test_screen_runs_the_candidate_cli_from_its_own_checkout',
    'test_screen_reloads_same_size_same_mtime_source',
    'test_screen_uses_each_checkouts_own_ledger_generator',
]


#: a clean ``wiki lint --json`` report
_CLEAN_LINT = json.dumps(
    {'issues': [], 'notes': [], 'summary': {'issues': 0, 'notes': 0}}
)


def lint_stdout(name: str, *args: str) -> str:
    """Return the clean lint report for a ``wiki lint`` call, else nothing."""
    return _CLEAN_LINT if (name, *args[:1]) == ('wiki', 'lint') else ''


def stale_lint(text: str) -> str:
    """Return a ``wiki lint --json`` report with one stale-link note beside an advisory one."""
    advisory = {'severity': 'note', 'kind': 'desc_long', 'text': 'advisory note'}
    stale = {'severity': 'note', 'kind': 'link_stale', 'text': text}
    return json.dumps(
        {'issues': [], 'notes': [advisory, stale], 'summary': {'issues': 0, 'notes': 2}}
    )


@pytest.fixture
def repo(tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> pathlib.Path:
    """Build a two-branch scratch repository with a minimal corpus.

    ``main`` holds one claim and a current ledger; the ``lane`` branch
    is ready for candidate work. The heavy C6/baseline battery legs
    (wiki lint, reflint, display-gate, pytest, pre-commit) are stubbed
    green — the screen's own check logic is the subject under test.
    """
    write_claim(tmp_path / 'wiki', 'wall', 1, 'first')
    write_page(tmp_path / 'docs' / 'anatomy.md', '# anatomy')
    write_page(
        tmp_path / '.pre-commit-config.yaml',
        'exclude: ^wiki/|^lean/(?!scripts/.*\\.sh$)',
        'repos: []',
    )
    write_views(tmp_path / 'wiki')
    run_git(tmp_path, 'init', '-q', '-b', 'main')
    run_git(tmp_path, 'add', '-A')
    run_git(tmp_path, 'commit', '-qm', 'seed')
    run_git(tmp_path, 'branch', 'lane')

    # stub the external battery legs green; the fixture ledger legs stay real
    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        stale = []
        if name == 'collatz' and args[0] == 'ledger':
            try:
                if '--check' in args:
                    stale = stale_views(cwd / 'wiki')
                else:
                    write_views(cwd / 'wiki')
            except ValueError as e:
                stale = [str(e)]
        return subprocess.CompletedProcess(
            args=(name, *args),
            returncode=int(bool(stale)),
            stdout=', '.join(stale) or lint_stdout(name, *args),
            stderr='',
        )

    monkeypatch.setattr(tools.core.screen, '_run_tool', runner)
    return tmp_path


def lane_commit(repo: pathlib.Path, message: str) -> None:
    """Commit the working tree onto the ``lane`` branch."""
    run_git(repo, 'checkout', '-q', 'lane')
    run_git(repo, 'add', '-A')
    run_git(repo, 'commit', '-qm', message)
    run_git(repo, 'checkout', '-q', 'main')


def test_clean_candidate_passes_every_check(repo: pathlib.Path) -> None:
    """Test that an in-docket candidate with a fresh mint in block passes."""
    run_git(repo, 'checkout', '-q', 'lane')
    write_claim(repo / 'wiki', 'wall', 2, 'second')
    write_views(repo / 'wiki')
    lane_commit(repo, 'mint L2')
    result = run_screen(
        repo,
        owner='wall',
        docket='wiki/theory/wall',
        target='main',
        candidate='lane',
        id_block='2:5',
        custody=('wiki/theory/wall=wall',),
    )
    assert result.exit_code == 0, result.lines
    assert any('[PASS] C1 scope' in line for line in result.lines)
    assert any('[PASS] C3 ids' in line and '1 mint(s)' in line for line in result.lines)
    assert any('FINAL: PASS' in line for line in result.lines)


def test_out_of_docket_paths_block_and_admissions_waive(
    repo: pathlib.Path,
) -> None:
    """Test C1 blocking on foreign paths and the recorded-waiver mechanism."""
    run_git(repo, 'checkout', '-q', 'lane')
    write_page(repo / 'wiki' / 'theory' / 'g1_tower' / 'stray.md', '# stray')
    lane_commit(repo, 'stray write')
    # unwaived: the foreign path blocks
    result = run_screen(
        repo,
        owner='wall',
        docket='wiki/theory/wall',
        target='main',
        candidate='lane',
        custody=('wiki/theory/wall=wall',),
    )
    assert result.exit_code == 1
    assert any(
        '[BLOCK] C1 scope' in line and 'wiki/theory/g1_tower/stray.md' in line
        for line in result.lines
    )
    # a recorded admission converts the finding into a WAIVED verdict line
    result = run_screen(
        repo,
        owner='wall',
        docket='wiki/theory/wall',
        target='main',
        candidate='lane',
        custody=('wiki/theory/wall=wall',),
        admissions=(
            Admission(
                check='C1',
                path='wiki/theory/g1_tower/stray.md',
                warrant='stray admitted by a recorded ruling',
            ),
        ),
    )
    assert result.exit_code == 0, result.lines
    assert any(
        '[WAIVED] C1' in line and 'stray admitted' in line for line in result.lines
    )
    assert any('FINAL: PASS' in line for line in result.lines)


def test_fresh_mint_outside_block_and_missing_block_fail_safe(
    repo: pathlib.Path,
) -> None:
    """Test the block-bounds law: out-of-block mints and no-block both block."""
    run_git(repo, 'checkout', '-q', 'lane')
    write_claim(repo / 'wiki', 'wall', 9, 'ninth')
    write_views(repo / 'wiki')
    lane_commit(repo, 'mint L9')
    # outside the allocated block
    result = run_screen(
        repo,
        owner='wall',
        docket='wiki/theory/wall',
        target='main',
        candidate='lane',
        id_block='2:5',
        custody=('wiki/theory/wall=wall',),
    )
    assert result.exit_code == 1
    assert any('outside allocated block 2:5' in line for line in result.lines)
    # no block given: unverifiable fails safe to BLOCK, never a silent pass
    result = run_screen(
        repo,
        owner='wall',
        docket='wiki/theory/wall',
        target='main',
        candidate='lane',
        custody=('wiki/theory/wall=wall',),
    )
    assert result.exit_code == 1
    assert any('UNVERIFIABLE' in line for line in result.lines)


@pytest.mark.parametrize('id_block', ['', '1', '1:2:3', '3:1', 'x:2'])
def test_invalid_id_blocks_fail_before_git(
    tmp_path: pathlib.Path, id_block: str
) -> None:
    """Test core allocation preflight precedes Git even outside a repository."""
    with pytest.raises(ValueError, match='--id-block'):
        run_screen(
            tmp_path,
            owner='wall',
            docket='wiki/theory/wall',
            target='main',
            candidate='lane',
            id_block=id_block,
        )
    assert not list(tmp_path.iterdir())


@pytest.mark.parametrize(
    ('added', 'field', 'value', 'check'),
    [
        (True, 'id', 'broken', 'C3'),
        (True, 'id', 'Q2', 'C3'),
        (False, 'id', 'broken', 'C3'),
        (True, 'tier', 'one', 'C5'),
        (False, 'tier', 'one', 'C5'),
    ],
)
def test_malformed_candidate_metadata_blocks_with_a_complete_record(
    repo: pathlib.Path, added: bool, field: str, value: str, check: str
) -> None:
    """Test malformed new and edited claim fields yield BLOCK and cleanup."""
    if added:
        folder = write_claim(repo / 'wiki', 'wall', 2, 'second')
    else:
        folder = repo / 'wiki' / 'theory' / 'wall' / 'L1_first'
    index = folder / '_index.md'
    content = index.read_text(encoding='utf-8')
    if field == 'id':
        content = content.replace('id: L2' if added else 'id: L1', f'id: {value}')
    else:
        content = content.replace('status: open', f'status: open\ntier: {value}')
    index.write_text(content, encoding='utf-8')
    lane_commit(repo, 'malformed candidate metadata')
    result = run_screen(
        repo,
        owner='wall',
        docket='wiki/theory/wall',
        target='main',
        candidate='lane',
        id_block='2:5',
    )
    assert result.exit_code == 1, result.lines
    assert check in result.blocks
    assert any('invalid' in line and value in line for line in result.lines)
    assert result.lines[-1].startswith('FINAL: BLOCK')
    assert (
        run_git(repo, 'worktree', 'list', '--porcelain').stdout.count('worktree ') == 1
    )


@pytest.mark.parametrize('leg', ['ledger', 'wiki', 'reflint'])
@pytest.mark.parametrize('stderr', ['', 'x' * 250 + '\n stderr-only failure'])
def test_baseline_failures_report_bounded_diagnostics(
    repo: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
    leg: str,
    stderr: str,
) -> None:
    """Test baseline errors retain stderr or exit codes and clean up worktrees."""

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        failed = (name == leg) or (name == 'collatz' and args[0] == leg)
        return subprocess.CompletedProcess(
            args=(name, *args),
            returncode=9 if failed else 0,
            stdout='' if failed else lint_stdout(name, *args),
            stderr=stderr if failed else '',
        )

    monkeypatch.setattr(tools.core.screen, '_run_tool', runner)
    result = run_screen(
        repo,
        owner='wall',
        docket='wiki/theory/wall',
        target='main',
        candidate='lane',
    )
    assert result.exit_code == 2, result.lines
    expected = 'stderr-only failure' if stderr else 'exit 9'
    assert any(expected in line for line in result.lines)
    assert not any('x' * 201 in line for line in result.lines)
    assert all('\n' not in line for line in result.lines)
    assert result.lines[-1].startswith('FINAL: BASELINE')
    assert not any('C6 gates' in line for line in result.lines)
    assert (
        run_git(repo, 'worktree', 'list', '--porcelain').stdout.count('worktree ') == 1
    )


def test_baseline_lints_every_wiki_root(
    repo: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Test a stale wikilink on the base outside the mathematics wiki fails the baseline."""
    original = tools.core.screen._run_tool
    stale = 'guide.md: Stale link [[absent]]'

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if args == ('lint', '--path', 'docs', '--json'):
            return subprocess.CompletedProcess((name, *args), 0, stale_lint(stale), '')
        return original(name, *args, cwd=cwd)

    monkeypatch.setattr(tools.core.screen, '_run_tool', runner)
    result = run_screen(
        repo,
        owner='wall',
        docket='wiki/theory/wall',
        target='main',
        candidate='lane',
    )
    assert result.exit_code == 2, result.lines
    assert any(f'lint docs: {stale}' in line for line in result.lines), result.lines
    assert result.lines[-1].startswith('FINAL: BASELINE')
    assert not any('C6 gates' in line for line in result.lines)


@pytest.mark.parametrize(
    ('failed_leg', 'returncode', 'lean', 'verdict'),
    [
        ('', 0, False, 'PASS'),
        ('', 0, True, 'FLAG'),
        ('pre-commit', 127, False, 'FLAG'),
        ('pre-commit', 127, True, 'FLAG'),
        ('wiki', 9, False, 'BLOCK'),
        ('reflint', 9, False, 'BLOCK'),
        ('display-gate', 9, True, 'BLOCK'),
        ('python', 9, False, 'BLOCK'),
        ('pre-commit', 9, True, 'BLOCK'),
    ],
)
def test_c6_emits_one_verdict_and_preserves_owed_legs(
    repo: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
    failed_leg: str,
    returncode: int,
    lean: bool,
    verdict: str,
) -> None:
    """Test C6 aggregates failures and flags once with BLOCK > FLAG > PASS."""
    write_page(repo / 'tools' / 'probe.py', 'candidate source')
    if lean:
        write_page(repo / 'lean' / 'probe.txt', 'candidate Lean input')
    lane_commit(repo, 'candidate gate inputs')
    original = tools.core.screen._run_tool

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        root = cwd.parent if cwd.name == 'tools' else cwd
        candidate = (root / 'tools' / 'probe.py').is_file()
        failed = (name == failed_leg) or (name == 'collatz' and args[0] == failed_leg)
        if candidate and failed:
            return subprocess.CompletedProcess(
                args=(name, *args),
                returncode=returncode,
                stdout='stdout context',
                stderr='stderr failure',
            )
        return original(name, *args, cwd=cwd)

    monkeypatch.setattr(tools.core.screen, '_run_tool', runner)
    result = run_screen(
        repo,
        owner='wall',
        docket='tools,lean',
        target='main',
        candidate='lane',
    )
    assert result.exit_code == (1 if verdict == 'BLOCK' else 0), result.lines
    c6 = [line for line in result.lines if 'C6 gates:' in line]
    assert len(c6) == 1, result.lines
    assert '\n' not in c6[0]
    assert c6[0].startswith(f'[{verdict}] C6 gates:')
    assert result.lines[-1].startswith(f'FINAL: {verdict}')
    if failed_leg:
        assert 'stdout context' in c6[0]
        assert 'stderr failure' in c6[0]
    if lean:
        assert 'Lean build + audit + self-test stamp + kernel replay required' in c6[0]
    if returncode == 127:
        assert 'pre-commit unavailable' in c6[0]
    assert (
        run_git(repo, 'worktree', 'list', '--porcelain').stdout.count('worktree ') == 1
    )


def test_precommit_screens_only_the_paths_its_configuration_covers(
    repo: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Test pre-commit screens only the paths the configuration's exclude leaves in."""
    run_git(repo, 'checkout', '-q', 'lane')
    write_page(repo / 'wiki' / 'research' / 'wall' / 'note.md', '# note')
    write_page(repo / 'lean' / 'Collatz' / 'Basic.lean', '-- lean')
    write_page(repo / 'lean' / 'scripts' / 'README.md', '# scripts')
    write_page(repo / 'lean' / 'scripts' / 'gate.sh', '#!/usr/bin/env bash')
    write_page(repo / 'docs' / 'probe.md', '# probe')
    lane_commit(repo, 'candidate across the excluded trees')
    original = tools.core.screen._run_tool
    covered = []

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if name == 'pre-commit':
            assert args[:2] == ('run', '--files')
            covered.extend(args[2:])
        return original(name, *args, cwd=cwd)

    monkeypatch.setattr(tools.core.screen, '_run_tool', runner)
    result = run_screen(
        repo,
        owner='contributor',
        docket='wiki/research,lean,docs',
        target='main',
        candidate='lane',
    )
    assert result.exit_code == 0, result.lines
    assert set(covered) == {'lean/scripts/gate.sh', 'docs/probe.md'}
    assert any('lean/ touched' in line for line in result.lines)


def test_c6_enumeration_failure_blocks_without_running_hooks(
    repo: pathlib.Path,
    tmp_path_factory: pytest.TempPathFactory,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test a failed Git inventory becomes C6 BLOCK and never weakens coverage."""
    write_page(repo / 'docs' / 'candidate.md', '# Candidate page')
    lane_commit(repo, 'candidate page')
    real_git = shutil.which('git')
    assert real_git is not None
    external = tmp_path_factory.mktemp('screen_git_failure')
    launcher = write_page(
        external / 'git',
        f'#!{sys.executable}',
        'import os',
        'import sys',
        'if sys.argv[1] == "ls-files":',
        '    print("enumeration denied", file=sys.stderr)',
        '    raise SystemExit(9)',
        f'os.execv({real_git!r}, [{real_git!r}, *sys.argv[1:]])',
    )
    launcher.chmod(0o755)
    monkeypatch.setenv('PATH', f'{external}{os.pathsep}{os.environ["PATH"]}')
    original = tools.core.screen._run_tool

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        assert name != 'pre-commit', 'Hooks require authoritative coverage.'
        return original(name, *args, cwd=cwd)

    monkeypatch.setattr(tools.core.screen, '_run_tool', runner)
    result = run_screen(
        repo,
        owner='wall',
        docket='docs',
        target='main',
        candidate='lane',
    )
    assert result.exit_code == 1, result.lines
    assert result.blocks == ['C6']
    c6 = [line for line in result.lines if 'C6 gates:' in line]
    assert len(c6) == 1, result.lines
    assert c6[0].startswith('[BLOCK] C6 gates: pre-commit working-file enumeration:')
    assert 'enumeration denied' in c6[0]
    assert '\n' not in c6[0]
    assert result.lines[-1].startswith('FINAL: BLOCK')
    assert (
        run_git(repo, 'worktree', 'list', '--porcelain').stdout.count('worktree ') == 1
    )


def test_c6_unreadable_precommit_configuration_blocks_without_running_hooks(
    repo: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Test a malformed pre-commit configuration becomes C6 BLOCK, not an abort."""
    run_git(repo, 'checkout', '-q', 'lane')
    write_page(repo / '.pre-commit-config.yaml', 'repos: [', '  ' + 'a' * 250)
    lane_commit(repo, 'malformed pre-commit configuration')
    original = tools.core.screen._run_tool

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        assert name != 'pre-commit', 'Hooks require a readable configuration.'
        return original(name, *args, cwd=cwd)

    monkeypatch.setattr(tools.core.screen, '_run_tool', runner)
    result = run_screen(
        repo,
        owner='wall',
        docket='docs',
        target='main',
        candidate='lane',
    )
    assert result.exit_code == 1, result.lines
    assert 'C6' in result.blocks
    c6 = [line for line in result.lines if 'C6 gates:' in line]
    assert len(c6) == 1, result.lines
    assert c6[0].startswith(
        '[BLOCK] C6 gates: pre-commit configuration: unreadable .pre-commit-config.yaml:'
    )
    assert c6[0].endswith(' ...')
    assert '\n' not in c6[0]
    assert result.lines[-1].startswith('FINAL: BLOCK')


@pytest.mark.parametrize('wiki_root', [r for r in WIKI_ROOTS if r != MATH_DIR])
def test_c6_lints_every_present_wiki_root(
    repo: pathlib.Path, monkeypatch: pytest.MonkeyPatch, wiki_root: str
) -> None:
    """Test C6 runs wiki lint on every wiki root present, touched or not."""
    write_page(repo / wiki_root / 'probe.md', '# probe')
    lane_commit(repo, 'candidate wiki page')
    original = tools.core.screen._run_tool
    linted = []

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        # the rehearsed candidate is the tree holding the probe page
        candidate = (cwd / wiki_root / 'probe.md').is_file()
        if candidate and name == 'wiki' and args[:2] == ('lint', '--path'):
            linted.append(args[2])
        return original(name, *args, cwd=cwd)

    monkeypatch.setattr(tools.core.screen, '_run_tool', runner)
    result = run_screen(
        repo,
        owner='contributor',
        docket=wiki_root,
        target='main',
        candidate='lane',
    )
    assert result.exit_code == 0, result.lines
    present = {MATH_DIR, 'docs', wiki_root}
    assert linted == [root for root in WIKI_ROOTS if root in present]


def test_c6_blocks_on_a_stale_wikilink_note(
    repo: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Test C6 blocks on a stale wikilink though wiki lint reports it as a note."""
    write_page(repo / 'docs' / 'guide.md', '# guide', '', 'See [[absent]].')
    lane_commit(repo, 'candidate page with a stale link')
    original = tools.core.screen._run_tool
    stale = 'guide.md: Stale link [[absent]]'

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        # the candidate's docs/ root carries the stale link; the base lints clean
        candidate = (cwd / 'docs' / 'guide.md').is_file()
        if candidate and args == ('lint', '--path', 'docs', '--json'):
            return subprocess.CompletedProcess((name, *args), 0, stale_lint(stale), '')
        return original(name, *args, cwd=cwd)

    monkeypatch.setattr(tools.core.screen, '_run_tool', runner)
    result = run_screen(
        repo,
        owner='contributor',
        docket='docs',
        target='main',
        candidate='lane',
    )
    assert result.blocks == ['C6'], result.lines
    c6 = [line for line in result.lines if 'C6 gates:' in line]
    assert c6 == [f'[BLOCK] C6 gates: lint docs: {stale}'], result.lines


def test_c6_blocks_a_stale_cross_root_link_in_an_untouched_root(
    repo: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Test a mathematics-only candidate deleting a page a library card links to blocks C6.

    The wiki tool reports a stale cross-root link on the root holding the
    linking page, so C6 lints library/ although the candidate never touches it.
    """
    # main holds a research note and a library card linking to it
    write_page(repo / 'wiki' / 'research' / 'note.md', '# note')
    write_page(
        repo / 'library' / 'paper' / '_index.md',
        '# paper',
        '',
        'See [[../wiki/research/note]].',
    )
    run_git(repo, 'add', '-A')
    run_git(repo, 'commit', '-qm', 'note and card')
    run_git(repo, 'checkout', '-q', 'lane')
    run_git(repo, 'merge', '-q', 'main')
    # the candidate deletes the note and touches nothing else
    (repo / 'wiki' / 'research' / 'note.md').unlink()
    lane_commit(repo, 'delete the note')
    original = tools.core.screen._run_tool
    stale = 'paper/_index.md: Stale link [[../wiki/research/note]]'

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        # the wiki tool reports the missing note on the card's root
        missing = not (cwd / 'wiki' / 'research' / 'note.md').is_file()
        if missing and args == ('lint', '--path', 'library', '--json'):
            return subprocess.CompletedProcess((name, *args), 0, stale_lint(stale), '')
        return original(name, *args, cwd=cwd)

    monkeypatch.setattr(tools.core.screen, '_run_tool', runner)
    result = run_screen(
        repo,
        owner='contributor',
        docket='wiki/research',
        target='main',
        candidate='lane',
    )
    assert result.blocks == ['C6'], result.lines
    c6 = [line for line in result.lines if 'C6 gates:' in line]
    assert c6 == [f'[BLOCK] C6 gates: lint library: {stale}'], result.lines


def test_tier_increase_flags_and_refuted_deletion_blocks(
    repo: pathlib.Path,
) -> None:
    """Test C4 flagging a tier move and C7 blocking refuted-card removal."""
    # land a refuted claim on main first
    write_claim(repo / 'wiki', 'wall', 3, 'third', status='refuted', tier=0)
    write_views(repo / 'wiki')
    run_git(repo, 'add', '-A')
    run_git(repo, 'commit', '-qm', 'refuted L3')
    run_git(repo, 'checkout', '-q', 'lane')
    run_git(repo, 'merge', '-q', 'main')
    # the lane proves L1 at tier 1 and deletes the refuted card
    index = repo / 'wiki' / 'theory' / 'wall' / 'L1_first' / '_index.md'
    index.write_text(
        index.read_text(encoding='utf-8').replace(
            'status: open', 'status: proved\ntier: 1'
        ),
        encoding='utf-8',
    )
    subprocess.run(
        ['rm', '-r', str(repo / 'wiki' / 'theory' / 'wall' / 'L3_third')], check=True
    )
    write_views(repo / 'wiki')
    lane_commit(repo, 'tier move and deletion')
    result = run_screen(
        repo,
        owner='wall',
        docket='wiki/theory/wall',
        target='main',
        candidate='lane',
        custody=('wiki/theory/wall=wall',),
    )
    assert result.exit_code == 1
    assert any(
        '[FLAG] C4 tiers' in line and 'tier 0 -> 1' in line for line in result.lines
    )
    assert any(
        '[BLOCK] C7 refuted' in line and 'refuted card deleted' in line
        for line in result.lines
    )


def test_a_refuted_status_flip_blocks_and_a_mint_above_tier_zero_flags(
    repo: pathlib.Path,
) -> None:
    """Test C7 blocking a refuted card's status flip and C4 flagging a mint above tier 0."""
    # land a refuted claim on main first
    write_claim(repo / 'wiki', 'wall', 3, 'third', status='refuted', tier=0)
    write_views(repo / 'wiki')
    run_git(repo, 'add', '-A')
    run_git(repo, 'commit', '-qm', 'refuted L3')
    run_git(repo, 'checkout', '-q', 'lane')
    run_git(repo, 'merge', '-q', 'main')
    # the lane flips the refuted card to proved and mints L4 at tier 1
    index = repo / 'wiki' / 'theory' / 'wall' / 'L3_third' / '_index.md'
    index.write_text(
        index.read_text(encoding='utf-8').replace('status: refuted', 'status: proved'),
        encoding='utf-8',
    )
    write_claim(repo / 'wiki', 'wall', 4, 'fourth', status='proved', tier=1)
    write_views(repo / 'wiki')
    lane_commit(repo, 'status flip and a mint at tier 1')
    result = run_screen(
        repo,
        owner='wall',
        docket='wiki/theory/wall',
        target='main',
        candidate='lane',
        id_block='4:5',
        custody=('wiki/theory/wall=wall',),
    )
    assert result.exit_code == 1
    assert any(
        '[BLOCK] C7 refuted' in line
        and 'L3: refuted standing removed by status flip' in line
        for line in result.lines
    )
    assert any(
        '[FLAG] C4 tiers' in line and 'L4: fresh mint born at tier 1' in line
        for line in result.lines
    )


@pytest.mark.parametrize(
    ('edit', 'c7'),
    [
        ('delete', 'refuted card deleted'),
        ('flip', 'refuted standing removed by status flip'),
        ('strip', 'refuted standing removed by status flip'),
        ('prose', None),
    ],
)
def test_quoted_claim_fields_read_as_the_ledger_reads_them(
    repo: pathlib.Path, edit: str, c7: str | None
) -> None:
    """Test C3 and C7 read quoted id and status values as YAML resolves them."""
    # land a refuted claim on main, its id and status written as quoted scalars
    folder = write_claim(repo / 'wiki', 'wall', 3, 'third', status='refuted', tier=0)
    index = folder / '_index.md'
    index.write_text(
        index.read_text(encoding='utf-8')
        .replace('id: L3', 'id: "L3"')
        .replace('status: refuted', 'status: "refuted"'),
        encoding='utf-8',
    )
    write_views(repo / 'wiki')
    run_git(repo, 'add', '-A')
    run_git(repo, 'commit', '-qm', 'quoted refuted L3')
    run_git(repo, 'checkout', '-q', 'lane')
    run_git(repo, 'merge', '-q', 'main')
    # the lane deletes the card, flips it open, strips its claim fields or edits prose
    content = index.read_text(encoding='utf-8')
    if edit == 'delete':
        shutil.rmtree(folder)
    elif edit == 'flip':
        content = content.replace('status: "refuted"\ntier: 0', 'status: "open"')
        index.write_text(content, encoding='utf-8')
    elif edit == 'strip':
        kept = [
            line
            for line in content.split('\n')
            if not line.startswith(('id:', 'status:', 'tier:'))
        ]
        index.write_text('\n'.join(kept), encoding='utf-8')
    else:
        index.write_text(content + '\nEdited prose.\n', encoding='utf-8')
    # a stripped card cannot regenerate the views; C5 reports that drift
    if edit != 'strip':
        write_views(repo / 'wiki')
    lane_commit(repo, f'{edit} quoted refuted L3')
    result = run_screen(
        repo,
        owner='wall',
        docket='wiki/theory/wall',
        target='main',
        candidate='lane',
        custody=('wiki/theory/wall=wall',),
    )
    assert any('[PASS] C3 ids' in line for line in result.lines), result.lines
    if c7 is None:
        assert result.exit_code == 0, result.lines
        assert any('[PASS] C7 refuted' in line for line in result.lines)
    else:
        assert any(
            '[BLOCK] C7 refuted' in line and f'L3: {c7}' in line
            for line in result.lines
        ), result.lines


@pytest.mark.parametrize(
    ('edit', 'id_block', 'verdict'),
    [
        (None, None, None),
        (None, '2:5', None),
        (
            'flip',
            '2:5',
            '[BLOCK] C7 refuted: L3: refuted standing removed by status flip',
        ),
        ('raise', '2:5', '[FLAG] C4 tiers: L3: tier 1 -> 2'),
    ],
)
def test_a_moved_claim_folder_is_judged_as_an_edit_of_its_card(
    repo: pathlib.Path, edit: str | None, id_block: str | None, verdict: str | None
) -> None:
    """Test a claim folder moved within the delta is an edit, not a mint and a deletion."""
    # land a refuted tier-1 claim on main
    write_claim(repo / 'wiki', 'wall', 3, 'third', status='refuted', tier=1)
    write_views(repo / 'wiki')
    run_git(repo, 'add', '-A')
    run_git(repo, 'commit', '-qm', 'refuted L3')
    run_git(repo, 'checkout', '-q', 'lane')
    run_git(repo, 'merge', '-q', 'main')
    # the lane moves the claim folder into a subfolder of its area
    (repo / 'wiki' / 'theory' / 'wall' / 'sub').mkdir()
    run_git(repo, 'mv', 'wiki/theory/wall/L3_third', 'wiki/theory/wall/sub/L3_third')
    index = repo / 'wiki' / 'theory' / 'wall' / 'sub' / 'L3_third' / '_index.md'
    content = index.read_text(encoding='utf-8')
    if edit == 'flip':
        content = content.replace('status: refuted\ntier: 1', 'status: open')
    elif edit == 'raise':
        content = content.replace('tier: 1', 'tier: 2\nlean: Collatz.L3.refutation')
    index.write_text(content, encoding='utf-8')
    write_views(repo / 'wiki')
    lane_commit(repo, 'move L3')
    result = run_screen(
        repo,
        owner='wall',
        docket='wiki/theory/wall',
        target='main',
        candidate='lane',
        id_block=id_block,
        custody=('wiki/theory/wall=wall',),
    )
    assert any(
        '[PASS] C3 ids' in line and '(no fresh mints)' in line for line in result.lines
    ), result.lines
    if verdict is None:
        assert result.exit_code == 0, result.lines
        assert any('[PASS] C4 tiers' in line for line in result.lines)
        assert any('[PASS] C7 refuted' in line for line in result.lines)
    else:
        assert any(line.startswith(verdict) for line in result.lines), result.lines


def test_custody_blocks_a_non_custodian_card_touch(repo: pathlib.Path) -> None:
    """Test C2 blocking a custodial claim edit by another contributor."""
    run_git(repo, 'checkout', '-q', 'lane')
    index = repo / 'wiki' / 'theory' / 'wall' / 'L1_first' / '_index.md'
    index.write_text(
        index.read_text(encoding='utf-8') + '\nEdited prose.\n', encoding='utf-8'
    )
    write_views(repo / 'wiki')
    lane_commit(repo, 'custody touch')
    result = run_screen(
        repo,
        owner='g0',
        docket='wiki/theory/wall',
        target='main',
        candidate='lane',
        custody=('wiki/theory/wall=g2p',),
    )
    assert result.exit_code == 1
    assert any('[BLOCK] C2 custody' in line for line in result.lines)


def test_excluded_prefixes_are_explicit_and_never_admit_other_paths(
    repo: pathlib.Path,
) -> None:
    """Test that only explicitly excluded paths leave the screened delta."""
    run_git(repo, 'checkout', '-q', 'lane')
    estate = repo / '.worktrees' / 'main.lane' / 'memory' / 'notes.md'
    estate.parent.mkdir(parents=True)
    estate.write_text('estate scratch\n', encoding='utf-8')
    lane_commit(repo, 'estate write')
    # No implicit harness exemption: an unrequested estate write blocks.
    result = run_screen(
        repo,
        owner='wall',
        docket='wiki/theory/wall',
        target='main',
        candidate='lane',
        custody=('wiki/theory/wall=wall',),
    )
    assert result.exit_code == 1, result.lines
    assert any('[BLOCK] C1 scope' in line for line in result.lines)
    # An explicit prefix excludes the estate, with its scope and count disclosed.
    result = run_screen(
        repo,
        owner='wall',
        docket='wiki/theory/wall',
        target='main',
        candidate='lane',
        custody=('wiki/theory/wall=wall',),
        exclude_prefix=('.worktrees/',),
    )
    assert result.exit_code == 0, result.lines
    assert any(
        '1 path(s) excluded under prefixes: .worktrees/' in line
        for line in result.lines
    )
    assert any('[PASS] C1 scope' in line for line in result.lines)
    # a stray beside the estate still blocks: exclusion is per path, not per lane
    run_git(repo, 'checkout', '-q', 'lane')
    write_page(repo / 'wiki' / 'theory' / 'g1_tower' / 'stray.md', '# stray')
    write_page(repo / '.worktrees-looking' / 'stray.md', '# another stray')
    lane_commit(repo, 'stray beside the estate')
    result = run_screen(
        repo,
        owner='wall',
        docket='wiki/theory/wall',
        target='main',
        candidate='lane',
        custody=('wiki/theory/wall=wall',),
        exclude_prefix=('.worktrees/',),
    )
    assert result.exit_code == 1
    assert any(
        '[BLOCK] C1 scope' in line and 'wiki/theory/g1_tower/stray.md' in line
        for line in result.lines
    )
    assert any(
        '[BLOCK] C1 scope' in line and '.worktrees-looking/stray.md' in line
        for line in result.lines
    )


@pytest.mark.parametrize(
    ('path', 'blocked'),
    [
        ('wiki/research/wall/idea.md', False),
        ('wiki/theory/wall/L1_first/leads/idea.md', True),
    ],
)
def test_research_is_exempt_from_custody_but_theory_approaches_are_not(
    repo: pathlib.Path, path: str, blocked: bool
) -> None:
    """Test that research pages are exempt from custody while approach pages under a theory claim are not."""
    run_git(repo, 'checkout', '-q', 'lane')
    write_page(repo / path, '# Idea')
    lane_commit(repo, 'record an approach')
    result = run_screen(
        repo,
        owner='contributor',
        docket=MATH_DIR,
        target='main',
        candidate='lane',
        custody=(f'{MATH_DIR}=maintainer',),
    )
    assert ('C2' in result.blocks) is blocked, result.lines


def test_research_pages_do_not_mint_claim_ids(repo: pathlib.Path) -> None:
    """Test claim-id and tier checks only interpret theory claim pages."""
    run_git(repo, 'checkout', '-q', 'lane')
    write_claim(repo / 'wiki' / 'research', 'wall', 99, 'idea', tier=1)
    lane_commit(repo, 'research metadata')
    result = run_screen(
        repo,
        owner='contributor',
        docket='wiki/research',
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
    write_page(repo / 'docs' / 'deleted.md', '# Delete me')
    run_git(repo, 'add', '-A')
    run_git(repo, 'commit', '-qm', 'old page')
    run_git(repo, 'checkout', '-q', 'lane')
    run_git(repo, 'merge', '-q', 'main')
    (repo / 'docs' / 'deleted.md').unlink()
    expected = set()
    for index in range(205):
        path = f'docs/page_{index:03d}.md'
        write_page(repo / path, f'# Page {index}')
        expected.add(path)
    lane_commit(repo, 'many pages')
    batches = []

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        failed = False
        if name == 'pre-commit':
            assert args[:2] == ('run', '--files')
            batches.append(args[2:])
            failed = 'docs/page_204.md' in args
        return subprocess.CompletedProcess(
            args=(name, *args),
            returncode=int(failed),
            stdout='bad final page' if failed else lint_stdout(name, *args),
            stderr='',
        )

    monkeypatch.setattr(tools.core.screen, '_run_tool', runner)
    result = run_screen(
        repo,
        owner='contributor',
        docket='docs',
        target='main',
        candidate='lane',
    )
    covered = [path for batch in batches for path in batch]
    assert len(batches) == 2
    assert set(covered) == expected
    assert len(covered) == len(expected)
    assert 'C6' in result.blocks, result.lines
    assert any('bad final page' in line for line in result.lines)


def test_precommit_does_not_follow_committed_symlinks(
    repo: pathlib.Path,
    tmp_path_factory: pytest.TempPathFactory,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test committed symlinks cannot send external files to mutating hooks."""
    external = tmp_path_factory.mktemp('precommit_external')
    target = external / 'target.md'
    target.write_text('external content\n', encoding='utf-8')
    (repo / 'docs' / 'linked.md').symlink_to(target)
    write_page(repo / 'docs' / 'ordinary.md', '# Ordinary page')
    lane_commit(repo, 'add a symlink and an ordinary file')

    # run a formatter outside the checkout that writes every supplied file
    observed = external / 'observed.txt'
    formatter = external / 'precommit.py'
    write_page(
        formatter,
        'import pathlib',
        'import sys',
        'pathlib.Path(sys.argv[1]).write_text(',
        '    "\\n".join(sys.argv[2:]), encoding="utf-8")',
        'for name in sys.argv[2:]:',
        '    pathlib.Path(name).write_text("formatted\\n", encoding="utf-8")',
    )
    original = tools.core.screen._run_tool

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if name == 'pre-commit':
            assert args[:2] == ('run', '--files')
            return subprocess.run(
                [sys.executable, str(formatter), str(observed), *args[2:]],
                cwd=cwd,
                capture_output=True,
                text=True,
            )
        return original(name, *args, cwd=cwd)

    monkeypatch.setattr(tools.core.screen, '_run_tool', runner)
    result = run_screen(
        repo,
        owner='contributor',
        docket='docs',
        target='main',
        candidate='lane',
    )
    assert result.exit_code == 0, result.lines
    assert target.read_text(encoding='utf-8') == 'external content\n'
    assert observed.read_text(encoding='utf-8').splitlines() == ['docs/ordinary.md']


@pytest.mark.parametrize(
    'path',
    [
        f'{tooling}probe.py' if tooling.endswith('/') else tooling
        for tooling in TOOLING_PATHS
    ],
)
def test_python_surface_changes_run_the_relocated_suite(
    repo: pathlib.Path, monkeypatch: pytest.MonkeyPatch, path: str
) -> None:
    """Test that a change to any tooling path runs pytest."""
    write_page(repo / 'pyproject.toml', '[tool.pytest.ini_options]')
    run_git(repo, 'add', 'pyproject.toml')
    run_git(repo, 'commit', '-qm', 'Python configuration')
    run_git(repo, 'checkout', '-q', 'lane')
    run_git(repo, 'merge', '-q', 'main')
    write_page(repo / path, '# a changed tooling input')
    lane_commit(repo, 'change a tooling input')

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        failed = name == 'python' and args[:2] == ('-m', 'pytest')
        if failed:
            assert args[2:4] == ('-c', str(cwd / 'pyproject.toml'))
            assert (cwd / 'pyproject.toml').is_file()
            assert (cwd / 'wiki').is_dir()
        return subprocess.CompletedProcess(
            args=(name, *args),
            returncode=int(failed),
            stdout='relocated suite failed' if failed else lint_stdout(name, *args),
            stderr='',
        )

    monkeypatch.setattr(tools.core.screen, '_run_tool', runner)
    admissions = ()
    if '/' not in path:
        admissions = (Admission('C1', path, 'root tooling file'),)
    result = run_screen(
        repo,
        owner='contributor',
        docket=','.join(tooling for tooling in TOOLING_PATHS if tooling.endswith('/')),
        target='main',
        candidate='lane',
        admissions=admissions,
    )
    assert result.blocks == ['C6'], result.lines
    assert any('relocated suite failed' in line for line in result.lines)


@pytest.mark.parametrize('path', ['pyproject.toml', 'uv.lock'])
def test_python_metadata_changes_flag_environment_validation(
    repo: pathlib.Path, path: str
) -> None:
    """Test passing inherited-environment checks leave metadata validation owed."""
    write_page(repo / path, 'changed Python metadata')
    lane_commit(repo, 'change project metadata')
    result = run_screen(
        repo,
        owner='contributor',
        docket='tools',
        target='main',
        candidate='lane',
        admissions=(Admission('C1', path, 'root Python metadata'),),
    )
    assert result.exit_code == 0, result.lines
    assert result.blocks == [], result.lines
    c6 = [line for line in result.lines if 'C6 gates:' in line]
    assert len(c6) == 1, result.lines
    assert c6[0].startswith('[FLAG] C6 gates:')
    expected = (
        'fresh environment sync, wheel/install and entry-point validation required'
    )
    assert expected in c6[0]
    assert 'pytest uses the invoking environment' in c6[0]
    assert result.lines[-1].startswith('FINAL: FLAG')


def test_screen_runs_the_candidate_cli_from_its_own_checkout(
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test candidate commands cannot certify the ambient installed package."""
    package = tmp_path / 'tools'
    write_page(package / '__init__.py', '"""Candidate package."""')
    write_page(package / 'cli' / '__init__.py', '"""Candidate CLI."""')
    write_page(
        package / 'cli' / 'main.py',
        'def cli():',
        '    print("candidate checkout")',
        '    raise SystemExit(7)',
    )
    # an ambient package must not outrank the candidate source
    ambient = tmp_path / 'ambient'
    write_page(
        ambient / 'tools' / '__init__.py',
        'raise RuntimeError("The ambient package must not be imported.")',
    )
    monkeypatch.setenv('PYTHONPATH', str(ambient))
    result = tools.core.screen._run_tool('collatz', 'reflint', cwd=tmp_path)
    assert result.returncode == 7, (result.stdout, result.stderr)
    assert result.stdout == 'candidate checkout\n'
    # Python's test runner selects that same candidate source, not the host
    result = tools.core.screen._run_tool(
        'python', '-c', 'from tools.cli.main import cli; cli()', cwd=tmp_path
    )
    assert result.returncode == 7, (result.stdout, result.stderr)
    assert result.stdout == 'candidate checkout\n'
    # absence fails closed instead of falling back to the host package
    (package / '__init__.py').unlink()
    result = tools.core.screen._run_tool('collatz', 'reflint', cwd=tmp_path)
    assert result.returncode == 127, (result.stdout, result.stderr)
    assert 'package unavailable in screened checkout' in result.stdout


@pytest.mark.parametrize('cache', ['local', 'ambient'])
def test_screen_reloads_same_size_same_mtime_source(
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
    cache: str,
) -> None:
    """Test reused checkouts cannot certify a candidate with baseline bytecode."""
    root = tmp_path / 'repo'
    package = root / 'tools'
    write_page(package / '__init__.py', '"""Fixture package."""')
    write_page(package / 'cli' / '__init__.py', '"""Fixture CLI."""')
    source = write_page(
        package / 'cli' / 'main.py',
        'def cli():',
        '    print("baseline")',
        '    raise SystemExit(0)',
    )
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'baseline source')
    run_git(root, 'checkout', '-qb', 'lane')
    source.write_text(
        source.read_text(encoding='utf-8')
        .replace('baseline', 'modified')
        .replace('SystemExit(0)', 'SystemExit(7)'),
        encoding='utf-8',
    )
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'candidate source')
    run_git(root, 'checkout', '-q', 'main')
    baseline_stat = source.stat()

    # seed bytecode outside the screen, including an inherited cache location
    monkeypatch.delenv('PYTHONPYCACHEPREFIX', raising=False)
    if cache == 'ambient':
        monkeypatch.setenv('PYTHONPYCACHEPREFIX', str(tmp_path / 'ambient_cache'))
    environment = {**os.environ, 'PYTHONPATH': str(root)}
    environment.pop('PYTHONDONTWRITEBYTECODE', None)
    command = 'from tools.cli.main import cli; cli()'
    seeded = subprocess.run(
        [sys.executable, '-c', command],
        cwd=root,
        capture_output=True,
        text=True,
        env=environment,
    )
    assert seeded.returncode == 0, (seeded.stdout, seeded.stderr)
    assert seeded.stdout == 'baseline\n'
    baseline = tools.core.screen._run_tool('collatz', 'reflint', cwd=root)
    assert baseline.returncode == 0, (baseline.stdout, baseline.stderr)
    assert baseline.stdout == 'baseline\n'

    # reuse the checkout with a same-size edit inside the bytecode timestamp
    run_git(root, 'checkout', '-q', 'lane')
    os.utime(source, ns=(baseline_stat.st_atime_ns, baseline_stat.st_mtime_ns))
    assert source.stat().st_size == baseline_stat.st_size
    assert source.stat().st_mtime_ns == baseline_stat.st_mtime_ns
    for name, args, cwd in (
        ('collatz', ('reflint',), root),
        ('python', ('-c', command), root),
    ):
        result = tools.core.screen._run_tool(name, *args, cwd=cwd)
        assert result.returncode == 7, (result.stdout, result.stderr)
        assert result.stdout == 'modified\n'


def test_screen_uses_each_checkouts_own_ledger_generator(
    tmp_path: pathlib.Path,
) -> None:
    """Test generated headers are checked by the checkout's own generator."""
    command = 'candidate ledger'
    package = tmp_path / 'tools'
    for directory in (package, package / 'core', package / 'cli'):
        write_page(directory / '__init__.py', '"""Fixture package."""')
    # retain the checkout's generator vocabulary instead of borrowing the host's
    source = pathlib.Path(tools.core.ledger.__file__)
    for name in ('constants.py', 'typing.py'):
        write_page(
            package / name, (source.parents[1] / name).read_text(encoding='utf-8')
        )
    write_page(
        package / 'core' / 'ledger.py',
        source.read_text(encoding='utf-8').replace('collatz ledger', command),
    )
    write_page(
        package / 'cli' / 'main.py',
        'import sys',
        'from pathlib import Path',
        'from tools.core.ledger import stale_views, write_views',
        '',
        'def cli():',
        '    root = Path.cwd() / "wiki"',
        '    if "--check" in sys.argv:',
        '        stale = stale_views(root)',
        '        if stale:',
        '            print(", ".join(stale))',
        '        raise SystemExit(bool(stale))',
        '    write_views(root)',
    )
    write_claim(tmp_path / 'wiki', 'wall', 1, 'first')
    result = tools.core.screen._run_tool('collatz', 'ledger', cwd=tmp_path)
    assert result.returncode == 0, (result.stdout, result.stderr)
    ledger = tmp_path / 'wiki' / 'lemmas.md'
    assert command in ledger.read_text(encoding='utf-8')
    assert tools.core.screen._ledger_check(tmp_path) == ''
    # genuine drift still blocks, independent of the command-label generation
    with ledger.open('a', encoding='utf-8') as stream:
        stream.write('stale appended row\n')
    assert 'lemmas.md' in tools.core.screen._ledger_check(tmp_path)
