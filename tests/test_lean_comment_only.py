"""The comment-only check behind the Lean coverage rule."""

from __future__ import annotations

import pathlib
import subprocess
import sys

import pytest

__all__ = [
    'test_strip_removes_every_comment_form_and_keeps_literals',
    'test_comment_only_edits_pass_and_code_edits_fail',
    'test_cli_reports_each_changed_file',
]

_ROOT = pathlib.Path(__file__).resolve().parents[1]
_SCRIPT = _ROOT / 'scripts' / 'lean_comment_only.py'
sys.path.insert(0, str(_SCRIPT.parent))
from lean_comment_only import (  # noqa: E402
    code_lines,
    comment_only,
    strip_lean_comments,
)

_SOURCE = """/-!
# A module docstring, with a nested /- block -/ inside.
-/
import Mathlib.Tactic

/-- The doc comment of `foo`. -/
def foo (n : Nat) : Nat := n + 1 -- a line comment

theorem bar : foo 1 = 2 := by
  /- a block comment
     over two lines -/
  rfl

def text : String := "not -- a comment /- either -/"
def dash : Char := '-'
def h' : Nat := 3 -- an identifier with a prime before this comment
"""


def test_strip_removes_every_comment_form_and_keeps_literals() -> None:
    """Line, block, doc and nested comments go; strings, characters and primes stay."""
    stripped = strip_lean_comments(_SOURCE)
    assert '--' not in stripped.replace('"not -- a comment /- either -/"', '')
    assert '/-' not in stripped.replace('"not -- a comment /- either -/"', '')
    assert '"not -- a comment /- either -/"' in stripped
    assert "'-'" in stripped
    assert "h' : Nat := 3" in stripped
    assert code_lines(_SOURCE) == [
        'import Mathlib.Tactic',
        'def foo (n : Nat) : Nat := n + 1',
        'theorem bar : foo 1 = 2 := by',
        '  rfl',
        'def text : String := "not -- a comment /- either -/"',
        "def dash : Char := '-'",
        "def h' : Nat := 3",
    ]


@pytest.mark.parametrize(
    ('after', 'verdict'),
    [
        (_SOURCE.replace('a line comment', 'a reworded line comment'), True),
        (_SOURCE.replace('/-- The doc comment of `foo`. -/\n', ''), True),
        (
            _SOURCE.replace(
                '  /- a block comment\n     over two lines -/\n', '  -- one line now\n'
            ),
            True,
        ),
        (_SOURCE.replace('n + 1 --', 'n + 2 --'), False),
        (_SOURCE.replace('"not -- a comment /- either -/"', '"not a comment"'), False),
        (_SOURCE.replace('  rfl', '    rfl'), False),
    ],
    ids=[
        'line comment',
        'doc comment removed',
        'block to line',
        'code',
        'string',
        'indent',
    ],
)
def test_comment_only_edits_pass_and_code_edits_fail(after: str, verdict: bool) -> None:
    """Only comment edits leave the comment-free text unchanged."""
    assert comment_only(_SOURCE, after) is verdict


def test_cli_reports_each_changed_file(tmp_path: pathlib.Path) -> None:
    """The script lists every changed Lean file with its verdict and exits accordingly."""
    repo = tmp_path / 'repo'
    repo.mkdir()
    git = ['git', '-c', 'user.name=t', '-c', 'user.email=t@example.invalid']
    subprocess.run([*git, 'init', '-q', '-b', 'main'], cwd=repo, check=True)
    (repo / 'A.lean').write_text(_SOURCE, encoding='utf-8')
    (repo / 'B.lean').write_text(_SOURCE, encoding='utf-8')
    subprocess.run([*git, 'add', '-A'], cwd=repo, check=True)
    subprocess.run([*git, 'commit', '-qm', 'base'], cwd=repo, check=True)
    (repo / 'A.lean').write_text(
        _SOURCE.replace('a line comment', 'reworded'), encoding='utf-8'
    )
    result = subprocess.run(
        [sys.executable, str(_SCRIPT), 'HEAD', '--root', str(repo)],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.strip() == 'A.lean: comment-only'
    (repo / 'B.lean').write_text(_SOURCE.replace('n + 1', 'n + 3'), encoding='utf-8')
    result = subprocess.run(
        [sys.executable, str(_SCRIPT), 'HEAD', '--root', str(repo)],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1
    assert result.stdout.strip().splitlines() == [
        'A.lean: comment-only',
        'B.lean: code changed',
    ]
