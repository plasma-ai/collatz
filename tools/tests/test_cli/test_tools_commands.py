"""Test the installed ``tools`` console script end to end."""

from __future__ import annotations

import os
import pathlib
import subprocess
import sys

import pytest

import tools

from .._helpers import write_claim, write_page
from .conftest import run_git, run_tools

__all__ = [
    'test_version_flag_reports_the_package_version',
    'test_ledger_command_writes_checks_and_converges',
    'test_ledger_command_fails_cleanly_off_a_math_root',
    'test_reflint_command_reports_findings_with_exit_codes',
    'test_display_gate_command_reports_every_hit_and_passes_live_tree',
    'test_install_hooks_plants_the_pre_push_backstop',
    'test_install_hooks_never_clobbers_a_foreign_hook',
]


def test_version_flag_reports_the_package_version(tmp_path: pathlib.Path) -> None:
    """Test that ``tools --version`` prints the running package's version."""
    result = run_tools(tmp_path, '--version')
    assert result.returncode == 0, result.stderr
    assert result.stdout == f'{tools.__version__}\n'


def test_ledger_command_writes_checks_and_converges(tmp_path: pathlib.Path) -> None:
    """Test the ledger command's write, check, and convergence behavior."""
    # generate over an empty corpus, defaulting to math/ under the cwd
    (tmp_path / 'math').mkdir()
    result = run_tools(tmp_path, 'ledger')
    assert result.returncode == 0, result.stderr
    assert result.stdout == 'Wrote lemmas.md.\n'
    assert (tmp_path / 'math' / 'lemmas.md').is_file()
    # a fresh ledger checks current
    result = run_tools(tmp_path, 'ledger', '--check')
    assert result.returncode == 0, result.stderr
    assert result.stdout == 'lemmas.md is up to date.\n'
    # growing the corpus makes the check fail with exit 1
    write_claim(tmp_path / 'math', 'wall', 1, 'first')
    result = run_tools(tmp_path, 'ledger', '--check')
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert 'stale' in result.stdout
    # regenerating converges: write, then a no-op write
    result = run_tools(tmp_path, 'ledger', '--path', 'math')
    assert result.stdout == 'Wrote lemmas.md.\n'
    result = run_tools(tmp_path, 'ledger', '--path', 'math')
    assert result.stdout == 'lemmas.md is up to date.\n'
    content = (tmp_path / 'math' / 'lemmas.md').read_text(encoding='utf-8')
    assert '| L1 |' in content


def test_ledger_command_fails_cleanly_off_a_math_root(
    tmp_path: pathlib.Path,
) -> None:
    """Test that a missing math root is a runtime error, not a traceback."""
    result = run_tools(tmp_path, 'ledger', '--path', 'nowhere')
    assert result.returncode == 1, result.stdout
    assert result.stderr.startswith('Error: No math root at:')
    assert 'Traceback' not in result.stderr


def test_reflint_command_reports_findings_with_exit_codes(
    tmp_path: pathlib.Path,
) -> None:
    """Test that reflint separates findings (stdout, exit 1) from notes (stderr)."""
    # a healthy scratch repository lints clean with the lean skip note
    write_claim(tmp_path / 'math', 'wall', 1, 'first')
    run_tools(tmp_path, 'ledger')
    write_page(
        tmp_path / 'wiki' / 'anatomy.md',
        '# anatomy',
        '',
        'The [ledger](../math/lemmas.md) is generated.',
    )
    result = run_tools(tmp_path, 'reflint')
    assert result.returncode == 0, (result.stdout, result.stderr)
    assert result.stdout == 'No reference issues found.\n'
    assert 'lean/ absent; manifest cross-check skipped' in result.stderr
    # a broken reference turns into a finding on stdout with exit 1
    write_page(
        tmp_path / 'wiki' / 'broken.md',
        '# broken',
        '',
        'See [gone](missing.md).',
    )
    result = run_tools(tmp_path, 'reflint', '--path', f'{tmp_path}')
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert "wiki/broken.md:3: broken reference 'missing.md'" in result.stdout


