"""Implements the integration gate's merge screen.

The runnable carrier of ``wiki/integration_gate.md``: screen a lane
candidate before it merges. The screen resolves the target, candidate,
and anchor hashes, rehearses the merge without committing it in a
scratch worktree, derives the authoritative rehearsed-target delta, and
runs the seven checks (C1 scope containment, C2 custody, C3 id
discipline, C4 tier honesty, C5 generated-view freshness, C6 gate
battery, C7 refuted standing). Verdict lines are the product;
reproduction is by re-run.

A recorded waiver (``--admit CHECK:path`` with its ``--warrant``)
converts exactly one check's finding on one path into a WAIVED verdict
line carrying the warrant text, so the screen's own output is the
complete decision record -- re-running the screen with the recorded
waivers reproduces the decision, not just the blocks.
"""

from __future__ import annotations

import dataclasses
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import tools.core.ledger
from tools.constants import LEDGER_FILE, MATH_DIR

__all__ = [
    'Admission',
    'ScreenResult',
    'run_screen',
]

#: shared wiki roots every candidate is admitted to write
_SHARED_PREFIXES = ('wiki/',)

#: the generated claim ledger, screened by C5 and admitted in C1
_GENERATED_LEDGER = f'{MATH_DIR}/{LEDGER_FILE}'

#: keep subprocess argument lists bounded without skipping changed files
_PRECOMMIT_BATCH_SIZE = 200

#: checks that accept recorded waivers
_WAIVABLE = ('C1', 'C2', 'C3', 'C4', 'C7')


@dataclasses.dataclass(frozen=True)
class Admission:
    """One recorded waiver: a check, the path it admits, and the warrant."""

    check: str
    path: str
    warrant: str


@dataclasses.dataclass
class ScreenResult:
    """Outcome of one screen run: verdict lines and the final verdict."""

    lines: list[str] = dataclasses.field(default_factory=list)
    blocks: list[str] = dataclasses.field(default_factory=list)
    flags: list[str] = dataclasses.field(default_factory=list)
    exit_code: int = 0

    def verdict(self, check: str, state: str, message: str) -> None:
        """Record one verdict line."""
        self.lines.append(f'[{state}] {check}: {message}')

    def emit(self, line: str) -> None:
        """Record one non-verdict output line."""
        self.lines.append(line)


