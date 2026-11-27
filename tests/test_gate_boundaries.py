"""Test the gate's pre-commit boundary."""

from __future__ import annotations

import pathlib
import shutil
import subprocess

import pytest

import tools.core.gate
from tools.core.gate import run_gate

__all__ = [
    'test_missing_precommit_config_is_a_named_failure',
    'test_unreadable_precommit_config_is_a_named_failure',
]

# seed ordinary repository surfaces
_FIXTURE_CONTENT = {
    'wiki/_index.md': '# Mathematics\n',
    'library/_index.md': '# Library\n',
    'docs/_index.md': '# Conventions\n',
    'tests/test_root.py': 'def test_root():\n    assert 2 + 2 == 4\n',
    'tools/__init__.py': '"""Fixture package."""\n',
    'tools/probe.py': '"""A checked example.\n\n>>> 2 + 2\n4\n"""\n',
    '.pre-commit-config.yaml': 'exclude: ^wiki/\nrepos: []\n',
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


# ------ gate boundaries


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
    argnames='config',
    argvalues=['repos: [', '- a', '[]', 'files:', 'exclude: 3', "files: '('"],
    ids=[
        'syntax',
        'list',
        'empty list',
        'null files',
        'integer exclude',
        'invalid pattern',
    ],
)
def test_unreadable_precommit_config_is_a_named_failure(
    repository: pathlib.Path,
    commands: list[tuple[str, tuple[str, ...], subprocess.CompletedProcess]],
    config: str,
) -> None:
    """Test a malformed config fails by name before a formatter is invoked."""
    _write(repository / '.pre-commit-config.yaml', f'{config}\n')
    legs = run_gate(repository)
    leg = next(leg for leg in legs if leg.name == 'pre-commit')
    assert leg.state == 'FAIL'
    assert leg.detail.startswith('configuration: unreadable .pre-commit-config.yaml: ')
    assert '\n' not in leg.detail
    assert not any(name == 'pre-commit' for name, _, _ in commands)


# ------ helpers


def _write(path: pathlib.Path, content: str) -> None:
    """Write one fixture file with its parent directories."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8')
