"""Implements the convention-6 gate battery as one runnable.

One command runs the binding pre-commit gates with a per-leg summary
and a single exit code: the generated views current, `wiki update`
pending-free and `wiki lint` clean on every wiki root present, the
reference linter clean, the display gate clean, the tools test suite
green, and pre-commit clean on every working file its configuration
covers (``collatz/`` is excluded whole, and ``lean/`` apart from the
shell scripts under ``lean/scripts/``). The Lean legs (build, axiom
audit, and self-test stamp freshness) are too heavy to run by
default and are never silently certified: they run under ``--lean``,
run under ``--lean-if-changed`` unless the validated-tree receipt
(``lean/.lake/validated.json``) already names the prospective ``lean/``
tree, and otherwise report SKIPPED, visibly; a requested Lean leg fails
when ``lake`` is missing. Under ``--strict`` a wiki or pre-commit leg
whose tool is unavailable fails instead of skipping.
"""

from __future__ import annotations

import dataclasses
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Optional

import tools.core.display_extinction
import tools.core.files
import tools.core.ledger
import tools.core.reflint
from tools.constants import MATH_DIR, WIKI_ROOTS

__all__ = [
    'LegResult',
    'run_gate',
]

#: wiki roots the battery lints, when present
_WIKI_ROOTS = WIKI_ROOTS

#: keep subprocess argument lists bounded without skipping covered files
_PRECOMMIT_BATCH_SIZE = 200

#: validated-tree receipt the conditional Lean legs honor (root-relative)
_LEAN_RECEIPT = 'lean/.lake/validated.json'

#: schema version the receipt carries
_LEAN_RECEIPT_VERSION = 2

#: compiled mathlib root objects, one of which marks a warm lean/.lake cache
#: (the current Lake layout first, the older one second); a source-only
#: dependency checkout is not a cache
_LEAN_MATHLIB_OBJECTS = (
    'lean/.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
    'lean/.lake/packages/mathlib/.lake/build/lib/Mathlib.olean',
)

#: runtime content kept out of the lean/ fingerprint
_LEAN_RUNTIME = ('lean/.lake',)


@dataclasses.dataclass(frozen=True)
class LegResult:
    """Outcome of one gate leg."""

    name: str
    state: str  # PASS | FAIL | SKIPPED
    detail: str = ''
    # a SKIPPED leg whose required tool is missing, as opposed to a
    # deliberate skip (strict mode fails it)
    unavailable: bool = False

    @property
    def failed(self: LegResult) -> bool:
        """Return whether the leg blocks the battery."""
        return self.state == 'FAIL'


