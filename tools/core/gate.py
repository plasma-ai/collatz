"""Functions for the repository's non-mathematical gate battery.

The battery checks generated repository structure, every wiki root, repository
tests and package doctests, and working files. Mathematical evidence is never
discovered or executed. Native Lean validation is expensive and therefore opt-in,
with an explicit visible skip otherwise: ``--lean`` runs it, ``--lean-if-changed``
runs it unless the validated-tree receipt (``lean/.lake/validated.json``) already
names the prospective ``lean/`` tree and no file under ``lean/`` outside the
build folder is one Git does not track, ``--lean-wrapper`` runs its launcher through
a caller's command such as a lock wrapper, ``--intake`` skips the repository tests
for a merge whose later full battery runs them, ``--light`` runs a light battery
for a hook run before every commit, and ``--strict`` fails a leg whose required tool is unavailable instead of skipping
it.
"""

from __future__ import annotations

import dataclasses
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time
from typing import Optional

import tools.core.audits
import tools.core.display_extinction
import tools.core.files
import tools.core.ledger
import tools.core.problem_claims
import tools.core.reflint
from tools.constants import MATH_DIR, TOOLING_PATHS, WIKI_ROOTS

__all__ = [
    'LegResult',
    'run_gate',
]

# keep each pre-commit run's arguments and inherited environment within a
# quarter of the smallest host argument limit (ARG_MAX, 1 MiB on macOS):
# pre-commit diffs the whole tree around every hook of every run, so a few large
# runs cost far less than many small ones
_PRECOMMIT_ARGUMENT_BYTES = 256 * 1024
# the words of each pre-commit run ahead of its files
_PRECOMMIT_COMMAND = ('pre-commit', 'run', '--color=never', '--files')
# keep each failed command's diagnostic tail within the gate summary
_OUTPUT_TAIL_LIMIT = 400
# keep each failed hook's own output within the gate summary, by the same budget
_HOOK_OUTPUT_LIMIT = _OUTPUT_TAIL_LIMIT
# match a hook's status line in pre-commit's report: its name, the dot leader,
# then the outcome
_HOOK_STATUS = re.compile(
    r'\.{3}(?:\(no files to check\))?(?P<outcome>Passed|Failed|Skipped)$'
)
# pre-commit's line naming a reported hook, directly under its status line
_HOOK_ID = '- hook id: '
# pre-commit's note on a hook during which the whole tree's diff changed
_HOOK_MODIFIED = 'files were modified by this hook'
# keep a failed batch's first written files within the gate summary
_WRITTEN_FILE_LIMIT = 10
# detail of a leg the light battery leaves to the full battery
_LIGHT_SKIP = 'disabled by --light'
# the pre-commit configuration, whose change reaches every working file
_PRECOMMIT_CONFIG = '.pre-commit-config.yaml'
# validated-tree receipt the conditional Lean leg honors, relative to the root
_LEAN_RECEIPT = 'lean/.lake/validated.json'
# schema version the receipt carries
_LEAN_RECEIPT_VERSION = 2
# runtime content kept out of the lean/ fingerprint
_LEAN_RUNTIME = ('lean/.lake',)
# names the Lean launcher admits at the top of lean/, the same nine it holds
_LEAN_ADMITTED_NAMES = (
    '.gitignore',
    'Audit',
    'Collatz',
    'Manifest.json',
    'README.md',
    'lake-manifest.json',
    'lakefile.toml',
    'lean-toolchain',
    'scripts',
)
# a tracked path under lean/ made only of the bytes the launcher admits in one
_LEAN_PLAIN_PATH = re.compile(r'[A-Za-z0-9._/-]+')
# the launcher's verdict on the tracked text, naming the lean/ tree it judged
_LEAN_ON_TREE = re.compile(r'Lean gate passed on tree ([0-9a-f]+)\.')
# the launcher's verdict on a tree with unstaged edits or untracked files
_LEAN_NOT_TRACKED = re.compile(
    r'Lean gate passed, (not on the tracked text:'
    r' \d+ tracked files edited, \d+ untracked)\.'
)
# the launcher's verdict outside a checkout, where it has no tree to name
_LEAN_NO_TREE = 'Lean gate passed.'
# the launcher's verdict after a partial replay, which names no tree
_LEAN_PARTIAL = re.compile(r'Lean gate passed, replay (partial: \d+ of \d+ modules)\.')
# note of a tree that passed with a partial replay, relative to the root; only
# a leg asked for the partial replay reads or writes it, and it is never the
# receipt
_LEAN_PARTIAL_NOTE = 'lean/.lake/partial.json'
# a tree id as the launcher takes one
_LEAN_TREE_ID = re.compile(r'[0-9a-f]{40,64}')


