"""Test the gate's real discovery and working-file boundaries."""

from __future__ import annotations

import json
import os
import pathlib
import shutil
import subprocess

import pytest

import tools.core.gate
from tools.core.gate import run_gate

__all__ = [
    'test_gate_collects_root_tests_and_doctests_without_evidence',
    'test_precommit_covers_all_git_working_files_in_bounded_batches',
    'test_missing_precommit_config_is_a_named_failure',
    'test_lean_receipt_follows_the_prospective_lean_tree',
    'test_lean_receipt_travels_between_worktrees_with_identical_lean_trees',
]

# seed ordinary repository surfaces
_FIXTURE_CONTENT = {
    'math/_index.md': '# Mathematics\n',
    'library/_index.md': '# Library\n',
    'wiki/_index.md': '# Conventions\n',
    'tests/test_root.py': 'def test_root():\n    assert 2 + 2 == 4\n',
    'tools/__init__.py': '"""Fixture package."""\n',
    'tools/probe.py': '"""A checked example.\n\n>>> 2 + 2\n4\n"""\n',
    '.pre-commit-config.yaml': 'exclude: ^math/\nrepos: []\n',
}


# ------ fixtures


@pytest.fixture
def repository(tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> pathlib.Path:
    """Build a small gate repository using the real root pytest configuration."""
    root = tmp_path / 'repository'
    for name, content in _FIXTURE_CONTENT.items():
        _write(root / name, content)
    source = pathlib.Path(__file__).resolve().parents[1]
    shutil.copyfile(source / 'pyproject.toml', root / 'pyproject.toml')
    # bind child imports to the fixture and override only pytest's worker count
    monkeypatch.setenv('PYTHONPATH', str(root))
    monkeypatch.setenv('PYTEST_ADDOPTS', '-n 0')
    return root


@pytest.fixture
def commands(
    monkeypatch: pytest.MonkeyPatch,
) -> list[tuple[str, tuple[str, ...], subprocess.CompletedProcess]]:
    """Stub external wiki and formatter commands while executing real Python."""
    calls = []
    run_binary = tools.core.gate._run_binary

    def runner(
        name: str,
        *arguments: str,
        cwd: pathlib.Path,
    ) -> subprocess.CompletedProcess:
        if name in {'wiki', 'pre-commit'}:
            result = subprocess.CompletedProcess(
                args=(name, *arguments), returncode=0, stdout='', stderr=''
            )
        else:
            result = run_binary(name, *arguments, cwd=cwd)
        calls.append((name, arguments, result))
        return result

    monkeypatch.setattr(tools.core.gate, '_run_binary', runner)
    return calls


@pytest.fixture
def lean_repository(repository: pathlib.Path) -> pathlib.Path:
    """Commit the fixture repository with a small ``lean/`` project and Lake runtime."""
    _write(repository / '.gitignore', '.lake/\n*.log\n')
    _write(repository / 'lean' / 'scripts' / 'gate.sh', '#!/usr/bin/env bash\n')
    _write(repository / 'lean' / 'lakefile.toml', 'name = "collatz"\n')
    _write(
        repository / 'lean' / 'Collatz' / 'Basic.lean', 'theorem t : True := trivial\n'
    )
    _write(repository / 'lean' / '.lake' / 'build' / 'Basic.olean', 'object\n')
    _git(repository, 'init', '-q', '-b', 'main')
    _git(repository, 'add', '-A')
    _git(repository, 'commit', '-qm', 'Fixture')
    return repository


@pytest.fixture
def launcher_runs(monkeypatch: pytest.MonkeyPatch) -> list[pathlib.Path]:
    """Stub every gate subprocess green while recording each Lean launcher run."""
    runs: list[pathlib.Path] = []

    def runner(
        name: str,
        *arguments: str,
        cwd: pathlib.Path,
    ) -> subprocess.CompletedProcess:
        if name == 'bash':
            assert arguments == ('scripts/gate.sh',)
            runs.append(cwd)
        return subprocess.CompletedProcess(
            args=(name, *arguments), returncode=0, stdout='', stderr=''
        )

    monkeypatch.setattr(tools.core.gate, '_run_binary', runner)
    return runs


# ------ gate boundaries


@pytest.mark.parametrize('failure', ['none', 'test', 'doctest'])
def test_gate_collects_root_tests_and_doctests_without_evidence(
    repository: pathlib.Path,
    commands: list[tuple[str, tuple[str, ...], subprocess.CompletedProcess]],
    failure: str,
) -> None:
    """Test actual discovery and independent test/doctest failures exclude evidence."""
    sentinel = (
        'import pathlib\n'
        'pathlib.Path("evidence-imported").write_text("collected\\n", encoding="utf-8")\n'
        'raise RuntimeError("Mathematical evidence must not be collected.")\n'
    )
    for name in (
        'evidence/test_never_collect.py',
        'math/theory/fixture/evidence/test_never_collect.py',
        'math/theory/fixture/evidence/probe.py',
        'scripts/test_never_collect.py',
    ):
        _write(repository / name, sentinel)
    if failure == 'test':
        _write(
            repository / 'tests/test_root.py', 'def test_root():\n    assert False\n'
        )
    elif failure == 'doctest':
        _write(
            repository / 'tools/probe.py',
            '"""A failing example.\n\n>>> 2 + 2\n5\n"""\n',
        )
    legs = run_gate(repository, precommit=False)
    leg = next(leg for leg in legs if leg.name == 'pytest')
    output = next(
        result.stdout + result.stderr
        for name, arguments, result in commands
        if name == 'python' and arguments[:2] == ('-m', 'pytest')
    )
    if failure == 'none':
        assert leg.state == 'PASS', leg.detail
        assert '2 passed' in output, output
    else:
        assert leg.state == 'FAIL', leg.detail
        assert '1 failed, 1 passed' in output, output
        failed = 'tests/test_root.py' if failure == 'test' else 'tools/probe.py'
        assert failed in output, output
    assert not (repository / 'evidence-imported').exists()
    assert 'Mathematical evidence must not be collected' not in output


def test_precommit_covers_all_git_working_files_in_bounded_batches(
    repository: pathlib.Path,
    commands: list[tuple[str, tuple[str, ...], subprocess.CompletedProcess]],
) -> None:
    """Test modified/new inclusion, ignored/deleted omission, and complete batches."""
    _write(repository / '.gitignore', 'ignored.py\n__pycache__/\n.pytest_cache/\n')
    _write(repository / 'tracked.py', '# before\n')
    _write(repository / 'deleted.py', '# removed\n')
    _git(repository, 'init', '-q', '-b', 'main')
    _git(repository, 'add', '-A')
    _git(repository, 'commit', '-qm', 'Fixture')
    index = repository / '.git/index'
    before = (index.read_bytes(), index.stat().st_mtime_ns)
    _write(repository / 'tracked.py', '# modified before staging\n')
    (repository / 'deleted.py').unlink()
    _write(repository / 'ignored.py', '# ignored\n')
    # the mathematics wiki never reaches a hook: the configuration excludes it
    expected = {*_FIXTURE_CONTENT, 'pyproject.toml', '.gitignore', 'tracked.py'}
    expected.discard('math/_index.md')
    for number in range(205):
        name = f'scripts/helpers/helper_{number:03d}.py'
        _write(repository / name, '# new before staging\n')
        expected.add(name)
    legs = run_gate(repository)
    leg = next(leg for leg in legs if leg.name == 'pre-commit')
    invocations = [arguments for name, arguments, _ in commands if name == 'pre-commit']
    assert all(arguments[:2] == ('run', '--files') for arguments in invocations)
    batches = [arguments[2:] for arguments in invocations]
    covered = [name for batch in batches for name in batch]
    assert leg.state == 'PASS', leg.detail
    assert len(batches) == 2
    assert all(0 < len(batch) <= 200 for batch in batches)
    assert covered == sorted(expected)
    assert len(covered) == len(set(covered))
    assert (index.read_bytes(), index.stat().st_mtime_ns) == before


def test_missing_precommit_config_is_a_named_failure(
    repository: pathlib.Path,
    commands: list[tuple[str, tuple[str, ...], subprocess.CompletedProcess]],
) -> None:
    """Test an absent config fails before a formatter is invoked."""
    (repository / '.pre-commit-config.yaml').unlink()
    legs = run_gate(repository)
    leg = next(leg for leg in legs if leg.name == 'pre-commit')
    assert leg.state == 'FAIL'
    assert leg.detail == 'missing .pre-commit-config.yaml'
    assert leg.unavailable is False
    assert not any(name == 'pre-commit' for name, _, _ in commands)


@pytest.mark.parametrize(
    'change',
    [
        'staged',
        'unstaged',
        'untracked',
        'deleted',
        'renamed',
        'force-staged ignored',
        'committed without the gate',
    ],
)
def test_lean_receipt_follows_the_prospective_lean_tree(
    lean_repository: pathlib.Path,
    launcher_runs: list[pathlib.Path],
    change: str,
) -> None:
    """Test the receipt names the tree a commit would record and follows every change.

    The first conditional run records the committed ``lean/`` subtree; a change
    outside ``lean/`` or under its Lake runtime leaves the leg skipped; and each
    kind of ``lean/`` change, including a commit made without the gate, runs the
    launcher again, since the receipt names content, not a commit. The real
    index changes only where the change itself staged or committed.
    """
    index = _git(lean_repository, 'ls-files', '-s').stdout
    receipt = lean_repository / 'lean' / '.lake' / 'validated.json'
    # the first conditional run finds no receipt: the launcher runs and records the tree
    leg = _lean(run_gate(lean_repository, lean_if_changed=True, precommit=False))
    assert leg.state == 'PASS', leg.detail
    assert leg.detail.endswith('receipt written (lean/.lake/validated.json)')
    committed = _git(lean_repository, 'rev-parse', 'HEAD:lean').stdout.strip()
    assert json.loads(receipt.read_text(encoding='utf-8')) == {
        'version': 2,
        'tree': committed,
    }
    assert launcher_runs == [lean_repository / 'lean']
    # a change outside lean/ and Lake runtime under lean/.lake leave the tree alone
    _write(lean_repository / 'wiki' / 'notes.md', '# Notes\n')
    _write(lean_repository / 'lean' / '.lake' / 'build' / 'Basic.olean', 'rebuilt\n')
    leg = _lean(run_gate(lean_repository, lean_if_changed=True, precommit=False))
    assert leg.state == 'SKIPPED'
    assert leg.detail == (
        'unchanged inputs previously validated (receipt lean/.lake/validated.json)'
    )
    assert launcher_runs == [lean_repository / 'lean']
    # the given change to lean/ makes the conditional leg run and record again
    source = lean_repository / 'lean' / 'Collatz' / 'Basic.lean'
    if change == 'staged':
        _write(source, 'theorem t : True := by trivial\n')
        _git(lean_repository, 'add', 'lean/Collatz/Basic.lean')
    elif change == 'unstaged':
        _write(source, 'theorem t : True := by trivial\n')
    elif change == 'untracked':
        _write(source.with_name('Extra.lean'), 'theorem u : True := trivial\n')
    elif change == 'deleted':
        source.unlink()
    elif change == 'renamed':
        source.rename(source.with_name('Renamed.lean'))
    elif change == 'force-staged ignored':
        _write(
            lean_repository / 'lean' / 'build.log', 'ignored by pattern, forced in\n'
        )
        _git(lean_repository, 'add', '-f', 'lean/build.log')
    else:
        _write(source, 'theorem t : True := by trivial\n')
        _git(lean_repository, 'commit', '-qam', 'force-save')
    leg = _lean(run_gate(lean_repository, lean_if_changed=True, precommit=False))
    assert leg.state == 'PASS', leg.detail
    assert launcher_runs == [lean_repository / 'lean'] * 2
    recorded = json.loads(receipt.read_text(encoding='utf-8'))['tree']
    assert recorded != committed
    if change == 'committed without the gate':
        assert (
            recorded == _git(lean_repository, 'rev-parse', 'HEAD:lean').stdout.strip()
        )
    elif change not in {'staged', 'force-staged ignored'}:
        assert _git(lean_repository, 'ls-files', '-s').stdout == index


def test_lean_receipt_travels_between_worktrees_with_identical_lean_trees(
    lean_repository: pathlib.Path,
    launcher_runs: list[pathlib.Path],
) -> None:
    """Test a linked worktree with the same lean/ content honors a copied receipt."""
    run_gate(lean_repository, lean_if_changed=True, precommit=False)
    worktree = lean_repository.parent / 'worktree'
    _git(lean_repository, 'worktree', 'add', '-q', str(worktree), '-b', 'leaf')
    receipt = pathlib.Path('lean') / '.lake' / 'validated.json'
    _write(worktree / receipt, (lean_repository / receipt).read_text(encoding='utf-8'))
    leg = _lean(run_gate(worktree, lean_if_changed=True, precommit=False))
    assert leg.state == 'SKIPPED'
    assert leg.detail == (
        'unchanged inputs previously validated (receipt lean/.lake/validated.json)'
    )
    assert launcher_runs == [lean_repository / 'lean']


# ------ helpers


def _write(path: pathlib.Path, content: str) -> None:
    """Write one fixture file with its parent directories."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8')


def _lean(legs: list[tools.core.gate.LegResult]) -> tools.core.gate.LegResult:
    """Return the Lean leg of a battery run."""
    return next(leg for leg in legs if leg.name == 'lean build+audit+stamp')


def _git(root: pathlib.Path, *arguments: str) -> subprocess.CompletedProcess:
    """Run real fixture Git with isolated configuration and a pinned identity."""
    env = dict(os.environ)
    env['GIT_CONFIG_GLOBAL'] = os.devnull
    env['GIT_CONFIG_SYSTEM'] = os.devnull
    return subprocess.run(
        [
            'git',
            '-c',
            'user.name=tools',
            '-c',
            'user.email=tools@collatz.test',
            *arguments,
        ],
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
        env=env,
    )