def test_display_gate_command_reports_every_hit_and_passes_live_tree() -> None:
    """Test the gate command against the repaired tracked-byte tree."""
    repository = pathlib.Path(__file__).resolve().parents[3]
    # drive the console script's own entry point out of the package under
    # test, not the ambient install: a worktree resolves ``tools`` to the
    # checkout it was installed from, which need not carry this command yet
    package_path = pathlib.Path(tools.__file__).resolve().parents[1]
    environment = dict(os.environ)
    environment['PYTHONPATH'] = f'{package_path}'
    result = subprocess.run(
        [
            sys.executable,
            '-c',
            'from tools.cli.main import cli; cli()',
            'display-gate',
            '--path',
            f'{repository}',
        ],
        cwd=repository,
        capture_output=True,
        text=True,
        env=environment,
    )
    assert result.returncode == 0, (result.stdout, result.stderr)
    # the stream convention: issues on stdout, notes (hits, summary) on stderr
    assert 'EXACT      math/g2_divergence/b1/' in result.stderr
    assert '`27/64 = 0.421875`' in result.stderr
    assert 'offending: 0; other issues: 0' in result.stderr
    assert result.stdout.endswith('Display extinction passed.\n')


@pytest.mark.parametrize('layout', ['clone', 'worktree'])
def test_install_hooks_plants_the_pre_push_backstop(
    tmp_path: pathlib.Path,
    layout: str,
) -> None:
    """Test that install-hooks writes a push-refusing hook idempotently."""
    # stand up a scratch clone with one commit and a local bare remote
    remote = tmp_path / 'remote.git'
    remote.mkdir()
    run_git(remote, 'init', '--bare')
    clone = tmp_path / 'clone'
    clone.mkdir()
    run_git(clone, 'init')
    run_git(clone, 'remote', 'add', 'origin', f'{remote}')
    run_git(clone, 'config', 'user.name', 'tools')
    run_git(clone, 'config', 'user.email', 'tools@collatz.test')
    (clone / 'readme.md').write_text('# scratch\n', encoding='utf-8')
    run_git(clone, 'add', 'readme.md')
    run_git(clone, 'commit', '-m', 'scratch')
    # the worktree layout installs from a linked worktree checkout
    root = clone
    if layout == 'worktree':
        root = tmp_path / 'leaf'
        run_git(clone, 'worktree', 'add', f'{root}', '-b', 'leaf')
    # the install writes the hook executable into the common hooks dir
    result = run_tools(root, 'install-hooks')
    assert result.returncode == 0, result.stderr
    assert result.stdout == 'Wrote .git/hooks/pre-push.\n'
    hook = clone / '.git' / 'hooks' / 'pre-push'
    assert os.access(hook, os.X_OK)
    # the hook refuses the push, citing the standing order
    result = run_git(root, 'push', 'origin', 'HEAD')
    assert result.returncode != 0, result.stdout
    assert 'standing order 1' in result.stderr
    assert not any((remote / 'refs' / 'heads').iterdir())
    # re-running converges: the hook is already current
    result = run_tools(root, 'install-hooks')
    assert result.returncode == 0, result.stderr
    assert result.stdout == '.git/hooks/pre-push is up to date.\n'


@pytest.mark.parametrize('layout', ['clone', 'worktree'])
def test_install_hooks_never_clobbers_a_foreign_hook(
    tmp_path: pathlib.Path,
    layout: str,
) -> None:
    """Test that a pre-push hook the installer did not write is refused."""
    # a scratch repository carrying somebody else's pre-push hook
    clone = tmp_path / 'clone'
    clone.mkdir()
    run_git(clone, 'init')
    hook = clone / '.git' / 'hooks' / 'pre-push'
    hook.parent.mkdir(exist_ok=True)
    hook.write_text('#!/bin/sh\nexit 0\n', encoding='utf-8')
    # the worktree layout installs from a linked worktree checkout
    root = clone
    if layout == 'worktree':
        run_git(clone, 'config', 'user.name', 'tools')
        run_git(clone, 'config', 'user.email', 'tools@collatz.test')
        (clone / 'readme.md').write_text('# scratch\n', encoding='utf-8')
        run_git(clone, 'add', 'readme.md')
        run_git(clone, 'commit', '-m', 'scratch')
        root = tmp_path / 'leaf'
        run_git(clone, 'worktree', 'add', f'{root}', '-b', 'leaf')
    # the installer refuses loudly and leaves the hook untouched
    result = run_tools(root, 'install-hooks')
    assert result.returncode == 1, result.stdout
    assert result.stderr.startswith('Error: Unrecognized pre-push hook at:')
    assert hook.read_text(encoding='utf-8') == '#!/bin/sh\nexit 0\n'
    # off a git repository, the failure is clean too
    plain = clone / 'plain'
    plain.mkdir()
    result = run_tools(plain, 'install-hooks')
    assert result.returncode == 1, result.stdout
    assert result.stderr.startswith('Error: No git directory at:')
