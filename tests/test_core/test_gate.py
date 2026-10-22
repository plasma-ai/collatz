"""Test the ``tools.core.gate`` module."""

from __future__ import annotations

import hashlib
import json
import os
import pathlib
import shlex
import shutil
import subprocess
import sys

import pytest

import tools.core.gate
from tools.core.gate import run_gate
from tools.core.ledger import write_views

from .._helpers import run_git, write_claim, write_page

__all__ = [
    'test_gate_passes_a_healthy_tree_with_visible_skips',
    'test_wiki_lint_failure_reports_issues_before_advisory_notes',
    'test_wiki_lint_command_errors_keep_their_diagnostics',
    'test_wiki_lint_advisory_notes_do_not_fail_the_gate',
    'test_wiki_lint_stale_wikilinks_fail_the_gate',
    'test_gate_fails_on_a_stale_ledger_leg',
    'test_gate_collects_root_tests_and_package_doctests_only',
    'test_missing_pytest_configuration_fails_without_starting_pytest',
    'test_intake_skips_only_the_repository_tests',
    'test_missing_required_roots_fail_their_legs_by_name',
    'test_lean_leg_skips_by_default_and_never_silently_certifies',
    'test_untrackable_lean_tree_runs_the_leg_and_states_why',
    'test_precommit_covers_all_existing_working_files',
    'test_precommit_does_not_follow_working_tree_symlinks',
    'test_precommit_fails_closed_on_unenumerable_working_files',
    'test_precommit_failures_name_the_hook_and_the_files_written',
    'test_lean_if_changed_writes_a_receipt_then_skips_unchanged_inputs',
    'test_lean_if_changed_revalidates_untrusted_receipts',
    'test_lean_gate_requires_a_fresh_selftest_stamp',
    'test_lean_changes_invalidate_the_receipt',
    'test_receipt_ignores_lake_runtime_and_travels_between_worktrees',
    'test_lean_failures_and_shifting_inputs_write_no_receipt',
    'test_strict_fails_unavailable_tools_and_keeps_deliberate_skips',
]

#: the Lean leg's name in the battery summary
_LEAN_LEG = 'lean build+audit+stamp'

#: the receipt-match detail, lifted verbatim from docs/tools.md
_RECEIPT_SKIP = (
    'unchanged inputs previously validated (receipt lean/.lake/validated.json)'
)

#: the changed-inputs detail, lifted verbatim from docs/tools.md
_CHANGED_INPUTS = (
    'inputs under lean/ changed during validation; rerun the gate (no receipt written)'
)


def _lint_report(*rows: dict[str, str]) -> str:
    """Render a ``wiki lint --json`` document carrying ``rows``, issues and notes."""
    issues = [row for row in rows if row['severity'] == 'issue']
    notes = [row for row in rows if row['severity'] == 'note']
    summary = {'issues': len(issues), 'notes': len(notes)}
    return json.dumps({'issues': issues, 'notes': notes, 'summary': summary})


def _lint_row(severity: str, kind: str, text: str) -> dict[str, str]:
    """Build one ``wiki lint --json`` finding of ``kind`` with its rendered ``text``."""
    return {'severity': severity, 'kind': kind, 'path': 'page.md', 'text': text}


def _warm_cache(root: pathlib.Path) -> None:
    """Give ``root``'s lean project a warm cache: a compiled mathlib root object."""
    write_page(
        root
        / 'lean'
        / '.lake'
        / 'packages'
        / 'mathlib'
        / '.lake'
        / 'build'
        / 'lib'
        / 'lean'
        / 'Mathlib.olean',
        'object code',
    )


def _lean_project(root: pathlib.Path) -> None:
    """Build a tiny Lean surface using the real gate and a fresh fixture stamp."""
    scripts = pathlib.Path(__file__).resolve().parents[2] / 'lean' / 'scripts'
    shutil.copytree(scripts, root / 'lean' / 'scripts')
    write_page(root / 'lean' / 'lakefile.toml', 'name = "collatz"')
    write_page(root / 'lean' / 'lake-manifest.json', '{}')
    write_page(root / 'lean' / 'lean-toolchain', 'fixture-toolchain')
    write_page(root / 'lean' / 'Manifest.json', '[]')
    write_page(root / 'lean' / 'Collatz' / 'Basic.lean', 'theorem t : True := trivial')
    write_page(root / 'lean' / 'Audit' / 'Main.lean', '-- fixture audit surface')
    digest = subprocess.run(
        ['bash', 'scripts/selftest_digest.sh'],
        cwd=root / 'lean',
        check=True,
        capture_output=True,
        text=True,
    )
    (root / 'lean' / 'scripts' / 'selftest.stamp').write_text(
        digest.stdout, encoding='utf-8'
    )
    _warm_cache(root)


def _repository(root: pathlib.Path) -> None:
    """Create the required surfaces for a synthetic gate repository."""
    write_claim(root / 'wiki', 'wall', 1, 'first')
    write_views(root / 'wiki')
    write_page(
        root / 'wiki' / 'problems' / 'area' / 'question' / '_index.md',
        '---',
        'desc: A synthetic problem.',
        'tags: [collatz]',
        'status: open',
        'claim: none',
        '---',
        '',
        '***',
        '',
        '**Statement.** A synthetic question.',
    )
    write_page(root / 'docs' / '_index.md', '# docs')
    write_page(root / 'library' / '_index.md', '# library')
    write_page(root / 'tests' / 'test_root.py', 'def test_root():', '    assert True')
    write_page(root / 'tools' / '__init__.py', '"""A fixture package."""')
    write_page(root / 'pyproject.toml', '[tool.pytest.ini_options]')
    write_page(root / '.pre-commit-config.yaml', 'repos: []')