@dataclasses.dataclass(frozen=True)
class LegResult:
    """Outcome of one gate leg."""

    name: str
    state: str
    detail: str = ''
    # the outcome came from a missing required tool or script; strict mode fails
    # a SKIPPED leg carrying this mark and leaves deliberate skips alone
    unavailable: bool = False

    @property
    def failed(self: LegResult) -> bool:
        """Return whether the leg blocks the battery."""
        return self.state == 'FAIL'


def run_gate(
    root: pathlib.Path,
    *,
    lean: bool = False,
    lean_if_changed: bool = False,
    lean_partial: bool = False,
    lean_wrapper: tuple[str, ...] = (),
    precommit: bool = True,
    intake: bool = False,
    light: bool = False,
    strict: bool = False,
    settled: bool = False,
) -> list[LegResult]:
    """Run the repository battery at ``root`` and return per-leg outcomes.

    ``lean`` runs the Lean leg unconditionally and refreshes its validated-tree
    receipt; ``lean_if_changed`` runs it only when the prospective ``lean/``
    tree differs from the receipt's or a file under ``lean/`` outside the build
    folder is one Git does not track; ``lean_partial``, with ``lean_if_changed``,
    has that run replay only the modules whose source differs from the
    receipt's tree, for work in progress; ``lean_wrapper``, the words of a command
    such as a lock wrapper, runs the Lean launcher through that command, only
    when the leg runs it; ``intake`` skips the repository tests, a
    deliberate skip, for a merge whose later full battery runs them; ``light``
    runs a light battery for a hook run before every commit: the wiki roots
    holding a changed path, or every root when a path is gone from one, and
    pre-commit on the changed working files, or on every one when the pre-commit
    configuration changed, beside the structural and reference legs, and the
    repository tests when a changed path is tooling (``TOOLING_PATHS``), while
    the library licenses, the display gate and otherwise the repository tests
    are skipped deliberately, for the full battery to run (a changed path is one
    a commit made now would change, untracked files included; when Git cannot
    list them, every root, working file and test is checked); ``strict`` fails
    a leg whose required tool is unavailable instead of skipping it;
    ``settled`` makes a problem whose provisional standing rests on no claim
    page a failure of the problem claims leg instead of counted transition
    debt.
    """
    # check generated corpus structure
    root = root.resolve()
    legs = [_ledger_leg(root), _problem_claims_leg(root, settled=settled)]
    # the light battery's changed paths; None checks every root and file
    changed = _changed_paths(root) if light else None
    # a link from any root can name a page deleted or renamed away, which only
    # that root's lint reads, so a path gone from a wiki root lints them all
    removed = changed is not None and _removed_from_a_wiki_root(root, changed)

    # check the library cards' license terms against the files they hold
    if light:
        legs.append(LegResult('library licenses', 'SKIPPED', _LIGHT_SKIP))
    else:
        legs.append(_library_licenses_leg(root))

    # check navigation and lint for each wiki root
    for wiki_root in WIKI_ROOTS:
        if changed is None or removed or _touches(changed, wiki_root):
            legs.append(_wiki_leg(root, wiki_root))
        else:
            legs.append(
                LegResult(f'wiki {wiki_root}', 'SKIPPED', f'{_LIGHT_SKIP}; untouched')
            )

    # check the reference and display surfaces
    legs.append(_reflint_leg(root))
    if light:
        legs.append(LegResult('display-gate', 'SKIPPED', _LIGHT_SKIP))
    else:
        legs.append(_display_gate_leg(root))

    # run tests and the remaining repository checks
    if intake:
        legs.append(LegResult('pytest', 'SKIPPED', 'disabled by --intake'))
    elif light and changed is not None and not _tooling(changed):
        legs.append(LegResult('pytest', 'SKIPPED', f'{_LIGHT_SKIP}; no tooling change'))
    elif not (root / 'pyproject.toml').is_file():
        legs.append(LegResult('pytest', 'FAIL', 'missing pyproject.toml'))
    else:
        pytest = _run_binary(
            'python',
            '-m',
            'pytest',
            '-c',
            'pyproject.toml',
            '-q',
            cwd=root,
        )
        legs.append(_command_leg('pytest', pytest))
    # a changed pre-commit configuration can fail any working file
    paths = None if changed is None or _PRECOMMIT_CONFIG in changed else changed
    legs.append(_precommit_leg(root, enabled=precommit, paths=paths))
    legs.append(
        _lean_leg(
            root,
            lean=lean,
            lean_if_changed=lean_if_changed,
            partial=lean_partial,
            wrapper=lean_wrapper,
        )
    )
    # fail, instead of skipping, any leg whose required tool was missing
    if strict:
        legs = [_strict(leg) for leg in legs]
    return legs


