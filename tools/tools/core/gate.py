"""Implements the convention-6 gate battery as one runnable.

One command runs the binding pre-commit gates with a per-leg summary
and a single exit code: the generated ledger current, `wiki update`
pending-free and `wiki lint` clean on every wiki root present, the
reference linter clean, the display gate clean, the tools test suite
green, and pre-commit clean outside ``collatz/`` and ``lean/``. The Lean
legs (`lake build` + `lake exe audit --check`) are too heavy to run by
default and are never silently certified: they run under ``--lean``
and otherwise report SKIPPED, visibly.
"""

from __future__ import annotations

import dataclasses
import shutil
import subprocess
import sys
from pathlib import Path

import tools.core.display_extinction
import tools.core.files
import tools.core.ledger
import tools.core.reflint
from tools.constants import LEDGER_FILE, MATH_DIR, WIKI_ROOTS

__all__ = [
    'LegResult',
    'run_gate',
]

#: wiki roots the battery lints, when present
_WIKI_ROOTS = WIKI_ROOTS

#: keep subprocess argument lists bounded without skipping covered files
_PRECOMMIT_BATCH_SIZE = 200


@dataclasses.dataclass(frozen=True)
class LegResult:
    """Outcome of one gate leg."""

    name: str
    state: str  # PASS | FAIL | SKIPPED
    detail: str = ''

    @property
    def failed(self: LegResult) -> bool:
        """Return whether the leg blocks the battery."""
        return self.state == 'FAIL'


def run_gate(
    root: Path,
    *,
    lean: bool = False,
    precommit: bool = True,
) -> list[LegResult]:
    """Run the convention-6 battery at ``root``; return per-leg results."""
    legs: list[LegResult] = []

    # ledger freshness
    math_root = root / MATH_DIR
    if math_root.is_dir():
        try:
            content = tools.core.ledger.generate_ledger(math_root)
            ledger = math_root / LEDGER_FILE
            current = ledger.is_file() and (
                ledger.read_text(encoding='utf-8') == content
            )
            legs.append(
                LegResult('ledger --check', 'PASS')
                if current
                else LegResult('ledger --check', 'FAIL', 'stale (run `tools ledger`)')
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
            legs.append(LegResult(f'wiki {name}', 'SKIPPED', 'wiki unavailable'))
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
            else LegResult(f'wiki {name}', 'FAIL', f'lint: {_tail(lint)}')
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

    # tools test suite
    if (root / 'tools').is_dir():
        pytest = _run_binary(
            'python', '-m', 'pytest', str(root / 'tools'), '-q', cwd=root
        )
        legs.append(
            LegResult('pytest tools', 'PASS')
            if pytest.returncode == 0
            else LegResult('pytest tools', 'FAIL', _tail(pytest))
        )
    else:
        legs.append(LegResult('pytest tools', 'SKIPPED', 'no tools/ package'))

    # Cover existing tracked and untracked files so an unstaged migration
    # receives the same checks as its eventual committed tree.
    if precommit and (root / '.pre-commit-config.yaml').is_file():
        covered = [
            path.relative_to(root).as_posix()
            for path in tools.core.files.repository_files(root)
            if not path.relative_to(root)
            .as_posix()
            .startswith((f'{MATH_DIR}/', 'lean/'))
        ]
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
            legs.append(LegResult('pre-commit', 'SKIPPED', 'pre-commit unavailable'))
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
        legs.append(LegResult('lean build+audit', 'SKIPPED', 'no lean/ project'))
    elif not lean:
        legs.append(
            LegResult(
                'lean build+audit',
                'SKIPPED',
                'heavy leg; run with --lean (skipped is never certified)',
            )
        )
    else:
        build = _run_binary('lake', 'build', cwd=root / 'lean')
        if build.returncode:
            legs.append(LegResult('lean build+audit', 'FAIL', _tail(build)))
        else:
            audit = _run_binary('lake', 'exe', 'audit', '--check', cwd=root / 'lean')
            legs.append(
                LegResult('lean build+audit', 'PASS')
                if audit.returncode == 0
                else LegResult('lean build+audit', 'FAIL', _tail(audit))
            )

    return legs


# ------ helper functions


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


def _tail(result: subprocess.CompletedProcess, limit: int = 200) -> str:
    """Return the run's last output characters, one line."""
    text = (result.stdout + result.stderr).strip()
    return ' '.join(text[-limit:].split())
