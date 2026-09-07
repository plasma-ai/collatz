"""Test the ``tools.core.gate`` module."""

from __future__ import annotations

import json
import pathlib
import shutil
import subprocess

import pytest

import tools.core.gate
from tools.core.gate import run_gate
from tools.core.ledger import write_ledger

from .._helpers import run_git, write_claim, write_page

__all__ = [
    'test_gate_passes_a_healthy_tree_with_visible_skips',
    'test_gate_fails_on_a_stale_ledger_leg',
    'test_lean_legs_skip_by_default_and_never_silently_certify',
    'test_untrackable_lean_tree_runs_the_legs_and_states_why',
    'test_precommit_covers_all_existing_working_files',
    'test_lean_if_changed_writes_a_receipt_then_skips_unchanged_inputs',
    'test_lean_changes_invalidate_the_receipt',
    'test_receipt_ignores_lake_runtime_and_travels_between_worktrees',
    'test_lean_failures_and_shifting_inputs_write_no_receipt',
    'test_cold_lake_cache_fails_before_any_build',
    'test_source_only_mathlib_checkout_is_a_cold_cache',
    'test_strict_fails_unavailable_tools_and_keeps_deliberate_skips',
]

#: the Lean leg's name in the battery summary
_LEAN_LEG = 'lean build+audit'

#: the receipt-match detail, lifted verbatim from wiki/tools.md
_RECEIPT_SKIP = (
    'unchanged inputs previously validated (receipt lean/.lake/validated.json)'
)

#: the cold-cache detail, lifted verbatim from wiki/tools.md
_COLD_CACHE = (
    "lean/.lake is cold: run 'lake exe cache get' in lean/ or provide"
    ' a matching compiled cache before rerunning'
)

#: the changed-inputs detail, lifted verbatim from wiki/tools.md
_CHANGED_INPUTS = (
    'inputs under lean/ changed during validation; rerun the gate (no receipt written)'
)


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