@pytest.fixture
def stub_binaries(monkeypatch: pytest.MonkeyPatch) -> dict[str, int]:
    """Stub unrelated subprocess legs green while keeping the Lean shell real."""
    calls: dict[str, int] = {}
    real = tools.core.gate._run_binary

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        calls[name] = calls.get(name, 0) + 1
        if name == 'bash':
            return real(name, *args, cwd=cwd)
        # a clean wiki lint reports its findings as one JSON document
        stdout = _lint_report() if (name, *args[:1]) == ('wiki', 'lint') else ''
        return subprocess.CompletedProcess(
            args=(name, *args), returncode=0, stdout=stdout, stderr=''
        )

    monkeypatch.setattr(tools.core.gate, '_run_binary', runner)

    # the display audit's registered corpus sites do not exist on a
    # scratch tree; stub the leg clean (its own suite covers it)
    class _CleanDisplay:
        clean = True
        offending: tuple = ()
        issues: tuple = ()

    monkeypatch.setattr(
        tools.core.gate.tools.core.display_extinction,
        'audit_display_extinction',
        lambda root: _CleanDisplay(),
    )
    return calls


@pytest.fixture
def fake_lake(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
) -> pathlib.Path:
    """Replace the external Lean toolchain with a logged, controllable executable."""
    binary = write_page(
        tmp_path / 'bin' / 'lake',
        '#!/bin/sh',
        'printf "%s\\n" "$*" >> "$LEAN_TEST_CALLS"',
        'case "$*" in',
        '  build)',
        '    if [ "${LEAN_TEST_SCENARIO:-}" = "build fails" ]; then',
        '      echo "lake said no" >&2; exit 1',
        '    fi',
        '    if [ "${LEAN_TEST_SCENARIO:-}" = "inputs change during validation" ]; then',
        '      printf "%s\\n" "-- changed during build" >> Collatz/Basic.lean',
        '    fi',
        '    ;;',
        '  "exe audit --check")',
        '    if [ "${LEAN_TEST_SCENARIO:-}" = "audit fails" ]; then',
        '      echo "lake said no" >&2; exit 1',
        '    fi',
        '    ;;',
        '  *) echo "unexpected lake command: $*" >&2; exit 2 ;;',
        'esac',
    )
    binary.chmod(0o755)
    calls = tmp_path / 'lake-calls.log'
    monkeypatch.setenv('PATH', f'{binary.parent}{os.pathsep}{os.environ["PATH"]}')
    monkeypatch.setenv('LEAN_TEST_CALLS', str(calls))
    monkeypatch.delenv('LEAN_TEST_SCENARIO', raising=False)
    return calls


@pytest.fixture
def lean_repo(tmp_path: pathlib.Path) -> pathlib.Path:
    """Build a committed checkout with current views and a warm lean/ project."""
    # a current math tree beside a small lean project with its manifest
    root = tmp_path / 'repo'
    write_claim(root / 'wiki', 'wall', 1, 'first')
    write_views(root / 'wiki')
    write_page(root / '.gitignore', '.lake/', '*.log')
    _lean_project(root)
    # commit everything trackable
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    return root


def test_gate_passes_a_healthy_tree_with_visible_skips(
    tmp_path: pathlib.Path, stub_binaries: dict[str, int]
) -> None:
    """Test that a healthy tree passes, the unrequested Lean leg reported visibly."""
    _repository(tmp_path)
    run_git(tmp_path, 'init', '-q', '-b', 'main')
    run_git(tmp_path, 'add', '-A')
    run_git(tmp_path, 'commit', '-qm', 'seed')
    legs = run_gate(tmp_path)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['ledger --check'].state == 'PASS'
    assert by_name['problem claims'].state == 'PASS'
    assert '1 problem(s); 0 claim page(s)' in by_name['problem claims'].detail
    assert by_name['library licenses'].state == 'PASS'
    assert by_name['wiki wiki'].state == 'PASS'
    assert by_name['wiki library'].state == 'PASS'
    assert by_name['wiki docs'].state == 'PASS'
    assert by_name['reflint'].state == 'PASS'
    assert by_name['display-gate'].state == 'PASS'
    assert by_name['pytest'].state == 'PASS'
    assert by_name['pre-commit'].state == 'PASS'
    assert by_name['lean build+audit+stamp'].state == 'SKIPPED'
    assert not any(leg.failed for leg in legs)
    # the wiki legs ran update --check then lint, per root
    assert stub_binaries['wiki'] == 6