def run_screen(
    root: Path,
    *,
    owner: str,
    docket: str,
    target: str,
    candidate: str,
    id_block: str | None = None,
    custody: tuple[str, ...] = (),
    anchor: str = 'HEAD',
    admissions: tuple[Admission, ...] = (),
    exclude_prefix: tuple[str, ...] = (),
) -> ScreenResult:
    """Screen ``candidate`` for merging into ``target`` at ``root``.

    Returns the assembled result; ``exit_code`` is 0 iff no BLOCK and
    the baseline holds (2 on a failed baseline). Builds and destroys
    its own scratch worktrees. Explicit ``exclude_prefix`` entries remove
    directory prefixes from the screened delta and are disclosed in the
    result. No directory is excluded by default; the caller remains
    responsible for removing excluded records before integration.
    """
    result = ScreenResult()
    owned = tuple(p.rstrip('/') + '/' for p in docket.split(','))
    excluded_prefixes = tuple(p.rstrip('/') + '/' for p in exclude_prefix)
    custody_map = dict(c.split('=', 1) for c in custody)
    admits = {
        (admission.check, admission.path): admission.warrant for admission in admissions
    }
    used_admits: set[tuple[str, str]] = set()

    def git(
        *args: str, cwd: Path = root, check: bool = True
    ) -> subprocess.CompletedProcess:
        return subprocess.run(
            ['git', *args], cwd=cwd, check=check, capture_output=True, text=True
        )

    def blob(tree: str, path: str) -> str | None:
        r = git('cat-file', '-p', f'{tree}:{path}', check=False)
        return r.stdout if r.returncode == 0 else None

    def waived(check: str, path: str) -> bool:
        """Record and consume a matching admission, if one is on file."""
        warrant = admits.get((check, path))
        if warrant is None:
            return False
        used_admits.add((check, path))
        result.verdict(check, 'WAIVED', f'{path} — warrant: {warrant}')
        return True

    target_hash = git('rev-parse', target).stdout.strip()
    cand_hash = git('rev-parse', candidate).stdout.strip()
    anchor_hash = git('rev-parse', anchor).stdout.strip()
    base = git('merge-base', target_hash, cand_hash).stdout.strip()
    result.emit(f'screened target={target_hash}')
    result.emit(f'screened candidate={cand_hash}')
    result.emit(f'anchor={anchor_hash}')
    result.emit(f'merge-base={base}')

    tmp = Path(tempfile.mkdtemp(prefix='screen_'))
    wt = tmp / 'rehearsal'
    notes: list[str] = []
    try:
        # ---- BASELINE: freshness + lint battery against the base alone ----
        git('worktree', 'add', '--detach', str(wt), target_hash)
        failed = _baseline_battery(wt)
        if failed:
            result.verdict(
                'BASELINE',
                'BASELINE',
                'base fails its own battery (owner of base repairs): ' + failed,
            )
            result.emit('FINAL: BASELINE — merge refused; candidate not evaluated')
            result.exit_code = 2
            return result

        # ---- rehearse the merge without committing --------------------------
        # the rehearsal merge is never committed, but git still demands a
        # committer identity to prepare it — pin a screen-local one so the
        # rehearsal never depends on ambient machine config
        merge = subprocess.run(
            [
                'git',
                '-c',
                'user.name=screen',
                '-c',
                'user.email=screen@localhost',
                'merge',
                '--no-commit',
                '--no-ff',
                cand_hash,
            ],
            cwd=wt,
            capture_output=True,
            text=True,
        )
        if merge.returncode:
            conflicted = subprocess.run(
                ['git', 'diff', '--name-only', '--diff-filter=U'],
                cwd=wt,
                capture_output=True,
                text=True,
            ).stdout.split()
            if conflicted == [_GENERATED_LEDGER]:
                # mechanical recipe: take either side, THEN REGENERATE — a
                # dual-mint conflict is no-fault and expected on every merge
                # after the first; without the regenerate, C5 would blame the
                # lane for drift it never caused (audit finding, fixed)
                git('checkout', '--ours', _GENERATED_LEDGER, cwd=wt)
                git('add', _GENERATED_LEDGER, cwd=wt)
                try:
                    tools.core.ledger.write_ledger(wt / MATH_DIR)
                except Exception as e:
                    result.verdict(
                        'REHEARSAL',
                        'BLOCK',
                        f'ledger regeneration failed on the merged tree: {e}',
                    )
                    result.emit('FINAL: BLOCK')
                    result.exit_code = 1
                    return result
                git('add', _GENERATED_LEDGER, cwd=wt)
                notes.append(
                    'generated-view conflict resolved mechanically '
                    '(ours, regenerated, re-added; C5 screens the result)'
                )
            else:
                result.verdict(
                    'REHEARSAL',
                    'BLOCK',
                    f'merge conflicts outside the generated view: '
                    f'{conflicted} — judgment required, then a new screen',
                )
                result.emit('FINAL: BLOCK')
                result.exit_code = 1
                return result
        rehearsed_tree = git('write-tree', cwd=wt).stdout.strip()
        result.emit(f'rehearsed tree={rehearsed_tree}')

        # ---- authoritative delta: target..rehearsed tree, renames off -------
        delta = git(
            'diff', '--no-renames', '--name-status', target_hash, rehearsed_tree
        ).stdout.splitlines()
        changed = [(ln.split('\t')[0], ln.split('\t')[1]) for ln in delta if ln]
        excluded = [pair for pair in changed if pair[1].startswith(excluded_prefixes)]
        changed = [
            pair for pair in changed if not pair[1].startswith(excluded_prefixes)
        ]
        result.emit(
            f'delta: {len(changed)} path(s)'
            + (
                f'; {len(excluded)} path(s) excluded under prefixes: '
                + ', '.join(excluded_prefixes)
                if excluded_prefixes
                else ''
            )
        )

        # ---- C1 scope containment ------------------------------------------
        viol = []
        for st, path in changed:
            if path == _GENERATED_LEDGER:
                continue
            if any(path.startswith(p) for p in owned):
                continue
            if any(path.startswith(p) for p in _SHARED_PREFIXES):
                continue
            if waived('C1', path):
                continue
            viol.append(f'{st} {path}')
        if viol:
            result.blocks.append('C1')
            result.verdict(
                'C1 scope',
                'BLOCK',
                f'{len(viol)} path(s) outside the docket: ' + '; '.join(viol),
            )
        else:
            result.verdict('C1 scope', 'PASS', 'every changed path admitted')

        # ---- C2 custody ------------------------------------------------------
        # Research is open to contributions within the admitted scope;
        # custody protects theory claims and other controlled surfaces.
        viol = []
        for _, p in changed:
            for pref, cust in custody_map.items():
                if (
                    p.startswith(pref.rstrip('/') + '/')
                    and owner != cust
                    and not p.startswith(f'{MATH_DIR}/research/')
                ):
                    if not waived('C2', p):
                        viol.append(p)
        if viol:
            result.blocks.append('C2')
            result.verdict(
                'C2 custody',
                'BLOCK',
                f'custodial card(s) touched by non-custodian: {viol}',
            )
        else:
            result.verdict('C2 custody', 'PASS', 'custodial surfaces byte-untouched')

        # ---- C3 id discipline + C4 tier honesty + C7 refuted standing -------
        # Block-bounds law: a fresh mint with no allocated block given is
        # UNVERIFIABLE, and an unverifiable mandatory check fails safe to
        # BLOCK — never a silent PASS (audit finding, fixed).
        id_lo, id_hi = (
            (int(x) for x in id_block.split(':')) if id_block else (None, None)
        )
        c3_viol, c4_flags, c7_viol = [], [], []
        fresh_mints = []
        for st, path in changed:
            if not re.fullmatch(rf'{MATH_DIR}/theory/.*/_index\.md', path):
                continue
            new = blob(rehearsed_tree, path)
            old = blob(target_hash, path)
            fm_new = _frontmatter(new) if new else {}
            fm_old = _frontmatter(old) if old else {}
            cid = fm_new.get('id') or fm_old.get('id')
            if st == 'A' and fm_new.get('id'):
                n = int(fm_new['id'][1:])
                fresh_mints.append(fm_new['id'])
                folder = Path(path).parent.name
                if not folder.startswith(f'{fm_new["id"]}_'):
                    if not waived('C3', path):
                        c3_viol.append(f'{path}: folder/frontmatter id disagree')
                if blob(target_hash, path) or blob(base, path):
                    if not waived('C3', path):
                        c3_viol.append(f'{fm_new["id"]}: collides with target/base')
                if id_lo is not None and not (id_lo <= n <= id_hi):
                    if not waived('C3', path):
                        c3_viol.append(
                            f'{fm_new["id"]}: outside allocated block {id_lo}:{id_hi}'
                        )
                if int(fm_new.get('tier', '0') or 0) > 0:
                    if not waived('C4', path):
                        c4_flags.append(
                            f'{fm_new["id"]}: fresh mint born at tier {fm_new["tier"]}'
                        )
            if st == 'M' and fm_old and fm_new:
                t_old = int(fm_old.get('tier', '0') or 0)
                t_new = int(fm_new.get('tier', '0') or 0)
                if t_new > t_old and not waived('C4', path):
                    c4_flags.append(f'{cid}: tier {t_old} -> {t_new} (reader rules)')
                if (
                    fm_old.get('status') == 'refuted'
                    and fm_new.get('status') != 'refuted'
                ):
                    if not waived('C7', path):
                        c7_viol.append(
                            f'{cid}: refuted standing removed by status flip'
                        )
            if st == 'D' and fm_old.get('status') == 'refuted':
                if not waived('C7', path):
                    c7_viol.append(f'{fm_old.get("id")}: refuted card deleted')
        if fresh_mints and id_lo is None:
            c3_viol.append(
                f'fresh mint(s) {fresh_mints} with no --id-block given:'
                ' allocated-block bounds UNVERIFIABLE — re-run with the'
                " candidate's block"
            )
        if c3_viol:
            result.blocks.append('C3')
            result.verdict('C3 ids', 'BLOCK', '; '.join(c3_viol))
        else:
            result.verdict(
                'C3 ids',
                'PASS',
                'id discipline holds'
                + (
                    f' ({len(fresh_mints)} mint(s) in block)'
                    if fresh_mints
                    else ' (no fresh mints)'
                ),
            )
        if c4_flags:
            result.flags.extend(c4_flags)
            result.verdict('C4 tiers', 'FLAG', '; '.join(c4_flags))
        else:
            result.verdict('C4 tiers', 'PASS', 'no tier increases')
        if c7_viol:
            result.blocks.append('C7')
            result.verdict('C7 refuted', 'BLOCK', '; '.join(c7_viol))
        else:
            result.verdict('C7 refuted', 'PASS', 'refuted standing preserved')

        # ---- C5 generated-view freshness on the merged tree ------------------
        git('checkout-index', '-a', '-f', cwd=wt)  # materialize the index
        c5 = _ledger_check(wt)
        if c5:
            result.blocks.append('C5')
            result.verdict(
                'C5 freshness', 'BLOCK', f'ledger drift on merged tree: {c5}'
            )
        else:
            result.verdict('C5 freshness', 'PASS', 'generated ledger current')

        # ---- C6 gate battery: synced to the binding convention-6 gates -------
        # wiki lint per touched root, reflint, and display-gate always; the
        # pytest leg is conditional on a tools/ touch and the pre-commit leg
        # on any touch outside collatz/ and lean/ (their convention coverage);
        # a lean/ touch is flagged — the Lean build and audit are too heavy
        # to run per-merge and are never silently certified.
        roots = {MATH_DIR}
        for _, p in changed:
            if p.startswith('wiki/'):
                roots.add('wiki')
            if p.startswith('expedition/guides/'):
                roots.add('expedition/guides')
        c6_fail = []
        for root_name in sorted(roots):
            r1 = _run_tool('wiki', 'lint', '--path', root_name, cwd=wt)
            if r1.returncode:
                c6_fail.append(f'lint {root_name}: {r1.stdout.strip()[:200]}')
        r2 = _run_tool('tools', 'reflint', cwd=wt)
        if r2.returncode:
            c6_fail.append(f'reflint: {r2.stdout.strip()[:200]}')
        r3 = _run_tool('tools', 'display-gate', cwd=wt)
        if r3.returncode:
            c6_fail.append(f'display-gate: {r3.stdout.strip()[:200]}')
        if any(p.startswith('tools/') for _, p in changed):
            r4 = _run_tool('python', '-m', 'pytest', str(wt / 'tools'), '-q', cwd=wt)
            if r4.returncode:
                c6_fail.append(f'pytest: {r4.stdout.strip()[-200:]}')
        outside = [
            p
            for status, p in changed
            if status != 'D'
            and (wt / p).is_file()
            and not p.startswith((f'{MATH_DIR}/', 'lean/'))
        ]
        for start in range(0, len(outside), _PRECOMMIT_BATCH_SIZE):
            r5 = _run_tool(
                'pre-commit',
                'run',
                '--files',
                *outside[start : start + _PRECOMMIT_BATCH_SIZE],
                cwd=wt,
            )
            if r5.returncode == 127:
                result.flags.append(
                    'pre-commit unavailable: leg skipped, never silently certified'
                )
                break
            elif r5.returncode:
                c6_fail.append(f'pre-commit: {r5.stdout.strip()[-200:]}')
        if any(p.startswith('lean/') for _, p in changed):
            result.flags.append(
                'lean/ touched: Lean build + audit required, never silently certified'
            )
            result.verdict('C6 gates', 'FLAG', 'lean/ touched (build+audit owed)')
        if c6_fail:
            result.blocks.append('C6')
            result.verdict('C6 gates', 'BLOCK', '; '.join(c6_fail))
        elif not any(p.startswith('lean/') for _, p in changed):
            result.verdict(
                'C6 gates',
                'PASS',
                f'lint clean on {sorted(roots)}; reflint, display-gate'
                ' and conditional legs clean',
            )

        for note in notes:
            result.emit(f'note: {note}')
        for check, path in sorted(set(admits) - used_admits):
            result.emit(f'note: unused admission {check}:{path} (nothing to waive)')
        if result.blocks:
            result.emit(f'FINAL: BLOCK ({", ".join(result.blocks)})')
            result.exit_code = 1
        elif result.flags:
            result.emit(f'FINAL: FLAG — merges once a reader rules: {result.flags}')
        else:
            result.emit('FINAL: PASS')
        return result
    finally:
        subprocess.run(
            ['git', 'worktree', 'remove', '--force', str(wt)],
            cwd=root,
            capture_output=True,
        )
        shutil.rmtree(tmp, ignore_errors=True)