# ------ helper functions


def _changed_paths(root: pathlib.Path) -> Optional[set[str]]:
    """Return the paths a commit made now would change, or ``None`` if Git cannot say."""
    try:
        return set(tools.core.files.changed_paths(root))
    except RuntimeError:
        return None


def _touches(changed: set[str], folder: str) -> bool:
    """Return whether any changed path lies under ``folder``."""
    return any(path.startswith(f'{folder}/') for path in changed)


def _removed_from_a_wiki_root(root: pathlib.Path, changed: set[str]) -> bool:
    """Return whether a changed path under a wiki root is gone, deleted or renamed away."""
    return any(
        not os.path.lexists(root / path)
        for path in changed
        for wiki_root in WIKI_ROOTS
        if path.startswith(f'{wiki_root}/')
    )


def _tooling(changed: set[str]) -> bool:
    """Return whether any changed path is a tooling path."""
    return any(
        path == tooling or (tooling.endswith('/') and path.startswith(tooling))
        for path in changed
        for tooling in TOOLING_PATHS
    )


def _ledger_leg(root: pathlib.Path) -> LegResult:
    """Check the generated claim views at the mathematics root without rewriting."""
    # require the mathematics root
    if not (root / MATH_DIR).is_dir():
        return LegResult('ledger --check', 'FAIL', f'missing required {MATH_DIR}/ root')
    # compare each generated view with its regeneration
    try:
        stale = tools.core.ledger.stale_views(root / MATH_DIR)
    except ValueError as e:
        return LegResult('ledger --check', 'FAIL', '; '.join(f'{e}'.split('\n')))
    if stale:
        names = ', '.join(stale)
        return LegResult(
            'ledger --check', 'FAIL', f'stale: {names} (run `collatz ledger`)'
        )
    return LegResult('ledger --check', 'PASS')


def _problem_claims_leg(root: pathlib.Path, *, settled: bool) -> LegResult:
    """Check the problem and claim pages against the claims schema."""
    # require the mathematics root
    if not (root / MATH_DIR).is_dir():
        return LegResult('problem claims', 'FAIL', f'missing required {MATH_DIR}/ root')
    try:
        findings, notes = tools.core.problem_claims.lint_problem_claims(
            root, settled=settled
        )
    except (OSError, ValueError) as error:
        return LegResult('problem claims', 'FAIL', str(error))
    return LegResult(
        'problem claims',
        'FAIL' if findings else 'PASS',
        '; '.join([*findings, *notes]),
    )


def _library_licenses_leg(root: pathlib.Path) -> LegResult:
    """Check every card's license terms against the files it holds and the holding policy."""
    # require the mathematics root
    if not (root / MATH_DIR).is_dir():
        return LegResult(
            'library licenses', 'FAIL', f'missing required {MATH_DIR}/ root'
        )
    try:
        findings, notes = tools.core.audits.audit_library_licenses(root)
    except (OSError, RuntimeError) as error:
        return LegResult('library licenses', 'FAIL', str(error))
    return LegResult(
        'library licenses',
        'FAIL' if findings else 'PASS',
        '; '.join([*findings, *notes]),
    )