def test_wiki_lint_failure_reports_issues_before_advisory_notes(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Keep an actionable issue when later issues and notes exceed the summary."""
    (tmp_path / 'docs').mkdir()
    runner = tools.core.gate._run_binary
    issue = 'library/example.md:59: Hyphen dangle: rejoin the wrapped line.'
    report = _lint_report(
        _lint_row('issue', 'hyphen_dangle', issue),
        *[_lint_row('issue', 'hyphen_dangle', 'Another hard issue.')] * 100,
        *[_lint_row('note', 'desc_long', 'unrelated.md: advisory note')] * 100,
    )

    def lint(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if name == 'wiki' and args[0] == 'lint':
            return subprocess.CompletedProcess((name, *args), 1, report, '')
        return runner(name, *args, cwd=cwd)

    monkeypatch.setattr(tools.core.gate, '_run_binary', lint)
    leg = next(leg for leg in run_gate(tmp_path) if leg.name == 'wiki docs')
    assert leg.failed
    assert issue in leg.detail
    assert 'unrelated.md' not in leg.detail
    assert len(leg.detail) < 600


@pytest.mark.parametrize(('returncode', 'stdout'), [(1, ''), (2, 'Preparing wiki\n')])
def test_wiki_lint_command_errors_keep_their_diagnostics(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
    returncode: int,
    stdout: str,
) -> None:
    """An absent issue report must still expose a command's stderr failure."""
    (tmp_path / 'docs').mkdir()
    runner = tools.core.gate._run_binary

    def lint(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if name == 'wiki' and args[0] == 'lint':
            return subprocess.CompletedProcess(
                (name, *args), returncode, stdout=stdout, stderr='Invalid wiki settings'
            )
        return runner(name, *args, cwd=cwd)

    monkeypatch.setattr(tools.core.gate, '_run_binary', lint)
    leg = next(leg for leg in run_gate(tmp_path) if leg.name == 'wiki docs')
    assert leg.failed
    assert 'Invalid wiki settings' in leg.detail


def test_wiki_lint_advisory_notes_do_not_fail_the_gate(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The exit status remains authoritative when lint returns only notes."""
    (tmp_path / 'docs').mkdir()
    runner = tools.core.gate._run_binary

    report = _lint_report(
        *[_lint_row('note', 'desc_long', 'page.md: advisory note')] * 30
    )

    def lint(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if name == 'wiki' and args[0] == 'lint':
            return subprocess.CompletedProcess((name, *args), 0, report, '')
        return runner(name, *args, cwd=cwd)

    monkeypatch.setattr(tools.core.gate, '_run_binary', lint)
    leg = next(leg for leg in run_gate(tmp_path) if leg.name == 'wiki docs')
    assert leg.state == 'PASS'
    assert leg.detail == ''


def test_wiki_lint_stale_wikilinks_fail_the_gate(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A stale wikilink fails the leg although wiki lint reports it as a note."""
    (tmp_path / 'docs').mkdir()
    runner = tools.core.gate._run_binary
    stale = 'guide.md: Stale link [[absent]]'
    report = _lint_report(
        _lint_row('note', 'desc_long', 'page.md: advisory note'),
        _lint_row('note', 'link_stale', stale),
    )
    arguments = []

    def lint(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if name == 'wiki' and args[0] == 'lint':
            arguments.append(args)
            return subprocess.CompletedProcess((name, *args), 0, report, '')
        return runner(name, *args, cwd=cwd)

    monkeypatch.setattr(tools.core.gate, '_run_binary', lint)
    leg = next(leg for leg in run_gate(tmp_path) if leg.name == 'wiki docs')
    assert leg.failed
    assert leg.detail == f'lint: {stale}'
    assert ('lint', '--path', 'docs', '--json') in arguments


def test_gate_fails_on_a_stale_ledger_leg(
    tmp_path: pathlib.Path, stub_binaries: dict[str, int]
) -> None:
    """Test that a stale generated view fails its leg, named."""
    write_claim(tmp_path / 'wiki', 'wall', 1, 'first')
    write_views(tmp_path / 'wiki')
    write_claim(tmp_path / 'wiki', 'wall', 2, 'second')  # both views now stale
    legs = run_gate(tmp_path)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['ledger --check'].failed
    assert 'stale: lemmas.md, standing.md' in by_name['ledger --check'].detail
    # a hand-edited standing view alone fails the leg by its name alone
    write_views(tmp_path / 'wiki')
    standing = tmp_path / 'wiki' / 'standing.md'
    standing.write_text(
        standing.read_text(encoding='utf-8') + 'hand edit\n', encoding='utf-8'
    )
    legs = run_gate(tmp_path)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['ledger --check'].failed
    assert 'stale: standing.md' in by_name['ledger --check'].detail


def test_gate_collects_root_tests_and_package_doctests_only(
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test root tests and package doctests gate without collecting evidence."""
    # each subprocess must read changed fixture source, not same-second bytecode
    monkeypatch.setenv('PYTHONDONTWRITEBYTECODE', '1')
    # the real root configuration drives collection; only the worker count changes
    shutil.copyfile(
        pathlib.Path(__file__).resolve().parents[2] / 'pyproject.toml',
        tmp_path / 'pyproject.toml',
    )
    monkeypatch.setenv('PYTEST_ADDOPTS', '-n 0')
    write_page(tmp_path / 'tools' / '__init__.py', '"""A fixture package."""')
    write_page(
        tmp_path / 'tools' / 'probe.py',
        '"""A checked example.',
        '',
        '>>> 2 + 2',
        '4',
        '"""',
    )
    test = tmp_path / 'tests' / 'test_probe.py'
    write_page(test, 'def test_probe():', '    assert True')
    for name in (
        'evidence/test_never_collect.py',
        'wiki/theory/fixture/evidence/test_never_collect.py',
        'scripts/test_never_collect.py',
    ):
        write_page(
            tmp_path / name,
            'raise RuntimeError("Mathematical evidence must not be collected.")',
        )
    # both intended roots are collected and unrelated programs stay untouched
    legs = run_gate(tmp_path, precommit=False)
    leg = next(leg for leg in legs if leg.name == 'pytest')
    assert leg.state == 'PASS', leg
    # a failure confined to the relocated tests still blocks the battery
    write_page(test, 'def test_probe():', '    assert False')
    legs = run_gate(tmp_path, precommit=False)
    leg = next(leg for leg in legs if leg.name == 'pytest')
    assert leg.state == 'FAIL', leg
    assert 'failed' in leg.detail, leg
    # a package doctest failure independently blocks the same leg
    write_page(test, 'def test_probe():', '    assert True')
    write_page(
        tmp_path / 'tools' / 'probe.py',
        '"""A failing example.',
        '',
        '>>> 2 + 2',
        '5',
        '"""',
    )
    legs = run_gate(tmp_path, precommit=False)
    leg = next(leg for leg in legs if leg.name == 'pytest')
    assert leg.state == 'FAIL', leg
    assert 'failed' in leg.detail, leg


def test_missing_pytest_configuration_fails_without_starting_pytest(
    tmp_path: pathlib.Path, stub_binaries: dict[str, int]
) -> None:
    """Test that missing pytest configuration is a named required-leg failure."""
    _repository(tmp_path)
    (tmp_path / 'pyproject.toml').unlink()
    by_name = {leg.name: leg for leg in run_gate(tmp_path, precommit=False)}
    assert by_name['pytest'].state == 'FAIL'
    assert by_name['pytest'].detail == 'missing pyproject.toml'
    assert by_name['pytest'].unavailable is False
    assert 'python' not in stub_binaries


@pytest.mark.parametrize('strict', [False, True])
def test_intake_skips_only_the_repository_tests(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
    strict: bool,
) -> None:
    """Test that --intake skips a failing test suite visibly and runs every other leg."""
    _repository(tmp_path)
    run_git(tmp_path, 'init', '-q', '-b', 'main')
    run_git(tmp_path, 'add', '-A')
    run_git(tmp_path, 'commit', '-qm', 'seed')
    green = tools.core.gate._run_binary
    suites: list[str] = []

    def failing_suite(
        name: str, *args: str, cwd: pathlib.Path
    ) -> subprocess.CompletedProcess:
        if name != 'python':
            return green(name, *args, cwd=cwd)
        suites.append(name)
        return subprocess.CompletedProcess(
            args=(name, *args), returncode=1, stdout='1 failed', stderr=''
        )

    monkeypatch.setattr(tools.core.gate, '_run_binary', failing_suite)
    # the full battery runs the suite and fails on it
    full = {leg.name: leg for leg in run_gate(tmp_path, strict=strict)}
    assert full['pytest'].state == 'FAIL'
    assert suites == ['python']
    # the intake battery runs every other leg and never starts the suite
    legs = run_gate(tmp_path, intake=True, strict=strict)
    assert [leg.name for leg in legs] == list(full)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['pytest'].state == 'SKIPPED'
    assert by_name['pytest'].detail == 'disabled by --intake'
    assert all(
        leg.state == 'PASS' for leg in legs if leg.name not in ('pytest', _LEAN_LEG)
    )
    assert not any(leg.failed for leg in legs)
    assert suites == ['python']


@pytest.mark.parametrize('strict', [False, True])
def test_missing_required_roots_fail_their_legs_by_name(
    tmp_path: pathlib.Path, stub_binaries: dict[str, int], strict: bool
) -> None:
    """Test that an absent corpus or wiki root fails its leg instead of skipping."""
    _repository(tmp_path)
    shutil.rmtree(tmp_path / 'wiki')
    shutil.rmtree(tmp_path / 'docs')
    legs = run_gate(tmp_path, precommit=False, strict=strict)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['ledger --check'].state == 'FAIL'
    assert by_name['ledger --check'].detail == 'missing required wiki/ root'
    assert by_name['wiki wiki'].state == 'FAIL'
    assert by_name['wiki wiki'].detail == 'missing required wiki/ root'
    assert by_name['wiki docs'].state == 'FAIL'
    assert by_name['wiki docs'].detail == 'missing required docs/ root'
    assert by_name['wiki library'].state == 'PASS'
    # a missing input is a failure of the request, never an unavailable tool
    assert not any(leg.unavailable for leg in legs)
    # only the present roots reached the wiki tool
    assert stub_binaries['wiki'] == 2


def test_lean_leg_skips_by_default_and_never_silently_certifies(
    tmp_path: pathlib.Path, fake_lake: pathlib.Path
) -> None:
    """Test that the lean leg runs only under a flag, else reports SKIPPED.

    A requested leg without the launcher fails by name. Off a git checkout
    there is no prospective tree to record, so both flags run the leg and
    neither writes a receipt.
    """
    write_claim(tmp_path / 'wiki', 'wall', 1, 'first')
    write_views(tmp_path / 'wiki')
    # a requested leg without the launcher fails by name and runs nothing
    legs = run_gate(tmp_path, lean=True)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['lean build+audit+stamp'].state == 'FAIL'
    assert by_name['lean build+audit+stamp'].detail == 'missing lean/scripts/gate.sh'
    assert not fake_lake.exists()
    _lean_project(tmp_path)
    legs = run_gate(tmp_path)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['lean build+audit+stamp'].state == 'SKIPPED'
    assert 'never certified' in by_name['lean build+audit+stamp'].detail
    assert by_name['lean build+audit+stamp'].unavailable is False
    assert not fake_lake.exists()
    # --lean runs the leg; off a git checkout no receipt can be recorded
    legs = run_gate(tmp_path, lean=True)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['lean build+audit+stamp'].state == 'PASS'
    assert by_name['lean build+audit+stamp'].detail == (
        'build, audit, and self-test stamp checked;'
        ' not a git checkout; no receipt written'
    )
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        'build',
        'exe audit --check',
    ]
    # --lean-if-changed falls back to running the leg, saying why
    legs = run_gate(tmp_path, lean_if_changed=True)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['lean build+audit+stamp'].state == 'PASS'
    assert by_name['lean build+audit+stamp'].detail == (
        'build, audit, and self-test stamp checked;'
        ' not a git checkout; no receipt written'
    )
    assert (
        fake_lake.read_text(encoding='utf-8').splitlines()
        == [
            'build',
            'exe audit --check',
        ]
        * 2
    )
    assert not (tmp_path / 'lean' / '.lake' / 'validated.json').exists()


def test_untrackable_lean_tree_runs_the_leg_and_states_why(
    tmp_path: pathlib.Path, fake_lake: pathlib.Path
) -> None:
    """Test that a lean/ tree Git cannot fingerprint runs the leg, saying why.

    A checkout whose lean/ holds only ignored content has no prospective
    tree, which is not the same as being outside a checkout: the detail
    carries Git's reason, the leg runs every time, and no receipt is
    written.
    """
    # a committed checkout whose entire lean/ project is ignored
    root = tmp_path / 'repo'
    write_claim(root / 'wiki', 'wall', 1, 'first')
    write_views(root / 'wiki')
    write_page(root / '.gitignore', 'lean/')
    _lean_project(root)
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    # the leg runs, the detail names git's reason, and nothing is recorded
    legs = run_gate(root, lean_if_changed=True)
    leg = _lean(legs)
    assert leg.state == 'PASS', leg
    assert leg.detail.startswith(
        'build, audit, and self-test stamp checked; no prospective lean/ tree ('
    )
    assert leg.detail.endswith('); no receipt written')
    assert 'prefix lean/ not found' in leg.detail
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        'build',
        'exe audit --check',
    ]
    assert not (root / tools.core.gate._LEAN_RECEIPT).exists()
    # with nothing recorded, the next conditional run runs the leg again
    legs = run_gate(root, lean_if_changed=True)
    assert _lean(legs).state == 'PASS'
    assert (
        fake_lake.read_text(encoding='utf-8').splitlines()
        == [
            'build',
            'exe audit --check',
        ]
        * 2
    )


def test_precommit_covers_all_existing_working_files(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test untracked coverage, ignored/deleted omissions, and complete batches."""
    run_git(tmp_path, 'init', '-q', '-b', 'main')
    write_page(
        tmp_path / '.pre-commit-config.yaml',
        'exclude: ^wiki/|^lean/(?!scripts/.*\\.sh$)',
        'repos: []',
    )
    write_page(tmp_path / '.gitignore', 'ignored.py')
    write_page(tmp_path / 'existing.py', 'pass')
    write_page(tmp_path / 'deleted.py', 'pass')
    run_git(tmp_path, 'add', '.')
    (tmp_path / 'deleted.py').unlink()
    write_page(tmp_path / 'ignored.py', 'pass')
    expected = {'.pre-commit-config.yaml', '.gitignore', 'existing.py'}
    # the configuration's top-level exclude keeps wiki/ and lean/ apart
    # from its scripts/ shell scripts away from the hooks
    write_page(tmp_path / 'wiki' / 'theory' / 'note.md', '# note')
    write_page(tmp_path / 'lean' / 'Collatz' / 'Basic.lean', '-- lean')
    write_page(tmp_path / 'lean' / 'scripts' / 'README.md', '# scripts')
    write_page(tmp_path / 'lean' / 'scripts' / 'gate.sh', '#!/usr/bin/env bash')
    expected.add('lean/scripts/gate.sh')
    # enough long names that their arguments need more than one run
    folder = '/'.join(['scripts', *(letter * 200 for letter in 'abc')])
    for index in range(450):
        name = f'{folder}/helper_{index:03d}.py'
        write_page(tmp_path / name, 'pass')
        expected.add(name)
    batches = []

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if name == 'pre-commit':
            assert args[:3] == ('run', '--color=never', '--files')
            batches.append(args[3:])
        return subprocess.CompletedProcess(
            args=(name, *args), returncode=0, stdout='', stderr=''
        )

    monkeypatch.setattr(tools.core.gate, '_run_binary', runner)
    legs = run_gate(tmp_path)
    covered = [path for batch in batches for path in batch]
    assert len(batches) > 1
    assert set(covered) == expected
    assert len(covered) == len(expected)
    assert next(leg for leg in legs if leg.name == 'pre-commit').state == 'PASS'


def test_precommit_does_not_follow_working_tree_symlinks(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test mutating hooks cannot reach final or replaced-directory link targets."""
    root = tmp_path / 'repo'
    write_page(root / '.pre-commit-config.yaml', 'repos: []')
    write_page(root / 'regular.py', 'pass')
    write_page(root / 'nested' / 'helper.py', 'external')
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    index = root / '.git' / 'index'
    before = (index.read_bytes(), index.stat().st_mtime_ns)
    outside = tmp_path / 'outside'
    (root / 'nested').rename(outside)
    (root / 'nested').symlink_to(outside, target_is_directory=True)
    (root / 'final.py').symlink_to(outside / 'helper.py')
    covered = []

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if name == 'pre-commit':
            assert args[:3] == ('run', '--color=never', '--files')
            covered.extend(args[3:])
            for name in args[3:]:
                path = cwd / name
                if path.suffix == '.py':
                    path.write_text('formatted\n', encoding='utf-8')
        return subprocess.CompletedProcess(
            args=(name, *args), returncode=0, stdout='', stderr=''
        )

    monkeypatch.setattr(tools.core.gate, '_run_binary', runner)
    legs = run_gate(root)
    assert next(leg for leg in legs if leg.name == 'pre-commit').state == 'PASS'
    assert set(covered) == {'.pre-commit-config.yaml', 'regular.py'}
    assert (root / 'regular.py').read_text(encoding='utf-8') == 'formatted\n'
    assert (outside / 'helper.py').read_text(encoding='utf-8') == 'external\n'
    assert (index.read_bytes(), index.stat().st_mtime_ns) == before


@pytest.mark.parametrize('strict', [False, True])
@pytest.mark.parametrize('failure', ['missing git', 'broken index', 'noncheckout'])
def test_precommit_fails_closed_on_unenumerable_working_files(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
    strict: bool,
    failure: str,
) -> None:
    """Test incomplete Git coverage fails by leg name without invoking hooks."""
    write_page(tmp_path / '.pre-commit-config.yaml', 'repos: []')
    if failure != 'noncheckout':
        run_git(tmp_path, 'init', '-q', '-b', 'main')
    if failure == 'missing git':
        monkeypatch.setenv('PATH', str(tmp_path / 'no-executables'))
        reason = 'git unavailable'
    elif failure == 'broken index':
        broken = write_page(tmp_path / 'broken-index', 'broken')
        monkeypatch.setenv('GIT_INDEX_FILE', str(broken))
        reason = 'index file smaller than expected'
    else:
        reason = 'not a git repository'
    legs = run_gate(tmp_path, strict=strict)
    leg = next(leg for leg in legs if leg.name == 'pre-commit')
    assert leg.state == 'FAIL'
    assert leg.detail.startswith('working-file enumeration: ')
    assert reason in leg.detail
    assert 'pre-commit' not in stub_binaries


@pytest.mark.parametrize(
    ('hook', 'reported', 'absent'),
    [
        # a fixing hook rewrites a batch file in place
        (
            'path = pathlib.Path("page.md")\n'
            'path.write_text(path.read_text().replace(" \\n", "\\n"))',
            [
                'hook probe failed (files were modified by this hook)',
                'written in the batch during the run',
                'review and commit): page.md',
            ],
            ['outside the batch', 'nothing written'],
        ),
        # another writer edits a tracked file the hooks never see
        (
            'pathlib.Path("notes/memory.md").write_text("# Edited\\n")',
            [
                'hook probe failed (files were modified by this hook)',
                'written outside the batch during the run',
                'while the gate runs): notes/memory.md',
            ],
            ['in the batch', 'nothing written'],
        ),
        # another process stages an earlier edit, writing no file
        (
            'subprocess.run(["git", "add", "notes/memory.md"], check=True)',
            [
                'hook probe failed (files were modified by this hook)',
                'nothing written during the run (another process changed the index',
            ],
            ['written in', 'written outside'],
        ),
        # a checker reports a fault in its own output
        (
            'print("page.md:1: trailing space")\nraise SystemExit(1)',
            ['hook probe failed (exit code: 1): page.md:1: trailing space'],
            ['written', 'modified'],
        ),
    ],
)
def test_precommit_failures_name_the_hook_and_the_files_written(
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
    hook: str,
    reported: list[str],
    absent: list[str],
) -> None:
    """Test a failed batch names its hook, its output and the files written meanwhile."""
    root = tmp_path / 'repo'
    write_page(
        root / '.pre-commit-config.yaml',
        'exclude: ^notes/',
        'repos:',
        '  - repo: local',
        '    hooks:',
        '      - id: probe',
        '        name: probe',
        f'        entry: {json.dumps(f"{shlex.quote(sys.executable)} hook.py")}',
        '        language: unsupported',
        '        files: ^page\\.md$',
    )
    write_page(root / 'hook.py', 'import pathlib', 'import subprocess', hook)
    write_page(root / 'page.md', '# Page ')
    write_page(root / 'notes' / 'memory.md', '# Memory')
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    # an uncommitted edit outside the hooks' files, which the staging case adds
    write_page(root / 'notes' / 'memory.md', '# Memory', 'More.')
    real = tools.core.gate._run_binary

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if name == 'pre-commit':
            return real(name, *args, cwd=cwd)
        return subprocess.CompletedProcess(
            args=(name, *args), returncode=0, stdout='', stderr=''
        )

    monkeypatch.setattr(tools.core.gate, '_run_binary', runner)
    # keep pre-commit's store out of the user's cache
    monkeypatch.setenv('PRE_COMMIT_HOME', str(tmp_path / 'store'))
    leg = next(leg for leg in run_gate(root) if leg.name == 'pre-commit')
    assert leg.state == 'FAIL'
    for text in reported:
        assert text in leg.detail
    for text in absent:
        assert text not in leg.detail


# ------ conditional lean leg


@pytest.mark.parametrize('conditional', [False, True])
def test_lean_if_changed_writes_a_receipt_then_skips_unchanged_inputs(
    lean_repo: pathlib.Path, fake_lake: pathlib.Path, conditional: bool
) -> None:
    """Test that a passing conditional run records the tree and unchanged inputs skip.

    The receipt names the prospective ``lean/`` tree, so on a clean
    checkout it equals the committed subtree; a docs-only change leaves
    it matching, an explicit ``--lean`` always runs the leg, and the
    real index is never touched along the way.
    """
    index = run_git(lean_repo, 'ls-files', '-s').stdout
    # the first conditional run finds no receipt: the leg runs and records the tree
    legs = run_gate(lean_repo, lean_if_changed=True)
    leg = _lean(legs)
    assert leg.state == 'PASS', leg
    assert leg.detail == (
        'build, audit, and self-test stamp checked;'
        ' receipt written (lean/.lake/validated.json)'
    )
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        'build',
        'exe audit --check',
    ]
    receipt = lean_repo / tools.core.gate._LEAN_RECEIPT
    committed = run_git(lean_repo, 'rev-parse', 'HEAD:lean').stdout.strip()
    assert json.loads(receipt.read_text(encoding='utf-8')) == {
        'version': 2,
        'tree': committed,
    }
    # a docs-only change leaves the lean/ tree alone: the leg skips visibly
    write_page(lean_repo / 'docs' / 'notes.md', '# notes')
    legs = run_gate(lean_repo, lean_if_changed=True)
    leg = _lean(legs)
    assert leg.state == 'SKIPPED'
    assert leg.detail == _RECEIPT_SKIP
    assert leg.unavailable is False
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        'build',
        'exe audit --check',
    ]
    # an explicit --lean always runs the leg and refreshes the receipt
    legs = run_gate(lean_repo, lean=True, lean_if_changed=conditional)
    assert _lean(legs).state == 'PASS'
    assert (
        fake_lake.read_text(encoding='utf-8').splitlines()
        == [
            'build',
            'exe audit --check',
        ]
        * 2
    )
    assert json.loads(receipt.read_text(encoding='utf-8'))['tree'] == committed
    # the real index never changed
    assert run_git(lean_repo, 'ls-files', '-s').stdout == index


@pytest.mark.parametrize(
    'receipt_kind', ['older schema', 'malformed', 'not a record', 'wrong tree']
)
def test_lean_if_changed_revalidates_untrusted_receipts(
    lean_repo: pathlib.Path, fake_lake: pathlib.Path, receipt_kind: str
) -> None:
    """Test that old, malformed, or mismatching receipts cannot skip validation."""
    committed = run_git(lean_repo, 'rev-parse', 'HEAD:lean').stdout.strip()
    data = {'version': 2, 'tree': committed}
    if receipt_kind == 'older schema':
        data['version'] = 1
    elif receipt_kind == 'wrong tree':
        data['tree'] = '0000'
    receipt = lean_repo / tools.core.gate._LEAN_RECEIPT
    if receipt_kind == 'malformed':
        text = '{'
    elif receipt_kind == 'not a record':
        text = json.dumps([committed])
    else:
        text = json.dumps(data)
    receipt.write_text(text, encoding='utf-8')
    legs = run_gate(lean_repo, lean_if_changed=True)
    assert _lean(legs).state == 'PASS', _lean(legs)
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        'build',
        'exe audit --check',
    ]
    assert json.loads(receipt.read_text(encoding='utf-8')) == {
        'version': 2,
        'tree': committed,
    }


