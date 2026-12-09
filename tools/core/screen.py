"""Implements the integration gate's merge screen.

The runnable carrier of ``docs/integration_gate.md``: screen a candidate
branch before it merges. The screen resolves the target, candidate,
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
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from wiki.core import format

import tools.core.files
from tools.constants import (
    DOCS_DIR,
    LEDGER_FILE,
    MATH_DIR,
    STANDING_FILE,
    TOOLING_PATHS,
    WIKI_ROOTS,
)

__all__ = [
    'Admission',
    'ScreenResult',
    'run_screen',
]

#: the shared conventions root every candidate is admitted to write
_SHARED_PREFIXES = (f'{DOCS_DIR}/',)

#: the generated claim views, screened by C5 and admitted in C1
_GENERATED_VIEWS = (f'{MATH_DIR}/{LEDGER_FILE}', f'{MATH_DIR}/{STANDING_FILE}')

#: keep subprocess argument lists bounded without skipping changed files
_PRECOMMIT_BATCH_SIZE = 200

#: bound each subprocess diagnostic in the decision record
_FAILURE_DETAIL_LIMIT = 200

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
    bounds = _id_bounds(id_block)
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
            if conflicted and set(conflicted) <= set(_GENERATED_VIEWS):
                # mechanical recipe: take either side, THEN REGENERATE — a
                # dual-mint conflict is no-fault and expected on every merge
                # after the first; without the regenerate, C5 would blame the
                # candidate for drift it never caused
                for view in conflicted:
                    git('checkout', '--ours', view, cwd=wt)
                    git('add', view, cwd=wt)
                regenerated = _run_tool('collatz', 'ledger', cwd=wt)
                if regenerated.returncode:
                    result.verdict(
                        'REHEARSAL',
                        'BLOCK',
                        'ledger regeneration failed on the merged tree: '
                        + (regenerated.stdout + regenerated.stderr).strip(),
                    )
                    result.emit('FINAL: BLOCK')
                    result.exit_code = 1
                    return result
                git('add', *_GENERATED_VIEWS, cwd=wt)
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
            if path in _GENERATED_VIEWS:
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
        # BLOCK — never a silent PASS.
        c3_viol, c4_flags, c7_viol = [], [], []
        c5_fail = []
        fresh_mints = []
        # a claim folder moved within the delta keeps its id: pair its deleted
        # and added index pages by id, so the move is judged as an edit of the
        # card, never as a mint and a deletion
        sources: dict[str, str] = {}
        destinations: set[str] = set()
        for st, path in changed:
            if not re.fullmatch(rf'{MATH_DIR}/theory/.*/_index\.md', path):
                continue
            if st == 'D':
                cid = _frontmatter(blob(target_hash, path) or '').get('id')
                if cid:
                    sources[cid] = path
            elif st == 'A':
                cid = _frontmatter(blob(rehearsed_tree, path) or '').get('id')
                if cid:
                    destinations.add(cid)
        moved = {cid: path for cid, path in sources.items() if cid in destinations}
        for st, path in changed:
            if not re.fullmatch(rf'{MATH_DIR}/theory/.*/_index\.md', path):
                continue
            new = blob(rehearsed_tree, path)
            old = blob(target_hash, path)
            fm_new = _frontmatter(new) if new else {}
            fm_old = _frontmatter(old) if old else {}
            # a moved card reads its target fields from the page it left
            source = moved.get(fm_new.get('id', '')) if st == 'A' else None
            if source is not None:
                fm_old = _frontmatter(blob(target_hash, source) or '')
            edited = st == 'M' or source is not None
            cid = fm_new.get('id') or fm_old.get('id')
            n = None
            if 'id' in fm_new:
                try:
                    if not re.fullmatch(r'L[0-9]+', fm_new['id']):
                        raise ValueError('Expected L followed by an integer.')
                    n = int(fm_new['id'][1:])
                except ValueError:
                    if not waived('C3', path):
                        c3_viol.append(f'{path}: invalid claim id {fm_new["id"]!r}')
            tiers = []
            for label, fields in (('target', fm_old), ('candidate', fm_new)):
                value = fields.get('tier', '0') or '0'
                try:
                    tiers.append(int(value))
                except ValueError:
                    c5_fail.append(f'{path}: invalid {label} tier {value!r}')
                    tiers.append(None)
            t_old, t_new = tiers
            if st == 'A' and n is not None:
                folder = Path(path).parent.name
                if not folder.startswith(f'{fm_new["id"]}_'):
                    if not waived('C3', path):
                        c3_viol.append(f'{path}: folder/frontmatter id disagree')
            if st == 'A' and n is not None and source is None:
                fresh_mints.append(fm_new['id'])
                if blob(target_hash, path) or blob(base, path):
                    if not waived('C3', path):
                        c3_viol.append(f'{fm_new["id"]}: collides with target/base')
                if bounds is not None:
                    id_lo, id_hi = bounds
                    if not (id_lo <= n <= id_hi) and not waived('C3', path):
                        c3_viol.append(
                            f'{fm_new["id"]}: outside allocated block {id_lo}:{id_hi}'
                        )
                if t_new is not None and t_new > 0:
                    if not waived('C4', path):
                        c4_flags.append(
                            f'{fm_new["id"]}: fresh mint born at tier {fm_new["tier"]}'
                        )
            if edited and fm_old and fm_new:
                if t_old is not None and t_new is not None:
                    if t_new > t_old and not waived('C4', path):
                        c4_flags.append(
                            f'{cid}: tier {t_old} -> {t_new} (reader rules)'
                        )
            if (
                edited
                and fm_old.get('status') == 'refuted'
                and fm_new.get('status') != 'refuted'
            ):
                if not waived('C7', path):
                    c7_viol.append(f'{cid}: refuted standing removed by status flip')
            if (
                st == 'D'
                and fm_old.get('status') == 'refuted'
                and fm_old.get('id') not in moved
            ):
                if not waived('C7', path):
                    c7_viol.append(f'{fm_old.get("id")}: refuted card deleted')
        if fresh_mints and bounds is None:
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
            c5_fail.append(c5)
        if c5_fail:
            details = '; '.join(c5_fail)
            result.blocks.append('C5')
            result.verdict(
                'C5 freshness', 'BLOCK', f'ledger drift on merged tree: {details}'
            )
        else:
            result.verdict('C5 freshness', 'PASS', 'generated ledger current')

        # ---- C6 gate battery: synced to the binding convention-6 gates -------
        # wiki lint on every wiki root present, as the gate runs it (a stale
        # cross-root link is reported on the root that holds the linking page,
        # so an untouched root can carry a candidate's break), reflint, and
        # display-gate always; the
        # pytest runs on a touch of a tooling path (TOOLING_PATHS);
        # pre-commit runs on any touch its configuration covers (the
        # converter's sidecars and canonicals, the evidence records and lean/
        # apart from its README and gate scripts stay out); a lean/ touch is
        # flagged — the Lean build, audit, self-test stamp, and kernel replay
        # checks are too heavy to run per-merge and never silently certified.
        c6_fail, c6_flags = [], []
        roots = [name for name in WIKI_ROOTS if (wt / name).is_dir()]
        for root_name in roots:
            r1 = _wiki_lint(wt, root_name)
            if r1:
                c6_fail.append(f'lint {root_name}: {r1}')
        r2 = _run_tool('collatz', 'reflint', cwd=wt)
        if r2.returncode:
            c6_fail.append(f'reflint: {_failure_detail(r2)}')
        r3 = _run_tool('collatz', 'display-gate', cwd=wt)
        if r3.returncode:
            c6_fail.append(f'display-gate: {_failure_detail(r3)}')
        if any(
            p == tooling or (tooling.endswith('/') and p.startswith(tooling))
            for _, p in changed
            for tooling in TOOLING_PATHS
        ):
            r4 = _run_tool(
                'python',
                '-m',
                'pytest',
                '-c',
                str(wt / 'pyproject.toml'),
                '-q',
                cwd=wt,
            )
            if r4.returncode:
                c6_fail.append(f'pytest: {_failure_detail(r4)}')
        if any(p in ('pyproject.toml', 'uv.lock') for _, p in changed):
            c6_flags.append(
                'Python project or lock changed: fresh environment sync, wheel/install'
                ' and entry-point validation required; pytest uses the invoking environment'
            )
        outside = []
        if not (wt / '.pre-commit-config.yaml').is_file():
            c6_fail.append('pre-commit: missing .pre-commit-config.yaml')
        else:
            try:
                files = set(tools.core.files.repository_files(wt))
            except RuntimeError as e:
                c6_fail.append(
                    f'pre-commit working-file enumeration: {_head_detail(str(e))}'
                )
            else:
                # the configuration's own top-level filters decide what reaches
                # a hook
                try:
                    covers = tools.core.files.precommit_coverage(wt)
                except ValueError as e:
                    c6_fail.append(f'pre-commit configuration: {_head_detail(str(e))}')
                else:
                    outside = [
                        p
                        for status, p in changed
                        if status != 'D' and wt / p in files and covers(p)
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
                c6_flags.append(
                    'pre-commit unavailable: leg skipped, never silently certified; '
                    + _failure_detail(r5)
                )
                break
            elif r5.returncode:
                c6_fail.append(f'pre-commit: {_failure_detail(r5)}')
        if any(p.startswith('lean/') for _, p in changed):
            c6_flags.append(
                'lean/ touched: Lean build + audit + self-test stamp + kernel replay'
                ' required, never silently certified'
            )
        result.flags.extend(c6_flags)
        if c6_fail:
            result.blocks.append('C6')
            result.verdict('C6 gates', 'BLOCK', '; '.join([*c6_fail, *c6_flags]))
        elif c6_flags:
            result.verdict('C6 gates', 'FLAG', '; '.join(c6_flags))
        else:
            result.verdict(
                'C6 gates',
                'PASS',
                f'lint clean on {roots}; reflint, display-gate'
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


def _id_bounds(value: str | None) -> tuple[int, int] | None:
    """Parse an optional ordered allocation block before screening starts."""
    if value is None:
        return None
    message = '--id-block must be one ordered integer pair lo:hi.'
    matched = re.fullmatch(r'([+-]?[0-9]+):([+-]?[0-9]+)', value)
    if matched is None:
        raise ValueError(message)
    try:
        lo, hi = (int(part) for part in matched.groups())
    except ValueError as e:
        raise ValueError(message) from e
    if lo > hi:
        raise ValueError(message)
    return lo, hi


def _head_detail(text: str) -> str:
    """Return a single-line leading diagnostic bounded by ``_FAILURE_DETAIL_LIMIT``."""
    folded = ' '.join(text.split())
    return folded[:_FAILURE_DETAIL_LIMIT] + (
        ' ...' if len(folded) > _FAILURE_DETAIL_LIMIT else ''
    )


def _failure_detail(result: subprocess.CompletedProcess) -> str:
    """Return a bounded combined-stream diagnostic, with an exit-code fallback."""
    detail = '\n'.join(part.strip() for part in (result.stdout, result.stderr) if part)
    tail = ' '.join(detail.strip()[-_FAILURE_DETAIL_LIMIT:].split())
    return tail or f'exit {result.returncode}'


def _frontmatter(blob_text: str) -> dict[str, str]:
    """Read a claim page's id, status and tier as the ledger reads them."""
    frontmatter, _ = format.extract_frontmatter(blob_text.split('\n'))
    if not frontmatter:
        return {}
    return {
        key: value
        for key in ('id', 'status', 'tier')
        if (value := format.read_frontmatter_field(frontmatter, key)) is not None
    }