def _reflint_leg(root: pathlib.Path) -> LegResult:
    """Lint every reference surface of the repository."""
    report = tools.core.reflint.lint_references(root)
    if report.clean:
        return LegResult('reflint', 'PASS')
    return LegResult(
        'reflint', 'FAIL', f'{len(report.issues)} finding(s): {report.issues[0]}'
    )


def _display_gate_leg(root: pathlib.Path) -> LegResult:
    """Audit the rational and registered irrational decimal displays."""
    display = tools.core.display_extinction.audit_display_extinction(root)
    if display.clean:
        return LegResult('display-gate', 'PASS')
    return LegResult(
        'display-gate',
        'FAIL',
        f'{len(display.offending)} offending display(s),'
        f' {len(display.issues)} issue(s)',
    )


def _wiki_leg(root: pathlib.Path, wiki_root: str) -> LegResult:
    """Check generated navigation and lint one required wiki root.

    The lint reads ``wiki lint --json``: an issue fails the leg, and so does a
    stale wikilink, which the wiki tool reports as a ``link_stale`` note; every
    other note stays advisory.
    """
    # require the wiki root
    name = f'wiki {wiki_root}'
    if not (root / wiki_root).is_dir():
        return LegResult(name, 'FAIL', f'missing required {wiki_root}/ root')
    # check generated navigation, skipping visibly when the tool is missing
    update = _run_binary('wiki', 'update', '--path', wiki_root, '--check', cwd=root)
    if update.returncode == 127:
        return LegResult(name, 'SKIPPED', 'wiki unavailable', unavailable=True)
    if update.returncode:
        return LegResult(name, 'FAIL', f'update: {_tail(update)}')
    # lint authored wiki content: an issue or a stale wikilink fails the leg
    lint = _run_binary('wiki', 'lint', '--path', wiki_root, '--json', cwd=root)
    try:
        report = json.loads(lint.stdout)
        findings = [row['text'] for row in report['issues']]
        findings.extend(
            row['text'] for row in report['notes'] if row['kind'] == 'link_stale'
        )
    except (ValueError, KeyError, TypeError):
        return LegResult(name, 'FAIL', f'lint: {_tail(lint)}')
    if findings:
        return LegResult(name, 'FAIL', f'lint: {_lint_detail(findings)}')
    if lint.returncode:
        return LegResult(name, 'FAIL', f'lint: {_tail(lint)}')
    return LegResult(name, 'PASS')


def _precommit_leg(
    root: pathlib.Path, *, enabled: bool, paths: Optional[set[str]] = None
) -> LegResult:
    """Run pre-commit on every existing working file in bounded batches.

    With ``paths``, only the working files among them are checked.
    """
    # check whether the leg can run
    if not enabled:
        return LegResult('pre-commit', 'SKIPPED', 'disabled by --no-precommit')
    if not (root / '.pre-commit-config.yaml').is_file():
        return LegResult('pre-commit', 'FAIL', 'missing .pre-commit-config.yaml')
    # enumerate authoritative working-file coverage under the configuration's
    # own top-level filters
    try:
        covers = tools.core.files.precommit_coverage(root)
        covered = [
            name
            for name in (
                path.relative_to(root).as_posix()
                for path in tools.core.files.repository_files(root)
            )
            if covers(name) and (paths is None or name in paths)
        ]
    except RuntimeError as e:
        return LegResult('pre-commit', 'FAIL', f'working-file enumeration: {e}')
    except ValueError as e:
        return LegResult('pre-commit', 'FAIL', f'configuration: {e}')

    # run hooks in batches within the argument budget, timing each run, and
    # collect failures
    failures = []
    for batch in _precommit_batches(covered):
        began = time.time_ns()
        result = _run_binary(*_PRECOMMIT_COMMAND, *batch, cwd=root)
        ended = time.time_ns()
        if result.returncode == 127:
            return LegResult(
                'pre-commit', 'SKIPPED', 'pre-commit unavailable', unavailable=True
            )
        if result.returncode:
            failures.append(_precommit_failure(root, result, batch, began, ended))
    if failures:
        return LegResult('pre-commit', 'FAIL', '; '.join(failures))
    return LegResult('pre-commit', 'PASS', f'{len(covered)} file(s)')


