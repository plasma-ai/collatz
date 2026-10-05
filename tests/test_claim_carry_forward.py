"""The check of clause (b) of the tier-2 carry-forward rule between two trees."""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys

import pytest

__all__ = [
    'test_unchanged_row_and_card_carry_forward',
    'test_each_meaning_change_ends_carry_forward',
    'test_a_base_without_a_surface_is_checked_in_two_legs',
    'test_a_card_moved_to_another_root_carries_forward',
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
_CARD = 'math/theory/topic/sub/L5_sample_claim/_index.md'
_MANIFEST = 'lean/Manifest.json'
_CLAIM_TEXT = (
    'import Mathlib.Tactic\nimport Collatz.Core\n\n'
    '/-- The statement. -/\ndef Collatz.L5.statement : Prop := Collatz.k = 3\n'
)
_CARD_TEXT = (
    '---\nname: theory/topic/sub/L5_sample_claim\nid: L5\nstatement: |\n'
    '  k equals three.\n  Nothing more.\nstatus: proved\ntier: 2\n'
    'lean: Collatz.L5.claim\n---\n\n# theory/topic/sub/L5_sample_claim\n'
)


def _write(root: pathlib.Path, path: str, text: str) -> None:
    file = root / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text, encoding='utf-8')


def _manifest(axioms: list[str], surface: str | None = 'f00d') -> str:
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
    if surface is not None:
        row['surface'] = {'sha256': surface, 'constants': 2, 'external': 3}
    return json.dumps({'claims': [row]}, indent=1) + '\n'


def _commit(root: pathlib.Path, message: str) -> str:
    subprocess.run([*_GIT, 'add', '-A'], cwd=root, check=True)
    subprocess.run([*_GIT, 'commit', '-qm', message], cwd=root, check=True)
    return subprocess.run(
        ['git', 'rev-parse', 'HEAD'],
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()


def _seed(root: pathlib.Path, manifest: str) -> None:
    root.mkdir()
    subprocess.run([*_GIT, 'init', '-q', '-b', 'main'], cwd=root, check=True)
    _write(root, _SHARED, 'def Collatz.k : Nat := 3 -- the shared constant\n')
    _write(root, _OUTSIDE, 'def Collatz.L6.m : Nat := 4\n')
    _write(root, _CLAIM, _CLAIM_TEXT)
    _write(root, _CARD, _CARD_TEXT)
    _write(root, _MANIFEST, manifest)
    _write(root, 'lean/lean-toolchain', 'leanprover/lean4:v4.32.0-rc1\n')


@pytest.fixture
def repo(tmp_path: pathlib.Path) -> pathlib.Path:
    """A committed tree with a claim module, a shared definition, a card and a manifest with a surface digest."""
    root = tmp_path / 'repo'
    _seed(root, _manifest(['propext']))
    _commit(root, 'base')
    return root


def _run(repo: pathlib.Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(_SCRIPT), 'L5', *args, '--root', str(repo)],
        capture_output=True,
        text=True,
    )


def test_unchanged_row_and_card_carry_forward(repo: pathlib.Path) -> None:
    """An unchanged row and card hold whatever else changed under lean/: the row carries the surface."""
    assert check_carry_forward(repo, 'L5', 'HEAD', None) == []
    _write(repo, _SHARED, 'def Collatz.k : Nat := 3 -- reworded\n')
    _write(repo, _CLAIM, _CLAIM_TEXT.replace('The statement.', 'The claim statement.'))
    assert check_carry_forward(repo, 'L5', 'HEAD', None) == []
    result = _run(repo, 'HEAD')
    assert result.returncode == 0, result.stdout + result.stderr
    assert 'one leg' in result.stdout
    assert 'clause (b) holds' in result.stdout