def run_gate(
    root: Path,
    *,
    lean: bool = False,
    lean_if_changed: bool = False,
    precommit: bool = True,
    strict: bool = False,
) -> list[LegResult]:
    """Run the convention-6 battery at ``root``; return per-leg results.

    ``lean`` runs the Lean legs unconditionally and refreshes their
    receipt; ``lean_if_changed`` runs them only when the prospective
    ``lean/`` tree differs from the receipt's; ``strict`` fails a leg
    whose required tool is unavailable instead of skipping it.
    """
    legs: list[LegResult] = []

    # generated views current
    math_root = root / MATH_DIR
    if math_root.is_dir():
        try:
            stale = tools.core.ledger.stale_views(math_root)
            names = ', '.join(stale)
            legs.append(
                LegResult('ledger --check', 'PASS')
                if not stale
                else LegResult(
                    'ledger --check', 'FAIL', f'stale: {names} (run `collatz ledger`)'
                )
            )
        except ValueError as e:
            legs.append(LegResult('ledger --check', 'FAIL', f'{e}'))
    else:
        legs.append(LegResult('ledger --check', 'SKIPPED', f'no {MATH_DIR}/ root'))

    # wiki update pending-free + lint clean, per root present
    for name in _WIKI_ROOTS:
        if not (root / name).is_dir():
            legs.append(LegResult(f'wiki {name}', 'SKIPPED', f'no {name}/ root'))
            continue
        update = _run_binary('wiki', 'update', '--path', name, '--check', cwd=root)
        if update.returncode == 127:
            legs.append(
                LegResult(
                    f'wiki {name}', 'SKIPPED', 'wiki unavailable', unavailable=True
                )
            )
            continue
        if update.returncode:
            legs.append(
                LegResult(
                    f'wiki {name}',
                    'FAIL',
                    f'update pending: {_tail(update)}',
                )
            )
            continue
        lint = _run_binary('wiki', 'lint', '--path', name, cwd=root)
        legs.append(
            LegResult(f'wiki {name}', 'PASS')
            if lint.returncode == 0
            else LegResult(f'wiki {name}', 'FAIL', f'lint: {_lint_detail(lint)}')
        )

    # reference linter
    report = tools.core.reflint.lint_references(root)
    legs.append(
        LegResult('reflint', 'PASS')
        if report.clean
        else LegResult(
            'reflint', 'FAIL', f'{len(report.issues)} finding(s): {report.issues[0]}'
        )
    )

    # display gate
    display = tools.core.display_extinction.audit_display_extinction(root)
    legs.append(
        LegResult('display-gate', 'PASS')
        if display.clean
        else LegResult(
            'display-gate',
            'FAIL',
            f'{len(display.offending)} offending display(s),'
            f' {len(display.issues)} issue(s)',
        )
    )

    # repository tests and package doctests, bounded by the root configuration
    if not (root / 'tests').is_dir() or not (root / 'tools').is_dir():
        legs.append(LegResult('pytest tools', 'SKIPPED', 'no tests/ or tools/ tree'))
    elif not (root / 'pyproject.toml').is_file():
        legs.append(LegResult('pytest tools', 'FAIL', 'missing pyproject.toml'))
    else:
        pytest = _run_binary(
            'python', '-m', 'pytest', '-c', str(root / 'pyproject.toml'), '-q', cwd=root
        )
        legs.append(
            LegResult('pytest tools', 'PASS')
            if pytest.returncode == 0
            else LegResult('pytest tools', 'FAIL', _tail(pytest))
        )

    # Cover existing tracked and untracked files so an unstaged migration
    # receives the same checks as its eventual committed tree; only the
    # paths the configuration excludes whole are dropped here.
    if precommit and (root / '.pre-commit-config.yaml').is_file():
        try:
            covered = [
                name
                for name in (
                    path.relative_to(root).as_posix()
                    for path in tools.core.files.repository_files(root)
                )
                if tools.core.files.reaches_precommit(name)
            ]
        except RuntimeError as e:
            legs.append(LegResult('pre-commit', 'FAIL', str(e)))
        else:
            failures = []
            unavailable = False
            for start in range(0, len(covered), _PRECOMMIT_BATCH_SIZE):
                pc = _run_binary(
                    'pre-commit',
                    'run',
                    '--files',
                    *covered[start : start + _PRECOMMIT_BATCH_SIZE],
                    cwd=root,
                )
                if pc.returncode == 127:
                    unavailable = True
                    break
                if pc.returncode:
                    failures.append(_tail(pc))
            if unavailable:
                legs.append(
                    LegResult(
                        'pre-commit',
                        'SKIPPED',
                        'pre-commit unavailable',
                        unavailable=True,
                    )
                )
            elif failures:
                legs.append(LegResult('pre-commit', 'FAIL', '; '.join(failures)))
            else:
                legs.append(LegResult('pre-commit', 'PASS', f'{len(covered)} file(s)'))
    else:
        legs.append(
            LegResult(
                'pre-commit',
                'SKIPPED',
                'disabled' if not precommit else 'no config',
            )
        )

    # lean build + audit: opt-in, never silently certified
    if not (root / 'lean').is_dir():
        legs.append(LegResult('lean build+audit+stamp', 'SKIPPED', 'no lean/ project'))
    elif not (lean or lean_if_changed):
        legs.append(
            LegResult(
                'lean build+audit+stamp',
                'SKIPPED',
                'heavy leg; run with --lean or --lean-if-changed'
                ' (skipped is never certified)',
            )
        )
    else:
        legs.append(_lean_leg(root, conditional=lean_if_changed and not lean))

    # strict mode: a missing required tool fails its leg instead of skipping
    if strict:
        legs = [_strict(leg) for leg in legs]

    return legs


# ------ helper functions