def _precommit_batches(names: list[str]) -> list[list[str]]:
    """Split the covered files into pre-commit runs within the argument budget."""
    # every run carries the environment and the command words, then its files
    fixed = sum(
        _argument_bytes(f'{key}={value}') for key, value in os.environ.items()
    ) + sum(_argument_bytes(word) for word in _PRECOMMIT_COMMAND)
    batches: list[list[str]] = []
    size = fixed
    for name in names:
        if batches and size + _argument_bytes(name) <= _PRECOMMIT_ARGUMENT_BYTES:
            batches[-1].append(name)
            size += _argument_bytes(name)
        else:
            batches.append([name])
            size = fixed + _argument_bytes(name)
    return batches


def _argument_bytes(text: str) -> int:
    """Return what one argument or environment entry costs against ARG_MAX."""
    # its bytes, its terminating NUL and its pointer, as pre-commit counts them
    return len(os.fsencode(text)) + 1 + 8


def _precommit_failure(
    root: pathlib.Path,
    result: subprocess.CompletedProcess,
    batch: list[str],
    began: int,
    ended: int,
) -> str:
    """Describe a failed batch by its failed hooks and the files written meanwhile.

    pre-commit reports that a hook modified files when the whole tree's
    ``git diff`` changed while it ran, so another process writing a tracked
    file or changing the index fails whichever hook is running. The hooks see
    only the batch's files: a batch file written during the run is most likely
    a fixing hook's rewrite, and any other file was written by another process.
    """
    # report each failed hook; output naming no hook, such as an error before
    # any hook ran, keeps its tail
    hooks = _failed_hooks(result.stdout)
    parts = [
        f'hook {hook} failed ({"; ".join(notes)})' + (f': {output}' if output else '')
        for hook, notes, output in hooks
    ] or [_tail(result)]
    # name the files written while the batch ran, in and outside the batch
    written = _written_files(root, batch, began, ended)
    members = set(batch)
    rewrites = [name for name in written if name in members]
    others = [name for name in written if name not in members]
    if rewrites:
        parts.append(
            'written in the batch during the run (a fixing hook rewrites in '
            f'place; review and commit): {_file_list(rewrites)}'
        )
    if others:
        parts.append(
            'written outside the batch during the run (another writer; leave '
            f'the tree alone while the gate runs): {_file_list(others)}'
        )
    if not written and any(_HOOK_MODIFIED in notes for _, notes, _ in hooks):
        parts.append(
            'nothing written during the run (another process changed the index '
            'or deleted a file)'
        )
    return '; '.join(parts)


def _failed_hooks(report: str) -> list[tuple[str, list[str], str]]:
    """Return each failed hook's id, notes and bounded output from pre-commit."""
    lines = report.splitlines()
    hooks = []
    for index, line in enumerate(lines):
        # a failed hook's status line is followed by its id, its notes (exit
        # code, modified files) and, after a blank line, its own output
        status = _HOOK_STATUS.search(line)
        if status is None or status['outcome'] != 'Failed':
            continue
        if index + 1 == len(lines) or not lines[index + 1].startswith(_HOOK_ID):
            continue
        body = []
        for line in lines[index + 2 :]:
            if _HOOK_STATUS.search(line):
                break
            body.append(line)
        notes = []
        while body and body[0].startswith('- '):
            notes.append(body.pop(0).removeprefix('- '))
        output = ' '.join(' '.join(body).split())
        if len(output) > _HOOK_OUTPUT_LIMIT:
            output = output[:_HOOK_OUTPUT_LIMIT] + ' ...'
        hooks.append((lines[index + 1].removeprefix(_HOOK_ID), notes, output))
    return hooks


