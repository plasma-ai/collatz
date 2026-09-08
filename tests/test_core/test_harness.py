"""Test the ``tools.core.harness`` module."""

from __future__ import annotations

import os
import pathlib
import subprocess
import sys

import pytest

from tools.core.harness import Checker, evidence_parser

__all__ = [
    'test_checker_transcribes_and_summarizes_a_passing_run',
    'test_checker_names_failures_and_exits_nonzero',
    'test_zero_checks_fail_closed_in_normal_and_optimized_python',
    'test_evidence_parser_exposes_the_quick_flag',
]


def test_checker_transcribes_and_summarizes_a_passing_run(
    capsys: pytest.CaptureFixture,
) -> None:
    """Test that a run of passing checks prints its transcript and PASS verdict."""
    # record two passing checks
    checker = Checker()
    assert checker.check('maps agree', True) is True
    assert checker.check('orbits agree', True, 'unused detail') is True
    # the transcript shows one ok line per check, without detail
    transcript = capsys.readouterr().out
    assert transcript == '  [ok] maps agree\n  [ok] orbits agree\n'
    # finishing prints the verdict and returns a zero exit code
    assert checker.passed is True
    assert checker.failures == []
    exit_code = checker.finish()
    assert exit_code == 0
    summary = capsys.readouterr().out
    assert summary == 'ALL CHECKS PASS (2 checks)\n'


def test_checker_names_failures_and_exits_nonzero(
    capsys: pytest.CaptureFixture,
) -> None:
    """Test that failing checks carry their detail and fail the run."""
    # record a mixed run
    checker = Checker()
    checker.check('sigma matches', True)
    ok = checker.check('chi matches', False, 'chi(3) = 4, expected 6')
    assert ok is False
    # the failing line carries the detail
    transcript = capsys.readouterr().out
    assert '  [FAIL] chi matches -- chi(3) = 4, expected 6' in transcript
    # the summary names the failure and the exit code is nonzero
    assert checker.passed is False
    assert checker.failures == ['chi matches']
    exit_code = checker.finish()
    assert exit_code == 1
    summary = capsys.readouterr().out
    assert summary == 'FAILURES (1 of 2 checks): chi matches\n'
    # a quiet checker keeps the transcript silent
    quiet = Checker(quiet=True)
    quiet.check('silent', True)
    assert capsys.readouterr().out == ''


@pytest.mark.parametrize('module', ['tools', 'tools.core.harness'])
@pytest.mark.parametrize('optimized', [False, True])
def test_zero_checks_fail_closed_in_normal_and_optimized_python(
    tmp_path: pathlib.Path,
    module: str,
    optimized: bool,
) -> None:
    """Test that both import paths reject an empty driver, even under ``-O``."""
    # construct an empty driver using the requested import path
    program = (
        'import sys\n'
        f'from {module} import Checker\n'
        'checker = Checker(quiet=True)\n'
        'print(checker.passed)\n'
        'sys.exit(checker.finish())\n'
    )
    # run the edited package outside the repository working directory
    environment = dict(os.environ)
    environment['PYTHONPATH'] = f'{pathlib.Path(__file__).resolve().parents[2]}'
    command = [sys.executable]
    if optimized:
        command.append('-O')
    command.extend(('-c', program))
    result = subprocess.run(
        command,
        cwd=tmp_path,
        capture_output=True,
        text=True,
        env=environment,
    )
    # an empty run reports no success and propagates its failing exit code
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert result.stdout == 'False\nNO CHECKS RUN (0 checks)\n'
    assert result.stderr == ''


def test_evidence_parser_exposes_the_quick_flag() -> None:
    """Test that the standard evidence parser parses ``--quick``."""
    # the default parser carries the quick flag
    parser = evidence_parser('Verify the claim.')
    arguments = parser.parse_args(['--quick'])
    assert arguments.quick is True
    assert parser.parse_args([]).quick is False
    # a parser without the flag rejects it
    bare = evidence_parser('Verify the claim.', quick=False)
    with pytest.raises(SystemExit):
        bare.parse_args(['--quick'])