# ------ helper functions


def _frontmatter(blob_text: str) -> dict[str, str]:
    """Parse the leading YAML-ish frontmatter block into a flat dict."""
    fm = {}
    lines = blob_text.splitlines()
    if not lines or lines[0] != '---':
        return fm
    for ln in lines[1:]:
        if ln == '---':
            break
        m = re.match(r'^(\w+):\s*(.*)$', ln)
        if m:
            fm[m.group(1)] = m.group(2).strip()
    return fm


def _ledger_check(wt: Path) -> str:
    """Check the worktree's generated ledger; return the drift, '' if current."""
    math_root = wt / MATH_DIR
    if not math_root.is_dir():
        return ''
    try:
        content = tools.core.ledger.generate_ledger(math_root)
    except ValueError as e:
        return f'{e}'
    ledger = math_root / LEDGER_FILE
    if not ledger.is_file():
        return 'missing generated ledger'
    if ledger.read_text(encoding='utf-8') != content:
        return 'stale generated ledger'
    return ''


def _baseline_battery(wt: Path) -> str:
    """Run the freshness + lint battery against the base; '' when it holds."""
    drift = _ledger_check(wt)
    if drift:
        return f'ledger: {drift}'
    lint = _run_tool('wiki', 'lint', '--path', MATH_DIR, cwd=wt)
    if lint.returncode:
        return f'lint rc={lint.returncode}'
    ref = _run_tool('tools', 'reflint', cwd=wt)
    if ref.returncode:
        return f'reflint rc={ref.returncode}'
    return ''


def _run_tool(name: str, *args: str, cwd: Path) -> subprocess.CompletedProcess:
    """Run a sibling console script (venv-first), degrading to PATH.

    A missing binary returns returncode 127 with the miss named, so a
    caller can distinguish unavailable from failed.
    """
    import sys

    executable = Path(sys.executable)
    binary = shutil.which(name, path=f'{executable.parent}') or shutil.which(name)
    if name == 'python':
        binary = sys.executable
    if binary is None:
        return subprocess.CompletedProcess(
            args=(name, *args), returncode=127, stdout=f'{name} unavailable', stderr=''
        )
    return subprocess.run([binary, *args], cwd=cwd, capture_output=True, text=True)
