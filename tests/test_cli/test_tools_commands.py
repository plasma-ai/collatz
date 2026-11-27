"""Test the installed ``collatz`` console script end to end."""

from __future__ import annotations

import os
import pathlib

import pytest
import typer
from typer.testing import CliRunner

import tools
import tools.core.evidence
import tools.core.gate
import tools.core.screen
from tools.cli.cmd.tools import evidence, gate, screen
from tools.constants import MATH_DIR

from .._helpers import run_git, write_claim, write_page, write_registered_displays
from .conftest import run_collatz

__all__ = [
    'test_version_flag_reports_the_package_version',
    'test_ledger_command_writes_checks_and_converges',
    'test_ledger_check_reports_claim_problems_as_findings',
    'test_ledger_command_fails_cleanly_off_a_repository',
    'test_gate_rejects_lean_options_that_cannot_hold_together',
    'test_gate_reports_missing_pytest_configuration_without_a_traceback',
    'test_gate_reports_an_unreadable_precommit_config_as_a_failed_leg',
    'test_gate_reports_missing_repository_as_command_error',
    'test_gate_forwards_the_receipt_intake_light_and_strict_flags',
    'test_gate_splits_findings_and_disclosures_between_streams',
    'test_evidence_rejects_bad_options_before_any_program_starts',
    'test_evidence_lists_entry_points_declarations_and_gaps',
    'test_evidence_reports_outcomes_with_exit_codes',
    'test_evidence_forwards_flags_to_the_runner',
    'test_lead_audit_reports_findings_with_exit_codes',
    'test_lead_audit_reports_unusable_roots_as_command_errors',
    'test_license_audit_reports_findings_with_exit_codes',
    'test_license_audit_reports_unusable_roots_as_command_errors',
    'test_problem_claims_reports_findings_with_exit_codes',
    'test_problem_claims_reports_unusable_roots_as_command_errors',
    'test_reflint_command_reports_findings_with_exit_codes',
    'test_display_gate_command_reports_hits_and_findings_with_exit_codes',
    'test_screen_exclusions_are_optional_and_repeatable',
    'test_screen_rejects_malformed_options_before_repository_access',
    'test_screen_propagates_verdicts_and_exit_codes',
    'test_install_hooks_plants_the_pre_push_backstop',
    'test_install_hooks_checks_every_ref_and_skips_deletions',
    'test_install_hooks_replaces_git_lfs_own_hook',
    'test_install_hooks_never_clobbers_a_foreign_hook',
]


def test_version_flag_reports_the_package_version(tmp_path: pathlib.Path) -> None:
    """Test that ``collatz --version`` prints the running package's version."""
    result = run_collatz(tmp_path, '--version')
    assert result.returncode == 0, result.stderr
    assert result.stdout == f'{tools.__version__}\n'


def test_ledger_command_writes_checks_and_converges(tmp_path: pathlib.Path) -> None:
    """Test the ledger command's write, check, and convergence over both views."""
    # generate over an empty corpus at the repository root, the cwd by default
    (tmp_path / 'wiki').mkdir()
    result = run_collatz(tmp_path, 'ledger')
    assert result.returncode == 0, result.stderr
    assert result.stdout == 'Wrote lemmas.md.\nWrote standing.md.\n'
    assert (tmp_path / 'wiki' / 'lemmas.md').is_file()
    assert (tmp_path / 'wiki' / 'standing.md').is_file()
    # fresh views check current
    result = run_collatz(tmp_path, 'ledger', '--check')
    assert result.returncode == 0, result.stderr
    assert result.stdout == 'lemmas.md and standing.md are up to date.\n'
    # growing the corpus makes the check fail with exit 1, naming both views
    write_claim(tmp_path / 'wiki', 'wall', 1, 'first')
    result = run_collatz(tmp_path, 'ledger', '--check')
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert result.stdout == (
        'lemmas.md is stale (run `collatz ledger` to apply).\n'
        'standing.md is stale (run `collatz ledger` to apply).\n'
    )
    # regenerating converges: write, then a no-op write
    result = run_collatz(tmp_path, 'ledger', '--path', '.')
    assert result.stdout == 'Wrote lemmas.md.\nWrote standing.md.\n'
    result = run_collatz(tmp_path, 'ledger', '--path', '.')
    assert result.stdout == 'lemmas.md and standing.md are up to date.\n'
    content = (tmp_path / 'wiki' / 'lemmas.md').read_text(encoding='utf-8')
    assert '| L1 |' in content
    # a hand edit to one view alone is caught alone and rewritten alone
    standing = tmp_path / 'wiki' / 'standing.md'
    standing.write_text(
        standing.read_text(encoding='utf-8') + 'hand edit\n', encoding='utf-8'
    )
    result = run_collatz(tmp_path, 'ledger', '--check')
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert result.stdout == 'standing.md is stale (run `collatz ledger` to apply).\n'
    result = run_collatz(tmp_path, 'ledger')
    assert result.returncode == 0, result.stderr
    assert result.stdout == 'Wrote standing.md.\n'
    content = standing.read_text(encoding='utf-8')
    assert '| L1 | [first](theory/wall/L1_first/_index.md) | wall | open |  |  |' in (
        content
    )


def test_ledger_check_reports_claim_problems_as_findings(
    tmp_path: pathlib.Path,
) -> None:
    """Test that --check reports claim problems as findings while the writer refuses."""
    # two malformed claims: an unknown status and a proved claim without a tier
    write_claim(tmp_path / 'wiki', 'wall', 1, 'first', status='wrong')
    write_claim(tmp_path / 'wiki', 'wall', 2, 'second', status='proved')
    # the check prints one finding per problem on stdout and exits 1
    result = run_collatz(tmp_path, 'ledger', '--check')
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert result.stdout == (
        "wiki/theory/wall/L1_first/_index.md: invalid status 'wrong'"
        ' (expected open | proved | refuted)\n'
        'wiki/theory/wall/L2_second/_index.md: closed claims require an explicit'
        ' tier of 0, 1 or 2\n'
    )
    assert result.stderr == ''
    # the writer refuses to write: a command error on stderr, exit 2
    result = run_collatz(tmp_path, 'ledger')
    assert result.returncode == 2, (result.stdout, result.stderr)
    assert result.stdout == ''
    assert result.stderr.startswith('Error: theory/wall/L1_first/_index.md: ')
    assert not (tmp_path / 'wiki' / 'lemmas.md').exists()


