"""Test the ``tools.core.gate`` module."""

from __future__ import annotations

import pathlib
import subprocess

import pytest

import tools.core.gate
from tools.core.gate import run_gate
from tools.core.ledger import write_ledger

from .._helpers import write_claim, write_page

__all__ = [
    'test_gate_passes_a_healthy_tree_with_visible_skips',
    'test_gate_fails_on_a_stale_ledger_leg',
    'test_lean_legs_skip_by_default_and_never_silently_certify',
]


@pytest.fixture
def stub_binaries(monkeypatch: pytest.MonkeyPatch) -> dict[str, int]:
    """Stub the subprocess legs green, recording invocations by name."""
    calls: dict[str, int] = {}

    def runner(name: str, *args: str, cwd: pathlib.Path):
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


def test_gate_passes_a_healthy_tree_with_visible_skips(
    tmp_path: pathlib.Path, stub_binaries: dict[str, int]
) -> None:
    """Test that a healthy tree passes, skipped legs reported visibly."""
    write_claim(tmp_path / 'math', 'wall', 1, 'first')
    write_page(tmp_path / 'wiki' / 'anatomy.md', '# anatomy')
    write_ledger(tmp_path / 'math')
    legs = run_gate(tmp_path)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['ledger --check'].state == 'PASS'
    assert by_name['wiki math'].state == 'PASS'
    assert by_name['wiki wiki'].state == 'PASS'
    assert by_name['wiki helm'].state == 'SKIPPED'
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
    """Test that a stale generated ledger fails its leg."""
    write_claim(tmp_path / 'math', 'wall', 1, 'first')
    write_ledger(tmp_path / 'math')
    write_claim(tmp_path / 'math', 'wall', 2, 'second')  # ledger now stale
    legs = run_gate(tmp_path)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['ledger --check'].failed
    assert 'stale' in by_name['ledger --check'].detail


def test_lean_legs_skip_by_default_and_never_silently_certify(
    tmp_path: pathlib.Path, stub_binaries: dict[str, int]
) -> None:
    """Test that lean legs run only under the flag, else report SKIPPED."""
    write_claim(tmp_path / 'math', 'wall', 1, 'first')
    write_ledger(tmp_path / 'math')
    (tmp_path / 'lean').mkdir()
    legs = run_gate(tmp_path)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['lean build+audit'].state == 'SKIPPED'
    assert 'never certified' in by_name['lean build+audit'].detail
    assert 'lake' not in stub_binaries
    legs = run_gate(tmp_path, lean=True)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['lean build+audit'].state == 'PASS'
    assert stub_binaries['lake'] == 2