@pytest.mark.parametrize('flag', ['lean', 'lean_if_changed'])
@pytest.mark.parametrize('stamp', ['missing', 'stale', 'fresh'])
def test_lean_gate_requires_a_fresh_selftest_stamp(
    lean_repo: pathlib.Path, fake_lake: pathlib.Path, flag: str, stamp: str
) -> None:
    """Test that successful build and audit commands require a fresh self-test stamp."""
    path = lean_repo / 'lean' / 'scripts' / 'selftest.stamp'
    if stamp == 'missing':
        path.unlink()
    elif stamp == 'stale':
        write_page(lean_repo / 'lean' / 'Audit' / 'Main.lean', '-- changed audit')
    legs = run_gate(
        lean_repo, lean=flag == 'lean', lean_if_changed=flag == 'lean_if_changed'
    )
    leg = _lean(legs)
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        'build',
        'exe audit --check',
    ]
    receipt = lean_repo / tools.core.gate._LEAN_RECEIPT
    if stamp == 'fresh':
        assert leg.state == 'PASS', leg
        assert receipt.is_file()
    else:
        assert leg.state == 'FAIL', leg
        assert (
            'no audit self-test stamp' if stamp == 'missing' else 'stamp is stale'
        ) in leg.detail
        assert not receipt.exists()


