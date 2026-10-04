"""The interim check of clause (b) of the tier-2 carry-forward rule."""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys

import pytest

__all__ = [
    'test_unchanged_and_comment_only_trees_carry_forward',
    'test_each_meaning_change_ends_carry_forward',
]

_ROOT = pathlib.Path(__file__).resolve().parents[1]
_SCRIPT = _ROOT / 'scripts' / 'claim_carry_forward.py'
sys.path.insert(0, str(_SCRIPT.parent))
from claim_carry_forward import check_carry_forward  # noqa: E402

_GIT = ['git', '-c', 'user.name=t', '-c', 'user.email=t@example.invalid']
#: the claim's statement module, as its manifest row records it, and its file
_MODULE = 'Collatz.Topic.L5_SampleClaim.Statement'
_CLAIM = 'lean/Collatz/Topic/L5_SampleClaim/Statement.lean'
#: a shared definition the statement imports and a module outside its closure
_SHARED = 'lean/Collatz/Core.lean'
_OUTSIDE = 'lean/Collatz/Topic/L6_Other/Statement.lean'
#: the card, nested two folder levels under theory as the corpus allows
_CARD = 'collatz/theory/topic/sub/L5_sample_claim/_index.md'
_MANIFEST = 'lean/Manifest.json'


def _write(root: pathlib.Path, path: str, text: str) -> None:
    file = root / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text, encoding='utf-8')


def _manifest(axioms: list[str]) -> str:
    row = {
        'id': 'L5',
        'module': _MODULE,
        'decls': [
            {'role': 'statement', 'name': 'Collatz.L5.statement'},
            {'role': 'claim', 'name': 'Collatz.L5.claim'},
        ],
        'axioms': axioms,
        'compiler': [],
        'depends': [],
        'statement': {'sha256': 'a', 'sha256Unfolded': 'b', 'pretty': 'x'},
    }
    return json.dumps({'claims': [row]}, indent=1) + '\n'


@pytest.fixture
def repo(tmp_path: pathlib.Path) -> pathlib.Path:
    """A committed tree with a claim module, a shared definition it imports, a card and a manifest."""
    root = tmp_path / 'repo'
    root.mkdir()
    subprocess.run([*_GIT, 'init', '-q', '-b', 'main'], cwd=root, check=True)
    _write(root, _SHARED, 'def Collatz.k : Nat := 3 -- the shared constant\n')
    _write(root, _OUTSIDE, 'def Collatz.L6.m : Nat := 4\n')
    _write(
        root,
        _CLAIM,
        'import Mathlib.Tactic\nimport Collatz.Core\n\n/-- The statement. -/\ndef Collatz.L5.statement : Prop := Collatz.k = 3\n',
    )
    _write(
        root,
        _CARD,
        '---\nname: theory/topic/sub/L5_sample_claim\nid: L5\nstatement: |\n  k equals three.\n  Nothing more.\nstatus: proved\ntier: 2\nlean: Collatz.L5.claim\n---\n\n# theory/topic/sub/L5_sample_claim\n',
    )
    _write(root, _MANIFEST, _manifest(['propext']))
    _write(root, 'lean/lean-toolchain', 'leanprover/lean4:v4.32.0-rc1\n')
    subprocess.run([*_GIT, 'add', '-A'], cwd=root, check=True)
    subprocess.run([*_GIT, 'commit', '-qm', 'base'], cwd=root, check=True)
    return root


def test_unchanged_and_comment_only_trees_carry_forward(repo: pathlib.Path) -> None:
    """No change, a comment-only change in the closure, and a code change outside it all hold."""
    assert check_carry_forward(repo, 'L5', 'HEAD', None) == []
    _write(repo, _SHARED, 'def Collatz.k : Nat := 3 -- reworded\n')
    _write(repo, _OUTSIDE, 'def Collatz.L6.m : Nat := 5\n')
    _write(
        repo,
        _CLAIM,
        (repo / _CLAIM).read_text().replace('The statement.', 'The claim statement.'),
    )
    assert check_carry_forward(repo, 'L5', 'HEAD', None) == []
    result = subprocess.run(
        [sys.executable, str(_SCRIPT), 'L5', 'HEAD', '--root', str(repo)],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert 'clause (b) holds' in result.stdout


@pytest.mark.parametrize(
    ('path', 'text', 'reason'),
    [
        (
            _SHARED,
            'def Collatz.k : Nat := 4 -- the shared constant\n',
            'code changed inside the import closure',
        ),
        (
            _CLAIM,
            'import Mathlib.Tactic\nimport Collatz.Core\n\ndef Collatz.L5.statement : Prop := Collatz.k = 4\n',
            'code changed inside the import closure',
        ),
        (
            _CARD,
            '---\nname: theory/topic/sub/L5_sample_claim\nid: L5\nstatement: |\n  k equals four.\nstatus: proved\ntier: 2\nlean: Collatz.L5.claim\n---\n\n# theory/topic/sub/L5_sample_claim\n',
            "card's statement field changed",
        ),
        (
            _MANIFEST,
            _manifest(['propext', 'Classical.choice']),
            'manifest row changed in axioms',
        ),
        ('lean/lean-toolchain', 'leanprover/lean4:v4.33.0\n', 'pin change'),
    ],
    ids=[
        'shared definition',
        'statement',
        'card field',
        'manifest row',
        'toolchain pin',
    ],
)
def test_each_meaning_change_ends_carry_forward(
    repo: pathlib.Path, path: str, text: str, reason: str
) -> None:
    """Each change to the statement's meaning or its pins is a listed reason and a nonzero exit."""
    _write(repo, path, text)
    reasons = check_carry_forward(repo, 'L5', 'HEAD', None)
    assert any(reason in r for r in reasons), reasons
    result = subprocess.run(
        [sys.executable, str(_SCRIPT), 'L5', 'HEAD', '--root', str(repo)],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1
    assert 'does not hold' in result.stdout