@pytest.fixture
def stub_binaries(monkeypatch: pytest.MonkeyPatch) -> dict[str, int]:
    """Stub the subprocess legs green, recording invocations by name."""
    calls: dict[str, int] = {}

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        calls[name] = calls.get(name, 0) + 1
        return subprocess.CompletedProcess(
            args=(name, *args), returncode=0, stdout='', stderr=''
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
def lean_repo(tmp_path: pathlib.Path) -> pathlib.Path:
    """Build a committed checkout with current views and a warm lean/ project."""
    # a current math tree beside a small lean project with its manifest
    root = tmp_path / 'repo'
    write_claim(root / 'collatz', 'wall', 1, 'first')
    write_ledger(root / 'collatz')
    write_page(root / '.gitignore', '.lake/', '*.log')
    write_page(root / 'lean' / 'lakefile.toml', 'name = "collatz"')
    write_page(root / 'lean' / 'Manifest.json', '[]')
    write_page(root / 'lean' / 'Collatz' / 'Basic.lean', 'theorem t : True := trivial')
    # a warm cache: compiled mathlib under the ignored lean/.lake
    _warm_cache(root)
    # commit everything trackable
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    return root


def test_gate_passes_a_healthy_tree_with_visible_skips(
    tmp_path: pathlib.Path, stub_binaries: dict[str, int]
) -> None:
    """Test that a healthy tree passes, skipped legs reported visibly."""
    write_claim(tmp_path / 'collatz', 'wall', 1, 'first')
    write_page(tmp_path / 'wiki' / 'anatomy.md', '# anatomy')
    write_ledger(tmp_path / 'collatz')
    legs = run_gate(tmp_path)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['ledger --check'].state == 'PASS'
    assert by_name['wiki collatz'].state == 'PASS'
    assert by_name['wiki wiki'].state == 'PASS'
    assert by_name['wiki campaign/guides'].state == 'SKIPPED'
    assert by_name['reflint'].state == 'PASS'
    assert by_name['display-gate'].state == 'PASS'
    assert by_name['pytest tools'].state == 'SKIPPED'
    assert by_name['pre-commit'].state == 'SKIPPED'
    assert by_name['lean build+audit'].state == 'SKIPPED'
    assert not any(leg.failed for leg in legs)
    # the wiki legs ran update --check then lint, per root present
    assert stub_binaries['wiki'] == 4


def test_gate_fails_on_a_stale_ledger_leg(
    tmp_path: pathlib.Path, stub_binaries: dict[str, int]
) -> None:
    """Test that a stale generated view fails its leg, named."""
    write_claim(tmp_path / 'collatz', 'wall', 1, 'first')
    write_ledger(tmp_path / 'collatz')
    write_claim(tmp_path / 'collatz', 'wall', 2, 'second')  # both views now stale
    legs = run_gate(tmp_path)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['ledger --check'].failed
    assert 'stale: lemmas.md, standing.md' in by_name['ledger --check'].detail
    # a hand-edited standing view alone fails the leg by its name alone
    write_ledger(tmp_path / 'collatz')
    standing = tmp_path / 'collatz' / 'standing.md'
    standing.write_text(
        standing.read_text(encoding='utf-8') + 'hand edit\n', encoding='utf-8'
    )
    legs = run_gate(tmp_path)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['ledger --check'].failed
    assert 'stale: standing.md' in by_name['ledger --check'].detail


def test_lean_legs_skip_by_default_and_never_silently_certify(
    tmp_path: pathlib.Path, stub_binaries: dict[str, int]
) -> None:
    """Test that lean legs run only under a flag, else report SKIPPED.

    Off a git checkout there is no prospective tree to record, so both
    flags run the legs and neither writes a receipt.
    """
    write_claim(tmp_path / 'collatz', 'wall', 1, 'first')
    write_ledger(tmp_path / 'collatz')
    _warm_cache(tmp_path)
    legs = run_gate(tmp_path)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['lean build+audit'].state == 'SKIPPED'
    assert 'never certified' in by_name['lean build+audit'].detail
    assert by_name['lean build+audit'].unavailable is False
    assert 'lake' not in stub_binaries
    # --lean runs both legs; off a git checkout no receipt can be recorded
    legs = run_gate(tmp_path, lean=True)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['lean build+audit'].state == 'PASS'
    assert by_name['lean build+audit'].detail == (
        'not a git checkout; no receipt written'
    )
    assert stub_binaries['lake'] == 2
    # --lean-if-changed falls back to running the legs, saying why
    legs = run_gate(tmp_path, lean_if_changed=True)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['lean build+audit'].state == 'PASS'
    assert by_name['lean build+audit'].detail == (
        'not a git checkout; no receipt written'
    )
    assert stub_binaries['lake'] == 4
    assert not (tmp_path / 'lean' / '.lake' / 'validated.json').exists()


def test_untrackable_lean_tree_runs_the_legs_and_states_why(
    tmp_path: pathlib.Path, stub_binaries: dict[str, int]
) -> None:
    """Test that a lean/ tree Git cannot fingerprint runs the legs, saying why.

    A checkout whose lean/ holds only ignored content has no prospective
    tree, which is not the same as being outside a checkout: the detail
    carries Git's reason, the legs run every time, and no receipt is
    written.
    """
    # a committed checkout whose lean/ holds nothing but the warm cache
    root = tmp_path / 'repo'
    write_claim(root / 'collatz', 'wall', 1, 'first')
    write_ledger(root / 'collatz')
    write_page(root / '.gitignore', '.lake/')
    _warm_cache(root)
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    # the legs run, the detail names git's reason, and nothing is recorded
    legs = run_gate(root, lean_if_changed=True)
    leg = _lean(legs)
    assert leg.state == 'PASS', leg
    assert leg.detail.startswith('no prospective lean/ tree (')
    assert leg.detail.endswith('); no receipt written')
    assert 'prefix lean/ not found' in leg.detail
    assert stub_binaries['lake'] == 2
    assert not (root / tools.core.gate._LEAN_RECEIPT).exists()
    # with nothing recorded, the next conditional run runs the legs again
    legs = run_gate(root, lean_if_changed=True)
    assert _lean(legs).state == 'PASS'
    assert stub_binaries['lake'] == 4


def test_precommit_covers_all_existing_working_files(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test untracked coverage, ignored/deleted omissions, and complete batches."""
    subprocess.run(['git', 'init', '-q', str(tmp_path)], check=True)
    write_page(tmp_path / '.pre-commit-config.yaml', 'repos: []')
    write_page(tmp_path / '.gitignore', 'ignored.py')
    write_page(tmp_path / 'existing.py', 'pass')
    write_page(tmp_path / 'deleted.py', 'pass')
    subprocess.run(['git', 'add', '.'], cwd=tmp_path, check=True)
    (tmp_path / 'deleted.py').unlink()
    write_page(tmp_path / 'ignored.py', 'pass')
    expected = {'.pre-commit-config.yaml', '.gitignore', 'existing.py'}
    for index in range(205):
        name = f'scripts/helper_{index:03d}.py'
        write_page(tmp_path / name, 'pass')
        expected.add(name)
    batches = []

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if name == 'pre-commit':
            assert args[:2] == ('run', '--files')
            batches.append(args[2:])
        return subprocess.CompletedProcess(
            args=(name, *args), returncode=0, stdout='', stderr=''
        )

    monkeypatch.setattr(tools.core.gate, '_run_binary', runner)
    legs = run_gate(tmp_path)
    covered = [path for batch in batches for path in batch]
    assert len(batches) == 2
    assert set(covered) == expected
    assert len(covered) == len(expected)
    assert next(leg for leg in legs if leg.name == 'pre-commit').state == 'PASS'


# ------ conditional lean legs


def test_lean_if_changed_writes_a_receipt_then_skips_unchanged_inputs(
    lean_repo: pathlib.Path, stub_binaries: dict[str, int]
) -> None:
    """Test that a passing conditional run records the tree and unchanged inputs skip.

    The receipt names the prospective ``lean/`` tree, so on a clean
    checkout it equals the committed subtree; a docs-only change leaves
    it matching, an explicit ``--lean`` always runs the legs, and the
    real index is never touched along the way.
    """
    index = run_git(lean_repo, 'ls-files', '-s').stdout
    # the first conditional run finds no receipt: both legs run and record the tree
    legs = run_gate(lean_repo, lean_if_changed=True)
    leg = _lean(legs)
    assert leg.state == 'PASS', leg
    assert leg.detail == 'receipt written (lean/.lake/validated.json)'
    assert stub_binaries['lake'] == 2
    receipt = lean_repo / tools.core.gate._LEAN_RECEIPT
    committed = run_git(lean_repo, 'rev-parse', 'HEAD:lean').stdout.strip()
    assert json.loads(receipt.read_text(encoding='utf-8')) == {
        'version': 1,
        'tree': committed,
    }
    # a docs-only change leaves the lean/ tree alone: the leg skips visibly
    write_page(lean_repo / 'wiki' / 'notes.md', '# notes')
    legs = run_gate(lean_repo, lean_if_changed=True)
    leg = _lean(legs)
    assert leg.state == 'SKIPPED'
    assert leg.detail == _RECEIPT_SKIP
    assert leg.unavailable is False
    assert stub_binaries['lake'] == 2
    # an explicit --lean always runs the legs and refreshes the receipt
    receipt.write_text('{"version": 1, "tree": "0000"}\n', encoding='utf-8')
    legs = run_gate(lean_repo, lean=True)
    assert _lean(legs).state == 'PASS'
    assert stub_binaries['lake'] == 4
    assert json.loads(receipt.read_text(encoding='utf-8'))['tree'] == committed
    # the real index never changed
    assert run_git(lean_repo, 'ls-files', '-s').stdout == index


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
    lean_repo: pathlib.Path, stub_binaries: dict[str, int], change: str
) -> None:
    """Test that every kind of lean/ change makes the conditional legs run again.

    The fingerprint reads the working tree as a commit made now would,
    so an unstaged edit, a bare deletion, a rename, and an ignored file
    forced into the index all count -- and so does a commit made
    without running the gate, since the receipt names content, not a
    commit.
    """
    # record the current tree
    run_gate(lean_repo, lean_if_changed=True)
    assert stub_binaries['lake'] == 2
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
    # the receipt no longer matches: both legs run again
    legs = run_gate(lean_repo, lean_if_changed=True)
    leg = _lean(legs)
    assert leg.state == 'PASS', leg
    assert stub_binaries['lake'] == 4


def test_receipt_ignores_lake_runtime_and_travels_between_worktrees(
    lean_repo: pathlib.Path, stub_binaries: dict[str, int]
) -> None:
    """Test that lake runtime changes never invalidate and identical trees share a receipt."""
    run_gate(lean_repo, lean_if_changed=True)
    assert stub_binaries['lake'] == 2
    # runtime content under lean/.lake is outside the fingerprint
    lake = lean_repo / 'lean' / '.lake'
    write_page(lake / 'build' / 'lib' / 'Collatz' / 'Basic.olean', 'object code')
    write_page(lake / 'packages' / 'mathlib' / 'Mathlib.lean', 'import Mathlib')
    legs = run_gate(lean_repo, lean_if_changed=True)
    assert _lean(legs).state == 'SKIPPED'
    assert stub_binaries['lake'] == 2
    # a linked worktree with identical lean/ content honors a copied receipt
    worktree = lean_repo.parent / 'worktree'
    run_git(lean_repo, 'worktree', 'add', '-q', f'{worktree}', '-b', 'leaf')
    _warm_cache(worktree)
    receipt = tools.core.gate._LEAN_RECEIPT
    shutil.copyfile(lean_repo / receipt, worktree / receipt)
    legs = run_gate(worktree, lean_if_changed=True)
    assert _lean(legs).state == 'SKIPPED'
    assert _lean(legs).detail == _RECEIPT_SKIP
    assert stub_binaries['lake'] == 2


@pytest.mark.parametrize(
    argnames='scenario',
    argvalues=['build fails', 'audit fails', 'inputs change during validation'],
)
def test_lean_failures_and_shifting_inputs_write_no_receipt(
    lean_repo: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
    scenario: str,
) -> None:
    """Test that only a clean pass over unchanged inputs records a receipt.

    A build or audit failure fails the leg; inputs that shift while the
    legs run fail it too, since the validated bytes are not the bytes a
    commit would record. Neither case writes a receipt.
    """
    source = lean_repo / 'lean' / 'Collatz' / 'Basic.lean'

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        returncode = 0
        # the build leg fails, or mutates a lean input while it runs
        if name == 'lake' and args == ('build',):
            if scenario == 'build fails':
                returncode = 1
            if scenario == 'inputs change during validation':
                source.write_text('theorem t : True := by trivial\n', encoding='utf-8')
        # the audit leg fails
        if name == 'lake' and args[:2] == ('exe', 'audit'):
            if scenario == 'audit fails':
                returncode = 1
        return subprocess.CompletedProcess(
            args=(name, *args), returncode=returncode, stdout='lake said no', stderr=''
        )

    monkeypatch.setattr(tools.core.gate, '_run_binary', runner)
    legs = run_gate(lean_repo, lean_if_changed=True)
    leg = _lean(legs)
    assert leg.state == 'FAIL'
    if scenario == 'inputs change during validation':
        assert leg.detail == _CHANGED_INPUTS
    else:
        assert leg.detail == 'lake said no'
    assert not (lean_repo / tools.core.gate._LEAN_RECEIPT).exists()


@pytest.mark.parametrize('flag', ['lean', 'lean_if_changed'])
def test_cold_lake_cache_fails_before_any_build(
    tmp_path: pathlib.Path, stub_binaries: dict[str, int], flag: str
) -> None:
    """Test that due Lean legs fail on a cold lean/.lake cache instead of building."""
    write_claim(tmp_path / 'collatz', 'wall', 1, 'first')
    write_ledger(tmp_path / 'collatz')
    write_page(tmp_path / 'lean' / 'lakefile.toml', 'name = "collatz"')
    legs = run_gate(
        tmp_path, lean=flag == 'lean', lean_if_changed=flag == 'lean_if_changed'
    )
    leg = _lean(legs)
    assert leg.state == 'FAIL'
    assert leg.detail == _COLD_CACHE
    assert 'lake' not in stub_binaries


def test_source_only_mathlib_checkout_is_a_cold_cache(
    tmp_path: pathlib.Path, stub_binaries: dict[str, int]
) -> None:
    """Test that a mathlib checkout without compiled objects still reads as cold."""
    write_claim(tmp_path / 'collatz', 'wall', 1, 'first')
    write_ledger(tmp_path / 'collatz')
    write_page(tmp_path / 'lean' / 'lakefile.toml', 'name = "collatz"')
    # lake fetched the dependency sources but built nothing
    write_page(
        tmp_path / 'lean' / '.lake' / 'packages' / 'mathlib' / 'Mathlib.lean',
        'import Mathlib',
    )
    legs = run_gate(tmp_path, lean=True)
    leg = _lean(legs)
    assert leg.state == 'FAIL'
    assert leg.detail == _COLD_CACHE
    assert 'lake' not in stub_binaries


def test_strict_fails_unavailable_tools_and_keeps_deliberate_skips(
    lean_repo: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test that missing wiki/pre-commit skip until --strict while a missing lake always fails."""
    green = tools.core.gate._run_binary
    write_page(lean_repo / '.pre-commit-config.yaml', 'repos: []')

    def missing(
        name: str, *args: str, cwd: pathlib.Path
    ) -> subprocess.CompletedProcess:
        returncode = 127 if name in ('wiki', 'pre-commit', 'lake') else 0
        return subprocess.CompletedProcess(
            args=(name, *args), returncode=returncode, stdout='', stderr=''
        )

    monkeypatch.setattr(tools.core.gate, '_run_binary', missing)
    # without --strict the missing wiki and pre-commit skip, marked
    # unavailable; a requested Lean leg without lake fails outright, whether
    # requested outright or due under --lean-if-changed with no receipt
    for flags in ({'lean': True}, {'lean_if_changed': True}):
        legs = run_gate(lean_repo, **flags)
        by_name = {leg.name: leg for leg in legs}
        for name in ('wiki collatz', 'pre-commit'):
            assert by_name[name].state == 'SKIPPED', by_name[name]
            assert by_name[name].unavailable is True
        for name in ('wiki wiki', 'wiki campaign/guides', 'pytest tools'):
            assert by_name[name].state == 'SKIPPED', by_name[name]
            assert by_name[name].unavailable is False
        assert by_name[_LEAN_LEG].state == 'FAIL', by_name[_LEAN_LEG]
        assert by_name[_LEAN_LEG].detail == 'lake unavailable'
    # --strict turns exactly those skips into failures; the Lean failure
    # reads the same
    legs = run_gate(lean_repo, lean=True, strict=True)
    by_name = {leg.name: leg for leg in legs}
    for name in ('wiki collatz', 'pre-commit'):
        assert by_name[name].state == 'FAIL', by_name[name]
        assert by_name[name].detail.endswith('unavailable (required under --strict)')
    for name in ('wiki wiki', 'wiki campaign/guides', 'pytest tools'):
        assert by_name[name].state == 'SKIPPED', by_name[name]
    assert by_name[_LEAN_LEG].state == 'FAIL', by_name[_LEAN_LEG]
    assert by_name[_LEAN_LEG].detail == 'lake unavailable'
    # a Lean leg left unrequested stays a deliberate skip under --strict
    legs = run_gate(lean_repo, strict=True)
    assert _lean(legs).state == 'SKIPPED'
    assert 'never certified' in _lean(legs).detail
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