def _written_files(
    root: pathlib.Path,
    batch: list[str],
    began: int,
    ended: int,
) -> list[str]:
    """Return the batch and tracked files whose status changed during a run."""
    # pre-commit's modification check sees the tracked files; the hooks see
    # the batch, untracked files included
    listing = subprocess.run(
        ['git', 'ls-files', '-z'],
        cwd=root,
        capture_output=True,
        text=True,
    )
    names = {*batch, *filter(None, listing.stdout.split('\0'))}
    # every write sets a file's change time, which no writer can set back
    written = []
    for name in sorted(names):
        try:
            changed = (root / name).lstat().st_ctime_ns
        except OSError:
            continue
        if began <= changed <= ended:
            written.append(name)
    return written


def _file_list(names: list[str]) -> str:
    """Name the first written files and count the rest."""
    shown = names[:_WRITTEN_FILE_LIMIT]
    more = len(names) - len(shown)
    return ', '.join(shown) + (f' ... {more} more' if more else '')


def _lean_leg(
    root: pathlib.Path,
    *,
    lean: bool,
    lean_if_changed: bool,
    partial: bool,
    wrapper: tuple[str, ...],
) -> LegResult:
    """Run the opt-in Lean launcher, keeping the validated-tree receipt.

    The launcher owns the build, audit, stamp, and replay checks. The prospective
    ``lean/`` tree is fingerprinted first; when there is none (no Git checkout,
    or Git cannot produce the tree) the launcher simply runs and the detail says
    why. When only ``lean_if_changed`` is requested and the receipt already
    names that tree, the leg skips. Otherwise the launcher runs from ``root``,
    through ``wrapper`` when one is given: the wrapper, a lock wrapper say, runs
    exactly when the launcher does, and one that fails without running it fails
    the leg. The launcher's last line says what it judged: the ``lean/`` tree of
    the index when nothing under ``lean/`` is edited or untracked, two counts
    when something is, and neither outside a checkout; the detail repeats it,
    and a launcher that passes without one of the three fails the leg, as does
    one that names no tree and gives no counts where the leg took a
    fingerprint: it judged no tracked file. The receipt is written only when
    the line names a tree and that tree is the fingerprint taken before the
    launcher ran. Inputs that changed during validation, a wait in the wrapper
    included, fail the leg, since the validated bytes are not the bytes a
    commit would record, and leave no receipt behind.

    With ``partial``, a conditional leg that runs asks the launcher for a
    partial replay: only the modules whose source differs between the
    receipt's tree, which passed in full, and the fingerprint. Such a run is
    for work in progress. Its line says "partial" and names no tree, so it
    leaves no receipt; it leaves a note of its own, under the receipt's rule,
    on which a later leg asked for the partial replay skips, saying that the
    tree was checked in part. A leg not asked for the partial replay neither
    reads nor writes the note. Without a receipt to start from, the launcher
    runs in full, and a leg asked for the partial replay removes its note when
    a tree passes in full.

    No conditional leg skips, on the receipt or on the note, beside a file
    under ``lean/`` outside the build folder that Git does not track, ignored
    ones included: the launcher would count it, so the launcher runs.
    """
    # disclose the opt-in boundary
    name = 'lean build+audit+stamp'
    if not (lean or lean_if_changed):
        return LegResult(
            name=name,
            state='SKIPPED',
            detail=(
                'heavy leg; run with --lean or --lean-if-changed'
                ' (skipped is never certified)'
            ),
        )
    # fingerprint the prospective lean/ tree, runtime content excluded
    before, reason = _fingerprint(root)
    # trust no receipt while a name the launcher refuses is tracked
    conditional = lean_if_changed and not lean
    if conditional:
        refusal = _refused_lean_name(root)
        if refusal is not None:
            return LegResult(name, 'FAIL', refusal)
    # skip on no record beside a file the launcher would count: one that Git
    # does not track under lean/, ignored or not, is compiled by Lake and is in
    # no fingerprint when Git ignores it
    untracked = conditional and bool(
        tools.core.files.untracked_paths(root, 'lean', exclude=_LEAN_RUNTIME)
    )
    # honor a receipt naming exactly this tree
    receipt = _read_receipt(root) if conditional else None
    if before is not None and before == receipt and not untracked:
        return LegResult(
            name=name,
            state='SKIPPED',
            detail=f'unchanged inputs previously validated (receipt {_LEAN_RECEIPT})',
        )
    # a leg asked for the partial replay also skips on its own note, and says
    # that the tree was checked in part
    partial = partial and conditional
    if (
        partial
        and before is not None
        and not untracked
        and before == _read_receipt(root, _LEAN_PARTIAL_NOTE)
    ):
        return LegResult(
            name=name,
            state='SKIPPED',
            detail=(
                'unchanged inputs previously checked in part, no full replay'
                f' (note {_LEAN_PARTIAL_NOTE})'
            ),
        )
    # ask for the partial replay only from a tree that passed in full
    arguments: tuple[str, ...] = ()
    if (
        partial
        and before is not None
        and receipt is not None
        and _LEAN_TREE_ID.fullmatch(receipt)
    ):
        arguments = ('--partial', receipt, before)

    # run the authoritative Lean launcher, through the caller's wrapper if any,
    # from the root, where a wrapper named by a relative path is found
    launcher = root / 'lean' / 'scripts' / 'gate.sh'
    if not launcher.is_file():
        return LegResult(name, 'FAIL', 'missing lean/scripts/gate.sh')
    result = _run_binary(*wrapper, 'bash', 'lean/scripts/gate.sh', *arguments, cwd=root)
    if result.returncode:
        return LegResult(
            name=name,
            state='FAIL',
            detail=_tail(result),
            unavailable=result.returncode == 127,
        )
    checked = 'build, audit, self-test stamp, and kernel replay checked'

    # read from the launcher's last line what it judged
    lines = result.stdout.splitlines()
    verdict = lines[-1] if lines else ''
    on_tree = _LEAN_ON_TREE.fullmatch(verdict)
    not_tracked = _LEAN_NOT_TRACKED.fullmatch(verdict)
    replayed = _LEAN_PARTIAL.fullmatch(verdict) if arguments else None
    if on_tree is not None:
        checked = f'{checked} on tree {on_tree[1]}'
    elif not_tracked is not None:
        checked = f'{checked}, {not_tracked[1]}'
    elif replayed is not None:
        # not a full verdict, and worded so that it cannot be taken for one
        checked = (
            f'build, audit, and self-test stamp checked; kernel replay {replayed[1]}'
        )
    elif verdict != _LEAN_NO_TREE:
        return LegResult(name, 'FAIL', 'the launcher ended without its verdict line')

    # record the validated tree only when there is one and the inputs held still
    if before is None:
        return LegResult(name, 'PASS', f'{checked}; {reason}; no receipt written')
    after, _ = _fingerprint(root)
    if after != before:
        return LegResult(
            name=name,
            state='FAIL',
            detail=(
                'inputs under lean/ changed during validation; rerun the gate'
                ' (no receipt written)'
            ),
        )
    # a partial replay leaves its own note, never the receipt: the launcher
    # takes one only on the tree it was given, which is the fingerprint
    if replayed is not None:
        _write_receipt(root, before, _LEAN_PARTIAL_NOTE)
        return LegResult(
            name=name,
            state='PASS',
            detail=(
                f'{checked}; no receipt written; partial note written'
                f' ({_LEAN_PARTIAL_NOTE})'
            ),
        )
    # the receipt names the tree the launcher said it judged, and no other
    if not_tracked is not None:
        return LegResult(name, 'PASS', f'{checked}; no receipt written')
    if on_tree is None:
        return LegResult(
            name=name,
            state='FAIL',
            detail=(
                'the launcher named no tree and gave no counts in a checkout:'
                ' it judged no tracked file'
            ),
        )
    if on_tree[1] != before:
        return LegResult(
            name=name,
            state='PASS',
            detail=(
                f'{checked}; a commit made now would record tree {before};'
                ' no receipt written'
            ),
        )
    _write_receipt(root, before)
    # a leg asked for the partial replay drops its note once a tree has passed
    # in full: the note is of an earlier tree, and that tree's next check
    # starts from this receipt
    if partial:
        (root / _LEAN_PARTIAL_NOTE).unlink(missing_ok=True)
    return LegResult(name, 'PASS', f'{checked}; receipt written ({_LEAN_RECEIPT})')