def _lean_leg(root: Path, *, conditional: bool) -> LegResult:
    """Run the Lean legs at ``root/lean``, keeping the validated-tree receipt.

    The prospective ``lean/`` tree is fingerprinted first; when there
    is none (no Git checkout, or Git cannot produce the tree) the legs
    simply run and the detail says why. When ``conditional`` and the
    receipt already names that tree, the leg skips. A cold
    ``lean/.lake`` cache (no compiled mathlib objects) fails before any
    build starts. The shell gate checks the build, audit, and self-test
    stamp freshness. After it passes, the receipt is written only when
    the fingerprint recomputed afterwards still matches -- inputs that
    changed during validation fail the leg, since the validated bytes are
    not the bytes a commit would record, and leave no receipt behind.
    """
    name = 'lean build+audit+stamp'
    # fingerprint the prospective lean/ tree, runtime content excluded
    before, reason = _fingerprint(root)
    # honor a receipt naming exactly this tree
    if conditional and (before is not None) and (before == _read_receipt(root)):
        return LegResult(
            name,
            'SKIPPED',
            f'unchanged inputs previously validated (receipt {_LEAN_RECEIPT})',
        )
    # a cold cache (a source-only mathlib checkout included) never starts a
    # from-scratch build
    if not any((root / path).is_file() for path in _LEAN_MATHLIB_OBJECTS):
        return LegResult(
            name,
            'FAIL',
            "lean/.lake is cold: run 'lake exe cache get' in lean/ or provide"
            ' a matching compiled cache before rerunning',
        )
    # a requested Lean leg without lake cannot do what was asked: a failure
    # of the request, never a skip (--strict governs the always-on legs)
    if shutil.which('lake') is None:
        return LegResult(name, 'FAIL', 'lake unavailable')
    # run the authoritative build, audit, and self-test freshness checks
    gate = _run_binary('bash', 'lean/scripts/gate.sh', cwd=root)
    if gate.returncode:
        return LegResult(name, 'FAIL', _tail(gate))
    checked = 'build, audit, and refusal-test stamp checked'
    # record the validated tree only when there is one and the inputs held still
    if before is None:
        return LegResult(name, 'PASS', f'{checked}; {reason}; no receipt written')
    after, _ = _fingerprint(root)
    if after != before:
        return LegResult(
            name,
            'FAIL',
            'inputs under lean/ changed during validation; rerun the gate'
            ' (no receipt written)',
        )
    _write_receipt(root, before)
    return LegResult(name, 'PASS', f'{checked}; receipt written ({_LEAN_RECEIPT})')


def _fingerprint(root: Path) -> tuple[Optional[str], str]:
    """Return the prospective ``lean/`` tree id and, when there is none, why.

    Outside a Git checkout the reason is fixed; when Git cannot produce
    the tree inside one (a ``lean/`` holding no trackable content, an
    index Git refuses to read) the reason carries Git's message, so the
    leg never mislabels a checkout as absent.
    """
    # fingerprint the prospective lean/ tree, runtime content excluded
    try:
        tree = tools.core.files.prospective_tree(root, 'lean', exclude=_LEAN_RUNTIME)
    except RuntimeError as e:
        return None, f'no prospective lean/ tree ({e})'
    # outside a checkout there is no tree to record
    if tree is None:
        return None, 'not a git checkout'
    return tree, ''


def _read_receipt(root: Path) -> Optional[str]:
    """Return the tree id the validated-tree receipt names, else ``None``.

    A missing, unreadable, malformed, or older-schema receipt reads as
    ``None``, so the full shell gate runs again before its result is trusted.
    """
    # a missing receipt certifies nothing
    path = root / _LEAN_RECEIPT
    if not path.is_file():
        return None
    # parse the record, treating any defect as absence
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None
    if not isinstance(data, dict):
        return None
    if data.get('version') != _LEAN_RECEIPT_VERSION:
        return None
    tree = data.get('tree')
    if not isinstance(tree, str):
        return None
    return tree


def _write_receipt(root: Path, tree: str) -> None:
    """Record ``tree`` as the validated ``lean/`` tree in the receipt file."""
    # write the record under the (ignored) lake cache directory
    path = root / _LEAN_RECEIPT
    path.parent.mkdir(parents=True, exist_ok=True)
    data = {'version': _LEAN_RECEIPT_VERSION, 'tree': tree}
    path.write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')


def _strict(leg: LegResult) -> LegResult:
    """Return ``leg`` failed when it skipped for a missing required tool."""
    if leg.state == 'SKIPPED' and leg.unavailable:
        return dataclasses.replace(
            leg, state='FAIL', detail=f'{leg.detail} (required under --strict)'
        )
    return leg


def _run_binary(name: str, *args: str, cwd: Path) -> subprocess.CompletedProcess:
    """Run a console script (venv-first, then PATH); 127 when unavailable."""
    if name == 'python':
        binary = sys.executable
    else:
        executable = Path(sys.executable)
        binary = shutil.which(name, path=f'{executable.parent}') or shutil.which(name)
    if binary is None:
        return subprocess.CompletedProcess(
            args=(name, *args), returncode=127, stdout=f'{name} unavailable', stderr=''
        )
    return subprocess.run([binary, *args], cwd=cwd, capture_output=True, text=True)


def _lint_detail(result: subprocess.CompletedProcess, limit: int = 500) -> str:
    """Keep wiki issues visible ahead of advisory notes and later findings."""
    # Wiki exits 1 for issues on stdout; advisory notes use stderr. Command
    # errors exit 2. Use that contract without parsing the prose report.
    if result.returncode != 1 or not result.stdout.strip():
        return _tail(result)
    text = ' '.join(result.stdout.split())
    return text[:limit] + (' ...' if len(text) > limit else '')


def _tail(result: subprocess.CompletedProcess, limit: int = 200) -> str:
    """Return the run's last output characters, one line."""
    text = (result.stdout + result.stderr).strip()
    return ' '.join(text[-limit:].split())