def test_ledger_command_fails_cleanly_off_a_repository(
    tmp_path: pathlib.Path,
) -> None:
    """Test that a missing repository root is a command error, not a traceback."""
    result = run_collatz(tmp_path, 'ledger', '--path', 'nowhere')
    assert result.returncode == 2, result.stdout
    assert result.stderr.startswith('Error: No repository at ')
    assert 'Traceback' not in result.stderr


@pytest.mark.parametrize(
    argnames=('arguments', 'message'),
    argvalues=[
        (
            ('--lean', '--lean-if-changed'),
            '--lean and --lean-if-changed are mutually exclusive.',
        ),
        (
            ('--lean-if-changed', '--lean-wrapper', "bash 'with lock.sh"),
            '--lean-wrapper: No closing quotation.',
        ),
        (
            ('--lean-wrapper', 'bash with-lock.sh'),
            '--lean-wrapper needs --lean or --lean-if-changed: without a Lean leg'
            ' nothing would run through the wrapper.',
        ),
        (
            ('--lean-if-changed', '--lean-wrapper', ' '),
            '--lean-wrapper names no command: the launcher would run without a'
            ' wrapper.',
        ),
        (
            ('--lean', '--lean-partial'),
            '--lean-partial needs --lean-if-changed: the partial replay starts'
            ' from the tree the receipt names.',
        ),
    ],
    ids=[
        'both lean flags',
        'unbalanced wrapper',
        'no lean leg',
        'empty wrapper',
        'partial without the conditional leg',
    ],
)
def test_gate_rejects_lean_options_that_cannot_hold_together(
    tmp_path: pathlib.Path, arguments: tuple[str, ...], message: str
) -> None:
    """Test that conflicting Lean flags, or a wrapper that would wrap nothing, are a usage error.

    A wrapper given without a Lean flag, or naming no command, would leave a
    caller believing the launcher runs through it when it does not.
    """
    result = run_collatz(tmp_path, 'gate', *arguments)
    assert result.returncode == 2, (result.stdout, result.stderr)
    # the message as the error box shows it, its borders and wrapping removed
    assert message in ' '.join(result.stderr.replace('│', ' ').split())
    assert 'Traceback' not in result.stderr


def test_gate_reports_missing_pytest_configuration_without_a_traceback(
    tmp_path: pathlib.Path,
) -> None:
    """Test the public gate reports missing pytest config as a clean failed leg."""
    (tmp_path / 'tests').mkdir()
    (tmp_path / 'tools').mkdir()
    result = run_collatz(tmp_path, 'gate', '--no-precommit')
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert '[FAIL] pytest  missing pyproject.toml\n' in result.stdout
    assert 'Traceback' not in result.stdout + result.stderr
    assert 'FileNotFoundError' not in result.stdout + result.stderr


def test_gate_reports_an_unreadable_precommit_config_as_a_failed_leg(
    tmp_path: pathlib.Path,
) -> None:
    """Test a malformed pre-commit config fails its leg while every leg still reports."""
    write_page(tmp_path / '.pre-commit-config.yaml', 'repos: [')
    result = run_collatz(tmp_path, 'gate')
    output = result.stdout + result.stderr
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert (
        '[FAIL] pre-commit  configuration: unreadable .pre-commit-config.yaml: '
        in result.stdout
    )
    legs = [line for line in output.splitlines() if line.startswith('[')]
    assert f'gate: {len(legs)} legs, ' in output
    assert 'Traceback' not in output


def test_gate_reports_missing_repository_as_command_error(
    tmp_path: pathlib.Path,
) -> None:
    """Test that command errors use stderr and exit 2, not failed-check exit 1."""
    result = run_collatz(tmp_path, 'gate', '--path', str(tmp_path / 'missing'))
    assert result.returncode == 2
    assert result.stdout == ''
    assert 'Error: No repository at ' in result.stderr
    assert 'Traceback' not in result.stderr