@pytest.mark.parametrize(
    argnames='change',
    argvalues=[
        'staged',
        'unstaged',
        'untracked',
        'deleted',
        'renamed',
        'force-staged ignored',
        'committed without the gate',
    ],
)
def test_lean_changes_invalidate_the_receipt(
    lean_repo: pathlib.Path, fake_lake: pathlib.Path, change: str
) -> None:
    """Test that every kind of lean/ change makes the conditional leg run again.

    The fingerprint reads the working tree as a commit made now would,
    so an unstaged edit, a bare deletion, a rename, and an ignored file
    forced into the index all count -- and so does a commit made
    without running the gate, since the receipt names content, not a
    commit.
    """
    # record the current tree
    run_gate(lean_repo, lean_if_changed=True)
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        'build',
        'exe audit --check',
    ]
    # change the lean/ tree the given way
    source = lean_repo / 'lean' / 'Collatz' / 'Basic.lean'
    if change == 'staged':
        source.write_text('theorem t : True := by trivial\n', encoding='utf-8')
        run_git(lean_repo, 'add', 'lean/Collatz/Basic.lean')
    elif change == 'unstaged':
        source.write_text('theorem t : True := by trivial\n', encoding='utf-8')
    elif change == 'untracked':
        write_page(
            lean_repo / 'lean' / 'Collatz' / 'Extra.lean', 'theorem u : True := trivial'
        )
    elif change == 'deleted':
        source.unlink()
    elif change == 'renamed':
        source.rename(source.with_name('Renamed.lean'))
    elif change == 'force-staged ignored':
        write_page(lean_repo / 'lean' / 'build.log', 'ignored by pattern, forced in')
        run_git(lean_repo, 'add', '-f', 'lean/build.log')
    elif change == 'committed without the gate':
        source.write_text('theorem t : True := by trivial\n', encoding='utf-8')
        run_git(lean_repo, 'commit', '-qam', 'force-save')
    # the receipt no longer matches: the leg runs again
    legs = run_gate(lean_repo, lean_if_changed=True)
    leg = _lean(legs)
    assert leg.state == 'PASS', leg
    assert (
        fake_lake.read_text(encoding='utf-8').splitlines()
        == [
            'build',
            'exe audit --check',
        ]
        * 2
    )