def _ledger_check(wt: Path) -> str:
    """Check the worktree's generated views; return the drift, '' if current."""
    math_root = wt / MATH_DIR
    if not math_root.is_dir():
        return ''
    checked = _run_tool('collatz', 'ledger', '--check', cwd=wt)
    if checked.returncode:
        return _failure_detail(checked)
    return ''


def _baseline_battery(wt: Path) -> str:
    """Run the freshness + lint battery against the base; '' when it holds."""
    drift = _ledger_check(wt)
    if drift:
        return f'ledger: {drift}'
    roots = [name for name in WIKI_ROOTS if (wt / name).is_dir()]
    for root_name in roots:
        lint = _wiki_lint(wt, root_name)
        if lint:
            return f'lint {root_name}: {lint}'
    ref = _run_tool('collatz', 'reflint', cwd=wt)
    if ref.returncode:
        return f'reflint: {_failure_detail(ref)}'
    return ''


def _wiki_lint(wt: Path, root_name: str) -> str:
    """Lint one wiki root of the worktree; return the failure, '' when it holds.

    The lint reads ``wiki lint --json``: an issue fails it, and so does a stale
    wikilink, which the wiki tool reports as a ``link_stale`` note; every other
    note stays advisory.
    """
    lint = _run_tool('wiki', 'lint', '--path', root_name, '--json', cwd=wt)
    try:
        report = json.loads(lint.stdout)
        findings = [row['text'] for row in report['issues']]
        findings.extend(
            row['text'] for row in report['notes'] if row['kind'] == 'link_stale'
        )
    except (ValueError, KeyError, TypeError):
        return _failure_detail(lint)
    if findings:
        return _head_detail('; '.join(findings))
    if lint.returncode:
        return _failure_detail(lint)
    return ''