def _refused_lean_name(root: pathlib.Path) -> Optional[str]:
    """Return the launcher's refusal of a name tracked under ``lean/``, if it has one.

    The launcher's two rules on names, in its order and its words: only the
    admitted names at the top of ``lean/``, and under it only paths made of
    the plain bytes, no two equal ignoring ASCII case. The leg must not skip
    the launcher on a receipt while either is broken: a receipt committed by
    force lies under a name that is not admitted, whatever folder a disk folds
    it into, and of two names a disk folds together only one file was ever
    validated. Outside a Git checkout nothing is tracked, and ``None`` is
    returned.
    """
    paths = tools.core.files.tracked_paths(root, 'lean')
    # only the admitted names at the top
    for path in paths:
        name = path.split('/')[0]
        if name not in _LEAN_ADMITTED_NAMES:
            return (
                f'Error: lean/{name} is not one of the names the gate admits at'
                ' the top of lean/.'
            )
    # only the plain bytes in a path
    for path in paths:
        if _LEAN_PLAIN_PATH.fullmatch(path) is None:
            return (
                f'Error: lean/{path} has a byte outside A-Z a-z 0-9 . _ / -'
                ' in its name.'
            )
    # no two paths equal ignoring ASCII case, which is all the case left
    folded: dict[str, str] = {}
    for path in paths:
        twin = folded.setdefault(path.lower(), path)
        if twin != path:
            return f'Error: lean/{twin} and lean/{path} differ only in case.'
    return None