def test_receipt_ignores_lake_runtime_and_travels_between_worktrees(
    lean_repo: pathlib.Path, fake_lake: pathlib.Path
) -> None:
    """Test that lake runtime changes never invalidate and identical trees share a receipt."""
    run_gate(lean_repo, lean_if_changed=True)
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        'build',
        'exe audit --check',
    ]
    # runtime content under lean/.lake is outside the fingerprint
    lake = lean_repo / 'lean' / '.lake'
    write_page(lake / 'build' / 'lib' / 'Collatz' / 'Basic.olean', 'object code')
    write_page(lake / 'packages' / 'mathlib' / 'Mathlib.lean', 'import Mathlib')
    legs = run_gate(lean_repo, lean_if_changed=True)
    assert _lean(legs).state == 'SKIPPED'
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        'build',
        'exe audit --check',
    ]
    # a linked worktree with identical lean/ content honors a copied receipt
    worktree = lean_repo.parent / 'worktree'
    run_git(lean_repo, 'worktree', 'add', '-q', f'{worktree}', '-b', 'leaf')
    _warm_cache(worktree)
    receipt = tools.core.gate._LEAN_RECEIPT
    shutil.copyfile(lean_repo / receipt, worktree / receipt)
    legs = run_gate(worktree, lean_if_changed=True)
    assert _lean(legs).state == 'SKIPPED'
    assert _lean(legs).detail == _RECEIPT_SKIP
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        'build',
        'exe audit --check',
    ]