@pytest.mark.parametrize(
    ('path', 'text', 'reason'),
    [
        (_MANIFEST, _manifest(['propext'], surface='beef'), 'surface digest changed'),
        (
            _CARD,
            _CARD_TEXT.replace(
                '  k equals three.\n  Nothing more.\n', '  k equals four.\n'
            ),
            "card's statement field changed",
        ),
        (
            _MANIFEST,
            _manifest(['propext', 'Classical.choice']),
            'manifest row changed in axioms',
        ),
        ('lean/lean-toolchain', 'leanprover/lean4:v4.33.0\n', 'pin change'),
    ],
    ids=['surface digest', 'card field', 'manifest row', 'toolchain pin'],
)
def test_each_meaning_change_ends_carry_forward(
    repo: pathlib.Path, path: str, text: str, reason: str
) -> None:
    """Each change to the statement's meaning or its pins is a listed reason and a nonzero exit."""
    _write(repo, path, text)
    reasons = check_carry_forward(repo, 'L5', 'HEAD', None)
    assert any(reason in r for r in reasons), reasons
    result = _run(repo, 'HEAD')
    assert result.returncode == 1
    assert 'does not hold' in result.stdout


@pytest.mark.parametrize(
    ('leg1_shared', 'leg1_manifest', 'leg2_surface', 'expected'),
    [
        ('def Collatz.k : Nat := 3 -- reworded\n', None, 'f00d', []),
        (
            'def Collatz.k : Nat := 4 -- the shared constant\n',
            None,
            'f00d',
            ['leg 1', 'code changed inside the import closure'],
        ),
        (
            None,
            _manifest(['propext', 'Classical.choice'], surface='f00d'),
            'f00d',
            ['leg 1', 'manifest row changed in axioms'],
        ),
        (None, None, 'beef', ['leg 2', 'surface digest changed']),
    ],
    ids=[
        'comment-only in leg 1',
        'code change in leg 1',
        'axioms in leg 1',
        'surface in leg 2',
    ],
)
def test_a_base_without_a_surface_is_checked_in_two_legs(
    tmp_path: pathlib.Path,
    leg1_shared: str | None,
    leg1_manifest: str | None,
    leg2_surface: str,
    expected: list[str],
) -> None:
    """A base row without a surface compares shared fields and the closure to the first surface, then surfaces."""
    root = tmp_path / 'repo'
    _seed(root, _manifest(['propext'], surface=None))
    base = _commit(root, 'bound tree, no surface yet')
    if leg1_shared is not None:
        _write(root, _SHARED, leg1_shared)
    _write(root, _MANIFEST, leg1_manifest or _manifest(['propext'], surface='f00d'))
    _commit(root, 'the surface is first recorded')
    row = json.loads((root / _MANIFEST).read_text())
    row['claims'][0]['surface']['sha256'] = leg2_surface
    _write(root, _MANIFEST, json.dumps(row, indent=1) + '\n')
    # a code change outside the closure in leg 2 is not the statement's business
    _write(root, _OUTSIDE, 'def Collatz.L6.m : Nat := 5\n')
    _commit(root, 'head')
    reasons = check_carry_forward(root, 'L5', base, 'HEAD')
    if not expected:
        assert reasons == []
    else:
        assert reasons, 'a reason was expected'
        assert all(any(piece in r for r in reasons) for piece in expected), reasons
    result = _run(root, base, 'HEAD')
    assert 'leg 1' in result.stdout, result.stdout
    assert 'leg 2' in result.stdout, result.stdout
    assert result.returncode == (0 if not expected else 1), (
        result.stdout + result.stderr
    )


def test_a_card_moved_to_another_root_carries_forward(repo: pathlib.Path) -> None:
    """A wiki root rename is a path move: the card is found under either root, and its field still decides."""
    base = subprocess.run(
        ['git', 'rev-parse', 'HEAD'],
        cwd=repo,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    moved = 'corpus/theory/topic/sub/L5_sample_claim/_index.md'
    (repo / 'corpus' / 'theory' / 'topic' / 'sub' / 'L5_sample_claim').mkdir(
        parents=True
    )
    subprocess.run([*_GIT, 'mv', _CARD, moved], cwd=repo, check=True)
    _commit(repo, 'rename the wiki root')
    assert check_carry_forward(repo, 'L5', base, 'HEAD') == []
    _write(
        repo,
        moved,
        _CARD_TEXT.replace(
            '  k equals three.\n  Nothing more.\n', '  k equals four.\n'
        ),
    )
    _commit(repo, 'change the statement under the new root')
    reasons = check_carry_forward(repo, 'L5', base, 'HEAD')
    assert any("card's statement field changed" in r for r in reasons), reasons