def _fingerprint(root: pathlib.Path) -> tuple[Optional[str], str]:
    """Return the prospective ``lean/`` tree id and, when there is none, why.

    Outside a Git checkout the reason is fixed; when Git cannot produce the tree
    inside one (a ``lean/`` holding no trackable content, an index Git refuses
    to read) the reason carries Git's message, so the leg never mislabels a
    checkout as absent.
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


def _read_receipt(root: pathlib.Path, record: str = _LEAN_RECEIPT) -> Optional[str]:
    """Return the tree id that ``record`` names, by default the receipt, else ``None``.

    A missing, unreadable, malformed, or other-version record reads as
    ``None``, so the launcher runs again before its result is trusted.
    """
    # a missing record certifies nothing
    path = root / record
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


def _write_receipt(root: pathlib.Path, tree: str, record: str = _LEAN_RECEIPT) -> None:
    """Record ``tree`` as the ``lean/`` tree that ``record``, by default the receipt, names."""
    # write the record under the ignored Lake cache directory
    path = root / record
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


def _run_binary(
    name: str,
    *arguments: str,
    cwd: pathlib.Path,
) -> subprocess.CompletedProcess:
    """Run a console script venv-first, then on ``PATH``; return 127 if absent."""
    # resolve the binary from the invoking environment first
    if name == 'python':
        binary = sys.executable
    else:
        executable = pathlib.Path(sys.executable)
        binary = shutil.which(name, path=f'{executable.parent}') or shutil.which(name)
    # report missing dependencies without silently skipping their legs
    if binary is None:
        return subprocess.CompletedProcess(
            args=(name, *arguments),
            returncode=127,
            stdout=f'{name} unavailable',
            stderr='',
        )
    return subprocess.run(
        [binary, *arguments],
        cwd=cwd,
        capture_output=True,
        text=True,
    )


def _command_leg(name: str, result: subprocess.CompletedProcess) -> LegResult:
    """Convert one subprocess result to a blocking gate outcome."""
    if result.returncode == 0:
        return LegResult(name, 'PASS')
    return LegResult(
        name=name,
        state='FAIL',
        detail=_tail(result),
        unavailable=result.returncode == 127,
    )


def _lint_detail(findings: list[str], limit: int = 500) -> str:
    """Keep wiki lint's failing findings, issues first, within the summary budget."""
    text = ' '.join('; '.join(findings).split())
    return text[:limit] + (' ...' if len(text) > limit else '')


def _tail(
    result: subprocess.CompletedProcess,
    limit: int = _OUTPUT_TAIL_LIMIT,
) -> str:
    """Return a subprocess's final output characters folded to one line."""
    text = (result.stdout + result.stderr).strip()
    return ' '.join(text[-limit:].split()) or f'exit {result.returncode}'