def _run_tool(name: str, *args: str, cwd: Path) -> subprocess.CompletedProcess:
    """Run a candidate CLI or a sibling console script (venv-first).

    A missing binary returns returncode 127 with the miss named, so a
    caller can distinguish unavailable from failed. Python subprocesses load
    the screened checkout's own ``tools`` package, never the host's editable
    install or bytecode from an earlier checkout.
    """
    import sys

    environment = dict(os.environ)
    if name in ('collatz', 'python'):
        if (cwd / 'tools' / '__init__.py').is_file():
            environment['PYTHONPATH'] = str(cwd)
        elif name == 'collatz':
            return subprocess.CompletedProcess(
                args=(name, *args),
                returncode=127,
                stdout='collatz package unavailable in screened checkout',
                stderr='',
            )
    if name == 'collatz':
        command = [
            sys.executable,
            '-c',
            'from tools.cli.main import cli; cli()',
            *args,
        ]
    else:
        executable = Path(sys.executable)
        binary = shutil.which(name, path=f'{executable.parent}') or shutil.which(name)
        if name == 'python':
            binary = sys.executable
        if binary is None:
            return subprocess.CompletedProcess(
                args=(name, *args),
                returncode=127,
                stdout=f'{name} unavailable',
                stderr='',
            )
        command = [binary, *args]
    # isolate every command from timestamp-valid bytecode left by the baseline
    with tempfile.TemporaryDirectory(prefix='screen_bytecode_') as bytecode:
        environment['PYTHONPYCACHEPREFIX'] = bytecode
        return subprocess.run(
            command,
            cwd=cwd,
            capture_output=True,
            text=True,
            env=environment,
        )