@pytest.mark.parametrize(
    argnames='scenario',
    argvalues=[
        'build fails',
        'audit fails',
        'launcher unavailable',
        'inputs change during validation',
    ],
)
def test_lean_failures_and_shifting_inputs_write_no_receipt(
    lean_repo: pathlib.Path,
    fake_lake: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
    scenario: str,
) -> None:
    """Test that only a clean pass over unchanged inputs records a receipt.

    A build or audit failure fails the leg, a launcher that cannot run fails
    it whether or not the gate is strict, and inputs that shift while the
    leg runs fail it too, since the validated bytes are not the bytes a
    commit would record. No case writes a receipt.
    """
    monkeypatch.setenv('LEAN_TEST_SCENARIO', scenario)
    if scenario == 'launcher unavailable':
        runner = tools.core.gate._run_binary

        def unavailable(
            name: str, *args: str, cwd: pathlib.Path
        ) -> subprocess.CompletedProcess:
            if name != 'bash':
                return runner(name, *args, cwd=cwd)
            return subprocess.CompletedProcess(
                args=(name, *args), returncode=127, stdout='bash unavailable', stderr=''
            )

        monkeypatch.setattr(tools.core.gate, '_run_binary', unavailable)
    before = _lean_bytes(lean_repo)
    for strict in (False, True):
        legs = run_gate(lean_repo, lean_if_changed=True, strict=strict)
        leg = _lean(legs)
        assert leg.state == 'FAIL'
        if scenario == 'inputs change during validation':
            assert leg.detail == _CHANGED_INPUTS, _stamp_report(lean_repo, before)
        elif scenario == 'launcher unavailable':
            assert leg.detail == 'bash unavailable'
            assert leg.unavailable is True
        else:
            assert leg.detail == 'lake said no'
        assert not (lean_repo / tools.core.gate._LEAN_RECEIPT).exists()
    # the launcher ran twice, or never when it could not run
    calls = {'build fails': ['build'], 'launcher unavailable': []}
    assert (
        fake_lake.read_text(encoding='utf-8').splitlines() if fake_lake.exists() else []
    ) == calls.get(scenario, ['build', 'exe audit --check']) * 2