def test_gate_forwards_the_receipt_intake_light_and_strict_flags(
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test that the Lean flags, the wrapper, intake, light and strict reach the battery.

    The wrapper's words are split as a shell splits them.
    """
    received: dict[str, object] = {}

    def run_gate(
        root: pathlib.Path, **kwargs: object
    ) -> list[tools.core.gate.LegResult]:
        received.update(root=root, **kwargs)
        return []

    # stub only the result boundary; core tests own the gate decisions
    monkeypatch.setattr(tools.core.gate, 'run_gate', run_gate)
    app = gate(typer.Typer())
    arguments = [
        '--path',
        str(tmp_path),
        '--lean-if-changed',
        '--lean-partial',
        '--lean-wrapper',
        "bash 'scripts/with lock.sh'",
        '--intake',
        '--light',
        '--strict',
    ]
    result = CliRunner().invoke(app, arguments)
    assert result.exit_code == 0, result.output
    assert received == {
        'root': tmp_path.resolve(),
        'lean': False,
        'lean_if_changed': True,
        'lean_partial': True,
        'lean_wrapper': ('bash', 'scripts/with lock.sh'),
        'precommit': True,
        'intake': True,
        'light': True,
        'strict': True,
        'settled': False,
    }


@pytest.mark.parametrize(
    argnames=('state', 'exit_code', 'stdout', 'stderr'),
    argvalues=[
        (
            'PASS',
            0,
            'Gate battery passed.\n',
            '[PASS] reflint\n'
            '[PASS] pytest  fixture result\n'
            '[SKIPPED] lean build+audit+stamp  opt-in\n'
            'gate: 3 legs, 0 failed\n',
        ),
        (
            'FAIL',
            1,
            '[FAIL] pytest  fixture result\ngate: 3 legs, 1 failed\n',
            '[PASS] reflint\n[SKIPPED] lean build+audit+stamp  opt-in\n',
        ),
    ],
    ids=['passed', 'failed'],
)
def test_gate_splits_findings_and_disclosures_between_streams(
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
    state: str,
    exit_code: int,
    stdout: str,
    stderr: str,
) -> None:
    """Test findings and final success use stdout while disclosures use stderr."""
    legs = [
        tools.core.gate.LegResult('reflint', 'PASS'),
        tools.core.gate.LegResult('pytest', state, 'fixture result'),
        tools.core.gate.LegResult('lean build+audit+stamp', 'SKIPPED', 'opt-in'),
    ]

    def run_gate(
        root: pathlib.Path, **kwargs: object
    ) -> list[tools.core.gate.LegResult]:
        return legs

    # stub only the result boundary; core tests own the gate decisions
    monkeypatch.setattr(tools.core.gate, 'run_gate', run_gate)
    app = gate(typer.Typer())
    result = CliRunner().invoke(app, ['--path', str(tmp_path)])
    assert result.exit_code == exit_code, result.output
    assert result.stdout == stdout
    assert result.stderr == stderr


@pytest.mark.parametrize(
    argnames=('arguments', 'message'),
    argvalues=[
        (('--jobs', '0'), '--jobs must be at least 1.'),
        (('--select', 'nowhere'), "--select 'nowhere' matches no entry point"),
        (('--path', 'missing'), 'Error: No repository at '),
        (('--stop-file', 'tmp/STOP'), 'Error: Stop file '),
    ],
    ids=['jobs', 'select', 'path', 'stop file'],
)
def test_evidence_rejects_bad_options_before_any_program_starts(
    tmp_path: pathlib.Path,
    arguments: tuple[str, ...],
    message: str,
) -> None:
    """Test that usage errors exit 2 on stderr before any program runs."""
    root = _evidence_repository(tmp_path)
    write_page(root / 'tmp' / 'STOP', '')
    result = run_collatz(root, 'evidence', *arguments)
    assert result.returncode == 2, (result.stdout, result.stderr)
    assert result.stdout == ''
    assert message in result.stderr
    assert 'Traceback' not in result.stderr
    assert not (root / 'tmp' / 'evidence').exists()


def test_evidence_lists_entry_points_declarations_and_gaps(
    tmp_path: pathlib.Path,
) -> None:
    """Test that --list prints each entry point, its declaration and the gaps, running nothing."""
    root = _evidence_repository(tmp_path)
    owner = root / 'wiki' / 'theory' / 'wall' / 'L1_first' / 'evidence'
    write_page(
        owner / 'verify' / 'main.py',
        '# evidence: historical 2026-03-01',
        'import sys',
        'sys.exit(1)',
    )
    write_page(
        owner / 'probe' / 'main.py',
        'import multiprocessing',
        'import sys',
        "sys.exit(0 if '--quick' in sys.argv else 1)",
    )
    write_page(owner / 'verify' / 'leg_b' / 'check.py', 'pass')
    result = run_collatz(root, 'evidence', '--list')
    assert result.returncode == 0, (result.stdout, result.stderr)
    assert result.stdout == (
        'wiki/theory/wall/L1_first/evidence/main.py  owner\n'
        'wiki/theory/wall/L1_first/evidence/probe/main.py  probe'
        '  takes --quick  spawns a worker pool\n'
        'wiki/theory/wall/L1_first/evidence/verify/main.py  leg'
        '  declared: historical 2026-03-01\n'
        'gap: wiki/theory/wall/L1_first/evidence/verify/leg_b'
        '  wiki/theory/wall/L1_first/evidence/verify/leg_b/check.py\n'
    )
    assert result.stderr == (
        'evidence: 3 entry points, 1 program region without a main.py\n'
    )
    assert not (root / 'tmp' / 'evidence').exists()


def test_evidence_reports_outcomes_with_exit_codes(tmp_path: pathlib.Path) -> None:
    """Test the stream split, the final lines and the exit codes of a run."""
    root = _evidence_repository(tmp_path)
    manual = root / 'wiki' / 'theory' / 'wall' / 'L2_second' / 'evidence' / 'main.py'
    write_page(manual, '# evidence: manual', 'import sys', 'sys.exit(1)')
    # a pass beside a declared skip passes, with the skip visible on stderr
    result = run_collatz(root, 'evidence', '--jobs', '1')
    assert result.returncode == 0, (result.stdout, result.stderr)
    assert result.stdout == 'Evidence run passed.\n'
    lines = result.stderr.splitlines()
    assert lines[0] == 'Running the full evidence set: 2 entry points ...'
    assert lines[1] == (
        '[SKIPPED] wiki/theory/wall/L2_second/evidence/main.py  declared manual'
    )
    assert lines[2].startswith('[PASS] wiki/theory/wall/L1_first/evidence/main.py  ')
    assert lines[3] == '[NOTE] working tree  dirty at start, not compared'
    assert lines[4] == (
        'evidence: 2 entry points: 1 passed, 0 failed, 0 stopped, 1 skipped;'
        ' 0 program regions without a main.py'
    )
    assert lines[5].startswith('Report written to ')
    assert lines[5].endswith('-full.jsonl.')
    assert (root / 'tmp' / 'evidence').is_dir()
    # a failure goes to stdout with the summary and exits 1
    failing = root / 'wiki' / 'theory' / 'wall' / 'L3_third' / 'evidence' / 'main.py'
    write_page(failing, 'import sys', "print('bad input')", 'sys.exit(1)')
    result = run_collatz(root, 'evidence', '--quick', '--path', f'{root}')
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert result.stdout == (
        '[FAIL] wiki/theory/wall/L3_third/evidence/main.py  exit 1: bad input\n'
        'evidence: 3 entry points: 1 passed, 1 failed, 0 stopped, 1 skipped;'
        ' 0 program regions without a main.py (quick run: reduced scope)\n'
    )
    assert 'Evidence run passed.' not in result.stdout
    assert 'Running the quick evidence set: 3 entry points ...' in result.stderr
    # nothing runnable passing is incomplete, not a pass
    result = run_collatz(root, 'evidence', '--select', 'wiki/theory/wall/L2_second')
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert result.stdout == (
        'evidence: 1 entry point: 0 passed, 0 failed, 0 stopped, 1 skipped;'
        ' 0 program regions without a main.py\n'
        'Evidence run incomplete: 0 stopped, 1 skipped\n'
    )


def test_evidence_forwards_flags_to_the_runner(
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test that every option reaches discovery and the runner unchanged."""
    received: dict[str, object] = {}
    entry = tools.core.evidence.EntryPoint('wiki/a/evidence/main.py', 'wiki/a', 'owner')

    def discover_evidence(
        root: pathlib.Path, **kwargs: object
    ) -> tuple[list[tools.core.evidence.EntryPoint], list[tools.core.evidence.Gap]]:
        received.update(root=root, **kwargs)
        return [entry], []

    def run_evidence(
        root: pathlib.Path,
        entries: list[tools.core.evidence.EntryPoint],
        gaps: list[tools.core.evidence.Gap],
        **kwargs: object,
    ) -> tools.core.evidence.RunResult:
        received.update(entries=entries, gaps=gaps, **kwargs)
        results = (tools.core.evidence.ProgramResult(entry, 'PASS', detail='0.1 s'),)
        return tools.core.evidence.RunResult(results, (), tmp_path / 'r.jsonl')

    # stub only the result boundary; core tests own the runner's decisions
    monkeypatch.setattr(tools.core.evidence, 'discover_evidence', discover_evidence)
    monkeypatch.setattr(tools.core.evidence, 'run_evidence', run_evidence)
    app = evidence(typer.Typer())
    arguments = [
        '--path',
        f'{tmp_path}',
        '--quick',
        '--lean',
        '--jobs',
        '2',
        '--select',
        'wiki/a',
        '--select',
        'wiki/b',
        '--stop-file',
        'tmp/STOP',
        '--report',
        'tmp/r.jsonl',
    ]
    result = CliRunner().invoke(app, arguments)
    assert result.exit_code == 0, result.output
    assert received.pop('on_result') is not None
    assert received == {
        'root': tmp_path.resolve(),
        'select': ('wiki/a', 'wiki/b'),
        'entries': [entry],
        'gaps': [],
        'jobs': 2,
        'report': pathlib.Path('tmp/r.jsonl'),
        'stop_file': pathlib.Path('tmp/STOP'),
        'quick': True,
        'lean': True,
    }
    assert result.stdout == 'Evidence run passed.\n'


def test_lead_audit_reports_findings_with_exit_codes(tmp_path: pathlib.Path) -> None:
    """Test the stream split, the summary, the final line and the exit codes."""
    root = _lead_repository(tmp_path)
    # a clean tree passes, with the summary as a disclosure on stderr
    result = run_collatz(root, 'lead-audit')
    assert result.returncode == 0, (result.stdout, result.stderr)
    assert result.stdout == 'Lead audit passed.\n'
    assert result.stderr == 'lead audit: 1 lead page(s), 0 finding(s)\n'
    # a defective page puts its findings and the summary on stdout and exits 1
    write_page(
        root / 'wiki' / 'research' / 'leads' / 'second' / '_index.md',
        '---',
        'status: open',
        'problems: [7]',
        '---',
    )
    result = run_collatz(tmp_path, 'lead-audit', '--path', f'{root}')
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert result.stdout == (
        'wiki/research/leads/second/_index.md: missing research_state'
        ' (one of candidate, ready, blocked, deferred, closed)\n'
        'wiki/research/leads/second/_index.md: missing review_status'
        ' (one of unreviewed, reviewed, needs_update)\n'
        "wiki/research/leads/second/_index.md: forbidden key 'status'\n"
        'lead audit: 2 lead page(s), 3 finding(s)\n'
    )
    assert result.stderr == ''


@pytest.mark.parametrize(
    argnames=('root', 'message'),
    argvalues=[
        ('missing', 'Error: No repository at '),
        ('not a checkout', 'not a git repository'),
    ],
    ids=['missing', 'not a checkout'],
)
def test_lead_audit_reports_unusable_roots_as_command_errors(
    tmp_path: pathlib.Path,
    root: str,
    message: str,
) -> None:
    """Test that a missing root or one outside a checkout exits 2 on stderr."""
    path = tmp_path / 'repo'
    if root == 'not a checkout':
        write_page(path / 'wiki' / '_index.md', f'# {MATH_DIR}')
    result = run_collatz(tmp_path, 'lead-audit', '--path', f'{path}')
    assert result.returncode == 2, (result.stdout, result.stderr)
    assert result.stdout == ''
    assert message in result.stderr
    assert 'Traceback' not in result.stderr


def test_license_audit_reports_findings_with_exit_codes(tmp_path: pathlib.Path) -> None:
    """Test the stream split, the summary, the final line and the exit codes."""
    root = _license_repository(tmp_path)
    # a clean library passes, with the summary as a disclosure on stderr
    result = run_collatz(root, 'license-audit')
    assert result.returncode == 0, (result.stdout, result.stderr)
    assert result.stdout == 'License audit passed.\n'
    assert (
        result.stderr == 'license-audit: 1 cards, 1 held files, 0 findings, 0 notes\n'
    )
    # a defective card puts its finding on stdout and exits 1, the summary
    # staying on stderr
    second = root / 'library' / 'second'
    second.mkdir()
    (second / 'second.pdf').write_bytes(b'')
    write_page(second / 'second.md', 'The paper.')
    (second / 'figure.png').write_bytes(b'')
    write_page(second / '_index.md', '---', 'name: second', '---')
    result = run_collatz(tmp_path, 'license-audit', '--path', f'{root}')
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert result.stdout == (
        'library/second/_index.md: missing license (holds figure.png, second.pdf)\n'
    )
    assert (
        result.stderr == 'license-audit: 2 cards, 3 held files, 1 findings, 0 notes\n'
    )


@pytest.mark.parametrize(
    argnames=('root', 'message'),
    argvalues=[
        ('missing', 'Error: No repository at '),
        ('not a checkout', 'not a git repository'),
    ],
    ids=['missing', 'not a checkout'],
)
def test_license_audit_reports_unusable_roots_as_command_errors(
    tmp_path: pathlib.Path,
    root: str,
    message: str,
) -> None:
    """Test that a missing root or one outside a checkout exits 2 on stderr."""
    path = tmp_path / 'repo'
    if root == 'not a checkout':
        write_page(path / 'wiki' / '_index.md', f'# {MATH_DIR}')
    result = run_collatz(tmp_path, 'license-audit', '--path', f'{path}')
    assert result.returncode == 2, (result.stdout, result.stderr)
    assert result.stdout == ''
    assert message in result.stderr
    assert 'Traceback' not in result.stderr


def test_problem_claims_reports_findings_with_exit_codes(
    tmp_path: pathlib.Path,
) -> None:
    """Test the stream split, the final line, the scoped write and the exit codes."""
    root = tmp_path / 'repo'
    first = _problem_page(root, 'first', 'open', 'none')
    notes = 'Schema checks read the claims as recorded and award no standing.\n'
    # a clean tree passes, with the notes as disclosures on stderr
    result = run_collatz(root, 'problem-claims')
    assert result.returncode == 0, (result.stdout, result.stderr)
    assert result.stdout == 'Problem claims check passed.\n'
    assert result.stderr == (
        '1 problem(s); 0 claim page(s); 0 provisional standing(s) without a claim'
        ' page; 0 claim page(s) without authors\n' + notes
    )
    # a provisional standing without a claim page is counted, and with
    # --settled a finding on stdout with exit 1
    _problem_page(root, 'second', 'solved', 'proved')
    result = run_collatz(root, 'problem-claims')
    assert result.returncode == 0, (result.stdout, result.stderr)
    result = run_collatz(tmp_path, 'problem-claims', '--path', f'{root}', '--settled')
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert result.stdout == (
        "wiki/problems/collatz/second/_index.md: provisional 'solved'/'proved' with"
        ' no claim page\n'
    )
    assert result.stderr == (
        '2 problem(s); 0 claim page(s); 1 provisional standing(s) without a claim'
        ' page; 0 claim page(s) without authors\n' + notes
    )
    # --write --problem writes and checks the named problem alone
    _problem_page(root, 'first', 'open', 'none', claimed=True)
    third = _problem_page(root, 'third', 'open', 'none', claimed=True)
    untouched = third.read_text(encoding='utf-8')
    result = run_collatz(root, 'problem-claims', '--write', '--problem', 'first')
    assert result.returncode == 0, (result.stdout, result.stderr)
    assert result.stdout == 'Problem claims check passed.\n'
    assert result.stderr == (
        'wrote wiki/problems/collatz/first/_index.md\n'
        '1 problem(s); 1 claim page(s); 0 provisional standing(s) without a claim'
        ' page; 0 claim page(s) without authors\n' + notes
    )
    assert 'status: solved\nclaim: proved\n' in first.read_text(encoding='utf-8')
    assert third.read_text(encoding='utf-8') == untouched
    # an unknown problem folder is a finding
    result = run_collatz(root, 'problem-claims', '--problem', 'nowhere')
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert result.stdout == 'nowhere: no problem folder of that name\n'


@pytest.mark.parametrize(
    argnames=('root', 'message'),
    argvalues=[
        ('missing', 'Error: No repository at '),
        ('no problems', 'Error: No problem directory at '),
    ],
    ids=['missing', 'no problems'],
)
def test_problem_claims_reports_unusable_roots_as_command_errors(
    tmp_path: pathlib.Path,
    root: str,
    message: str,
) -> None:
    """Test that a missing root or one without a problems tree exits 2 on stderr."""
    path = tmp_path / 'repo'
    if root == 'no problems':
        write_page(path / 'wiki' / '_index.md', f'# {MATH_DIR}')
    result = run_collatz(tmp_path, 'problem-claims', '--path', f'{path}')
    assert result.returncode == 2, (result.stdout, result.stderr)
    assert result.stdout == ''
    assert message in result.stderr
    assert 'Traceback' not in result.stderr


def test_reflint_command_reports_findings_with_exit_codes(
    tmp_path: pathlib.Path,
) -> None:
    """Test that reflint separates findings (stdout, exit 1) from notes (stderr)."""
    # a healthy scratch repository lints clean with the lean skip note
    write_claim(tmp_path / 'wiki', 'wall', 1, 'first')
    run_collatz(tmp_path, 'ledger')
    write_page(
        tmp_path / 'docs' / 'anatomy.md',
        '# anatomy',
        '',
        'The [ledger](../wiki/lemmas.md) is generated.',
    )
    result = run_collatz(tmp_path, 'reflint')
    assert result.returncode == 0, (result.stdout, result.stderr)
    assert result.stdout == 'No reference issues found.\n'
    assert 'lean/ absent; manifest cross-check skipped' in result.stderr
    # a broken reference turns into a finding on stdout with exit 1
    write_page(
        tmp_path / 'docs' / 'broken.md',
        '# broken',
        '',
        'See [gone](missing.md).',
    )
    result = run_collatz(tmp_path, 'reflint', '--path', f'{tmp_path}')
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert "docs/broken.md:3: broken reference 'missing.md'" in result.stdout


def test_display_gate_command_reports_hits_and_findings_with_exit_codes(
    tmp_path: pathlib.Path,
) -> None:
    """Test that the gate separates honest hits (stderr) from findings (stdout)."""
    # a scratch tree carrying the register and one exact display passes
    write_registered_displays(tmp_path)
    page = write_page(
        tmp_path / 'wiki' / 'theory' / 'wall' / 'L1_first' / '_index.md',
        '# L1_first',
        '',
        'The share is 27/64 = 0.421875 of the window.',
    )
    result = run_collatz(tmp_path, 'display-gate')
    assert result.returncode == 0, (result.stdout, result.stderr)
    # the stream convention: issues on stdout, notes (hits, summary) on stderr
    assert (
        'EXACT      wiki/theory/wall/L1_first/_index.md:3  `27/64 = 0.421875`'
        '  exact=27/64\n'
    ) in result.stderr
    assert 'offending: 0; other issues: 0' in result.stderr
    assert result.stdout == 'Display extinction passed.\n'
    # a rounded-up equality is a finding on stdout with exit 1
    page.write_text(
        page.read_text(encoding='utf-8') + 'Rounded, 55/128 = 0.4297.\n',
        encoding='utf-8',
    )
    result = run_collatz(tmp_path, 'display-gate', '--path', f'{tmp_path}')
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert result.stdout.startswith(
        'ROUND-UP   wiki/theory/wall/L1_first/_index.md:4  `55/128 = 0.4297`'
    )
    assert 'offending: 1; other issues: 0' in result.stderr
    assert 'Display extinction passed.' not in result.stdout


@pytest.mark.parametrize(
    'prefixes',
    [(), ('.worktrees/', 'private-runtime/')],
)
def test_screen_exclusions_are_optional_and_repeatable(
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
    prefixes: tuple[str, ...],
) -> None:
    """Test the CLI preserves explicit exclusions and supplies none by default."""
    received = {}

    def run_screen(
        root: pathlib.Path, **kwargs: object
    ) -> tools.core.screen.ScreenResult:
        received.update(kwargs)
        return tools.core.screen.ScreenResult(lines=['FINAL: PASS'])

    monkeypatch.setattr(tools.core.screen, 'run_screen', run_screen)
    app = screen(typer.Typer())
    args = [
        '--path',
        str(tmp_path),
        '--owner',
        'contributor',
        '--docket',
        'wiki/research',
        '--target',
        'main',
        '--candidate',
        'topic',
    ]
    for prefix in prefixes:
        args.extend(['--exclude-prefix', prefix])
    result = CliRunner().invoke(app, args)
    assert result.exit_code == 0, result.output
    assert received['exclude_prefix'] == prefixes


@pytest.mark.parametrize(
    ('args', 'option'),
    [
        # the optional id block is one ordered pair of integers
        (('--id-block', ''), '--id-block'),
        (('--id-block', '1'), '--id-block'),
        (('--id-block', '1:2:3'), '--id-block'),
        (('--id-block', 'one:2'), '--id-block'),
        (('--id-block', '2:1'), '--id-block'),
        (('--id-block', ' 1:2'), '--id-block'),
        # docket prefixes and custody pairs cannot contain empty components
        (('--docket', ''), '--docket'),
        (('--docket', ',tools'), '--docket'),
        (('--docket', 'tools,,tests'), '--docket'),
        (('--docket', 'tools, '), '--docket'),
        (('--custody', 'tools'), '--custody'),
        (('--custody', '=contributor'), '--custody'),
        (('--custody', 'tools= '), '--custody'),
        (('--custody', 'tools=contributor=reviewer'), '--custody'),
        # admissions have a matching nonblank warrant and a waivable check/path
        (('--admit', 'C1:tools/file.py'), '--admit'),
        (('--warrant', 'reviewed'), '--warrant'),
        (('--admit', 'C5:tools/file.py', '--warrant', 'reviewed'), '--admit'),
        (('--admit', 'C1', '--warrant', 'reviewed'), '--admit'),
        (('--admit', 'C1: ', '--warrant', 'reviewed'), '--admit'),
        (('--admit', 'C1:tools/file.py', '--warrant', ''), '--warrant'),
        (('--admit', 'C1:tools/file.py', '--warrant', ' '), '--warrant'),
    ],
)
def test_screen_rejects_malformed_options_before_repository_access(
    tmp_path: pathlib.Path,
    args: tuple[str, ...],
    option: str,
) -> None:
    """Test malformed flags get usage errors before a missing root can reach core."""
    result = run_collatz(
        tmp_path,
        'screen',
        '--path',
        str(tmp_path / 'missing'),
        '--owner',
        'contributor',
        '--docket',
        'tools',
        '--target',
        'main',
        '--candidate',
        'topic',
        *args,
    )
    assert result.returncode == 2, (result.stdout, result.stderr)
    assert result.stdout == ''
    assert 'Usage:' in result.stderr
    assert 'Invalid value:' in result.stderr
    assert option in result.stderr
    assert 'No repository at ' not in result.stderr
    assert 'Traceback' not in result.stderr


@pytest.mark.parametrize(
    ('verdict', 'exit_code'),
    [('PASS', 0), ('FLAG', 0), ('BLOCK', 1), ('BASELINE', 2)],
)
def test_screen_propagates_verdicts_and_exit_codes(
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
    verdict: str,
    exit_code: int,
) -> None:
    """Test the command factory preserves the screen record on stdout and its code."""
    lines = [f'[{verdict}] check: synthetic result', f'FINAL: {verdict}']

    def run_screen(
        root: pathlib.Path, **kwargs: object
    ) -> tools.core.screen.ScreenResult:
        return tools.core.screen.ScreenResult(lines=lines, exit_code=exit_code)

    # stub only the result boundary; core tests own the screening decisions
    monkeypatch.setattr(tools.core.screen, 'run_screen', run_screen)
    app = screen(typer.Typer())
    result = CliRunner().invoke(
        app,
        [
            '--path',
            str(tmp_path),
            '--owner',
            'contributor',
            '--docket',
            'tools,tests',
            '--target',
            'main',
            '--candidate',
            'topic',
            '--id-block',
            '+1:2',
            '--custody',
            'tools=contributor',
            '--custody',
            'tests=reviewer',
            '--admit',
            'C1:tools/file.py',
            '--warrant',
            'Scope reviewed.',
            '--admit',
            'C2:tests/file.py',
            '--warrant',
            'Custody reviewed.',
        ],
    )
    assert result.exit_code == exit_code, result.output
    assert result.stdout == '\n'.join(lines) + '\n'
    assert result.stderr == ''


@pytest.mark.parametrize('layout', ['clone', 'worktree'])
@pytest.mark.parametrize('prefix', ['.worktrees', 'tmp', 'wiki/tmp'])
@pytest.mark.parametrize('record_kind', ['directory', 'file', 'symlink'])
def test_install_hooks_plants_the_pre_push_backstop(
    tmp_path: pathlib.Path,
    layout: str,
    prefix: str,
    record_kind: str,
) -> None:
    """Reject runtime tips while allowing clean trees and historical records."""
    # stand up a scratch clone with one commit and a local bare remote
    remote = tmp_path / 'remote.git'
    remote.mkdir()
    run_git(remote, 'init', '--bare')
    clone = tmp_path / 'clone'
    clone.mkdir()
    run_git(clone, 'init', '-b', 'main')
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
    # the install writes the hook executable into the common hooks dir and
    # names that resolved location, wherever the checkout sits
    result = run_collatz(root, 'install-hooks')
    assert result.returncode == 0, result.stderr
    hook = clone / '.git' / 'hooks' / 'pre-push'
    assert result.stdout == f'Wrote {hook.resolve()}.\n'
    assert os.access(hook, os.X_OK)
    # a clean main or contribution branch can be published
    result = run_git(root, 'push', 'origin', 'HEAD')
    assert result.returncode == 0, result.stderr
    branch = run_git(root, 'branch', '--show-current').stdout.strip()
    initial_oid = run_git(root, 'rev-parse', 'HEAD').stdout.strip()
    # private prefixes in the pushed tip are rejected whole, even when
    # ignored locally
    record = root / prefix
    if record_kind == 'directory':
        record = record / 'run.txt'
    record.parent.mkdir(parents=True, exist_ok=True)
    if record_kind == 'symlink':
        record.symlink_to(os.path.relpath(root / 'readme.md', record.parent))
    else:
        record.write_text('runtime record\n', encoding='utf-8')
    record_path = str(record.relative_to(root))
    run_git(root, 'add', '-f', record_path)
    run_git(root, 'commit', '-m', 'local runtime record')
    result = run_git(root, 'push', 'origin', 'HEAD', check=False)
    assert result.returncode != 0, result.stdout
    assert 'runtime records in pushed tip' in result.stderr
    assert record_path in result.stderr
    assert (
        run_git(remote, 'rev-parse', f'refs/heads/{branch}').stdout.strip()
        == initial_oid
    )
    # the publication rule examines the tip, deliberately not its ancestry
    run_git(root, 'rm', record_path)
    run_git(root, 'commit', '-m', 'remove runtime record from published tree')
    result = run_git(root, 'push', 'origin', 'HEAD')
    assert result.returncode == 0, result.stderr
    # re-running converges: the hook is already current
    result = run_collatz(root, 'install-hooks')
    assert result.returncode == 0, result.stderr
    assert result.stdout == f'{hook.resolve()} is up to date.\n'


def test_install_hooks_checks_every_ref_and_skips_deletions(
    tmp_path: pathlib.Path,
) -> None:
    """A later dirty ref blocks a batch, while deleting that ref is allowed."""
    remote = tmp_path / 'remote.git'
    remote.mkdir()
    run_git(remote, 'init', '--bare')
    clone = tmp_path / 'clone'
    clone.mkdir()
    run_git(clone, 'init', '-b', 'main')
    run_git(clone, 'remote', 'add', 'origin', f'{remote}')
    run_git(clone, 'config', 'user.name', 'tools')
    run_git(clone, 'config', 'user.email', 'tools@collatz.test')
    (clone / 'readme.md').write_text('# scratch\n', encoding='utf-8')
    run_git(clone, 'add', 'readme.md')
    run_git(clone, 'commit', '-m', 'scratch')
    run_git(clone, 'branch', 'a-clean')
    run_git(clone, 'checkout', '-b', 'z-runtime')
    (clone / 'tmp').mkdir()
    (clone / 'tmp' / 'run.txt').write_text('runtime record\n', encoding='utf-8')
    run_git(clone, 'add', '-f', 'tmp/run.txt')
    run_git(clone, 'commit', '-m', 'local runtime record')
    run_git(clone, 'checkout', 'main')
    result = run_collatz(clone, 'install-hooks')
    assert result.returncode == 0, result.stderr
    # Inspect all pushed refs, including ones other than the checked-out branch.
    result = run_git(clone, 'push', 'origin', 'a-clean', 'z-runtime', check=False)
    assert result.returncode != 0, result.stdout
    assert 'runtime records in pushed tip refs/heads/z-runtime' in result.stderr
    assert not any((remote / 'refs' / 'heads').iterdir())
    # Seed only this disposable remote with a dirty ref to exercise deletion.
    result = run_git(clone, 'push', '--no-verify', 'origin', 'z-runtime')
    assert result.returncode == 0, result.stderr
    result = run_git(clone, 'push', 'origin', 'a-clean', ':z-runtime')
    assert result.returncode == 0, result.stderr
    assert (
        run_git(remote, 'rev-parse', '--verify', 'refs/heads/a-clean').returncode == 0
    )
    deleted = run_git(
        remote,
        'rev-parse',
        '--verify',
        'refs/heads/z-runtime',
        check=False,
    )
    assert deleted.returncode != 0


@pytest.mark.parametrize('stub', ['installed', 'bare'])
def test_install_hooks_replaces_git_lfs_own_hook(
    tmp_path: pathlib.Path,
    stub: str,
) -> None:
    """Replace Git LFS's pre-push stub, whose upload the hook performs itself."""
    # stand up a scratch clone with one commit and a local bare remote
    remote = tmp_path / 'remote.git'
    remote.mkdir()
    run_git(remote, 'init', '--bare')
    clone = tmp_path / 'clone'
    clone.mkdir()
    run_git(clone, 'init', '-b', 'main')
    run_git(clone, 'remote', 'add', 'origin', f'{remote}')
    run_git(clone, 'config', 'user.name', 'tools')
    run_git(clone, 'config', 'user.email', 'tools@collatz.test')
    (clone / 'readme.md').write_text('# scratch\n', encoding='utf-8')
    run_git(clone, 'add', 'readme.md')
    run_git(clone, 'commit', '-m', 'scratch')
    # Git LFS's own hook: the stub `git lfs install` writes today, guarding
    # for the binary, or the bare command older releases wrote
    hook = clone / '.git' / 'hooks' / 'pre-push'
    if stub == 'installed':
        run_git(clone, 'lfs', 'install', '--local')
        assert 'git lfs pre-push "$@"' in hook.read_text(encoding='utf-8')
    else:
        hook.parent.mkdir(exist_ok=True)
        hook.write_text('#!/bin/sh\ngit lfs pre-push "$@"\n', encoding='utf-8')
    # the installer replaces the stub and names the hook it wrote
    result = run_collatz(clone, 'install-hooks')
    assert result.returncode == 0, result.stderr
    assert result.stdout == f'Wrote {hook.resolve()}.\n'
    content = hook.read_text(encoding='utf-8')
    assert 'collatz publication guard' in content
    assert 'git lfs pre-push "$@"' in content
    assert os.access(hook, os.X_OK)
    # the replaced hook still publishes a clean tip, LFS leg included
    result = run_git(clone, 'push', 'origin', 'main')
    assert result.returncode == 0, result.stderr
    # re-running converges: the hook is already current
    result = run_collatz(clone, 'install-hooks')
    assert result.returncode == 0, result.stderr
    assert result.stdout == f'{hook.resolve()} is up to date.\n'


@pytest.mark.parametrize('layout', ['clone', 'worktree'])
@pytest.mark.parametrize(
    'foreign',
    ['#!/bin/sh\nexit 0\n', '#!/bin/sh\ngit lfs pre-push "$@"\n./check.sh\n'],
)
def test_install_hooks_never_clobbers_a_foreign_hook(
    tmp_path: pathlib.Path,
    layout: str,
    foreign: str,
) -> None:
    """Test that a pre-push hook the installer did not write is refused."""
    # a scratch repository carrying somebody else's pre-push hook, including
    # one that runs the LFS upload among other commands
    clone = tmp_path / 'clone'
    clone.mkdir()
    run_git(clone, 'init')
    hook = clone / '.git' / 'hooks' / 'pre-push'
    hook.parent.mkdir(exist_ok=True)
    hook.write_text(foreign, encoding='utf-8')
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
    result = run_collatz(root, 'install-hooks')
    assert result.returncode == 2, result.stdout
    assert result.stderr.startswith('Error: Unrecognized pre-push hook at:')
    assert hook.read_text(encoding='utf-8') == foreign
    # off a git repository, the failure is clean too
    plain = clone / 'plain'
    plain.mkdir()
    result = run_collatz(plain, 'install-hooks')
    assert result.returncode == 2, result.stdout
    assert result.stderr.startswith('Error: No git directory at:')


# ------ helpers


def _evidence_repository(tmp_path: pathlib.Path) -> pathlib.Path:
    """Build a committed checkout with one passing owner and ignored scratch."""
    root = tmp_path / 'repo'
    write_page(root / '.gitignore', 'tmp/')
    write_page(root / 'wiki' / '_index.md', f'# {MATH_DIR}')
    write_page(
        root / 'wiki' / 'theory' / 'wall' / 'L1_first' / 'evidence' / 'main.py',
        'import sys',
        'sys.exit(0)',
    )
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    return root


def _lead_repository(tmp_path: pathlib.Path) -> pathlib.Path:
    """Build a committed checkout with one valid lead page."""
    root = tmp_path / 'repo'
    write_page(root / 'wiki' / '_index.md', f'# {MATH_DIR}')
    write_page(
        root / 'wiki' / 'research' / 'leads' / 'first' / '_index.md',
        '---',
        'research_state: candidate',
        'review_status: unreviewed',
        'problems: [158]',
        '---',
    )
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    return root


def _license_repository(tmp_path: pathlib.Path) -> pathlib.Path:
    """Build a committed checkout with one library card holding a licensed PDF and its transcription."""
    root = tmp_path / 'repo'
    write_page(root / 'wiki' / '_index.md', f'# {MATH_DIR}')
    first = root / 'library' / 'first'
    first.mkdir(parents=True)
    (first / 'first.pdf').write_bytes(b'')
    write_page(first / 'first.md', 'The paper.')
    write_page(first / '_index.md', '---', 'license: CC-BY-4.0', '---')
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    return root


def _problem_page(
    root: pathlib.Path,
    slug: str,
    status: str,
    claim: str,
    *,
    claimed: bool = False,
) -> pathlib.Path:
    """Write one problem page, with an accepted full claim page when ``claimed``."""
    folder = root / 'wiki' / 'problems' / 'collatz' / slug
    page = write_page(
        folder / '_index.md',
        '---',
        f'name: problems/collatz/{slug}',
        'desc: A synthetic question.',
        'tags: [collatz]',
        f'status: {status}',
        f'claim: {claim}',
        '---',
        '',
        '***',
        '',
        '**Statement.** A synthetic question.',
    )
    if claimed:
        write_page(
            folder / 'claims' / '2026_01_02_claimant.md',
            '---',
            'desc: A synthetic claim.',
            'authors:',
            '- A. Claimant',
            'status: accepted',
            'claim: proved',
            'scope: full',
            'evidence:',
            '- refereed',
            'published: 2026-01-02',
            'submitted: 2026-01-02',
            'links:',
            '- url: https://example.org/paper',
            '  kind: paper',
            '---',
            '',
            '***',
            '',
            '**Depends on.** Nothing beyond the cited paper.',
        )
    return page
