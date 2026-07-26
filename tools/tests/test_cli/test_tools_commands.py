"""Test the installed ``tools`` console script end to end."""

from __future__ import annotations

import pathlib

import tools

from .._helpers import write_claim, write_page
from .conftest import run_tools

__all__ = [
    'test_version_flag_reports_the_package_version',
    'test_ledger_command_writes_checks_and_converges',
    'test_ledger_command_fails_cleanly_off_a_math_root',
    'test_reflint_command_reports_findings_with_exit_codes',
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