def test_strict_fails_unavailable_tools_and_keeps_deliberate_skips(
    lean_repo: pathlib.Path,
    fake_lake: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test that missing wiki and pre-commit skip visibly until --strict fails them."""
    green = tools.core.gate._run_binary
    write_page(lean_repo / 'docs' / '_index.md', '# docs')
    write_page(lean_repo / 'library' / '_index.md', '# library')
    write_page(lean_repo / '.pre-commit-config.yaml', 'repos: []')

    def missing(
        name: str, *args: str, cwd: pathlib.Path
    ) -> subprocess.CompletedProcess:
        if name not in ('wiki', 'pre-commit'):
            return green(name, *args, cwd=cwd)
        return subprocess.CompletedProcess(
            args=(name, *args),
            returncode=127,
            stdout=f'{name} unavailable',
            stderr='',
        )

    monkeypatch.setattr(tools.core.gate, '_run_binary', missing)
    # a missing tool is never a silent pass: a marked skip, or a failure
    for strict in (False, True):
        by_name = {leg.name: leg for leg in run_gate(lean_repo, strict=strict)}
        for name in (
            'wiki wiki',
            'wiki library',
            'wiki docs',
            'pre-commit',
        ):
            leg = by_name[name]
            assert leg.state == ('FAIL' if strict else 'SKIPPED'), leg
            assert leg.unavailable is True
            assert leg.detail.endswith(
                'unavailable (required under --strict)' if strict else 'unavailable'
            )
        # a Lean leg left unrequested stays a deliberate skip
        assert by_name[_LEAN_LEG].state == 'SKIPPED'
        assert 'never certified' in by_name[_LEAN_LEG].detail
    assert not fake_lake.exists()
    # so does a receipt match
    monkeypatch.setattr(tools.core.gate, '_run_binary', green)
    run_gate(lean_repo, lean_if_changed=True)
    legs = run_gate(lean_repo, lean_if_changed=True, strict=True)
    assert _lean(legs).state == 'SKIPPED'
    assert _lean(legs).detail == _RECEIPT_SKIP


# ------ helpers


def _lean(legs: list[tools.core.gate.LegResult]) -> tools.core.gate.LegResult:
    """Return the Lean leg of a battery run."""
    return next(leg for leg in legs if leg.name == _LEAN_LEG)


def _lean_bytes(root: pathlib.Path) -> dict[str, str]:
    """Return the SHA-256 of every file under ``lean/``, the Lake cache left out."""
    lean = root / 'lean'
    return {
        path.relative_to(lean).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(lean.rglob('*'))
        if path.is_file() and '.lake' not in path.relative_to(lean).parts
    }


def _stamp_report(root: pathlib.Path, before: dict[str, str]) -> str:
    """Return the stamp, the recomputed digest and the files moved since ``before``.

    A failure message for the shifting-inputs scenario: when the launcher
    reports a stale stamp although the scenario changes no digest input,
    the message names the files under ``lean/`` whose bytes differ from the
    fixture's instead of the launcher's tail line.
    """
    lean = root / 'lean'
    after = _lean_bytes(root)
    moved = sorted(
        path
        for path in before.keys() | after.keys()
        if before.get(path) != after.get(path)
    )
    stamp = (lean / 'scripts' / 'selftest.stamp').read_text(encoding='utf-8').strip()
    digest = subprocess.run(
        ['bash', 'scripts/selftest_digest.sh'],
        cwd=lean,
        capture_output=True,
        text=True,
    )
    return (
        f'stamp {stamp}; recomputed {digest.stdout.strip()}{digest.stderr.strip()};'
        f' moved since the fixture: {moved}'
    )
