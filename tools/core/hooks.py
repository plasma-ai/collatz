"""Implements the repo-local git hook installer.

One hook is managed: a ``pre-push`` guard that rejects runtime records
in the tree of each pushed tip and then hands the same ref list to Git
LFS, which uploads the objects behind the PDF pointers being pushed.
``.worktrees/``, ``tmp/``, and ``wiki/tmp/`` are rejected whole; under
``.fractal/`` the guard mirrors Fractal's own law, rejecting the names its
exclude template hides (``fractal/_assets/git/exclude``, in lockstep with
the loop markers in ``fractal/constants.py``) and every estate path
outside its commit pipeline's record allowlist (``fractal/core/commit.py``),
so a tracked node seed and the project's settings file
(``.fractal/.settings.json``, the shared project-wiki folder) may be
published while runtime state may not.
Clean contribution branches and main may be pushed, even when earlier
commits contain runtime records. The installer recognizes its own
marker, replaces Git LFS's own pre-push stub (whose upload the hook
performs itself), and never clobbers any other pre-push hook.
"""

from __future__ import annotations

import pathlib
import stat
import subprocess

from tools.typing import PathLike

__all__ = [
    'install_pre_push',
]

#: marker comment the installer recognizes its own hook by
_MARKER = '# collatz publication guard: pushed tips contain no runtime records'

#: the command Git LFS's own pre-push hook runs; the generated hook runs it
#: after the guard, so that stub is replaced rather than refused
_LFS_PRE_PUSH = 'git lfs pre-push "$@"'

#: inspect pushed trees, not the checkout or the history being transferred;
#: the ref list on stdin feeds the guard first and Git LFS second
_PRE_PUSH_HOOK = (
    f"""#!/bin/sh
{_MARKER}
"""
    + r"""# Return success when a pushed tree path is a runtime record: a private
# prefix, a name Fractal's exclude template hides under .fractal/, or
# estate content outside Fractal's commit pipeline record allowlist.
runtime_record() {
    case "$1" in
        .worktrees|.worktrees/*|tmp|tmp/*|wiki/tmp|wiki/tmp/*) return 0 ;;
        .fractal/*) ;;
        *) return 1 ;;
    esac
    # fractal/_assets/git/exclude, mirroring fractal/constants.py: the
    # database and its sidecars, loop markers and process handles, the
    # config write lock, logs, agent stderr, and write-atomic temps ...
    case "${1##*/}" in
        .db|.db-*|registry.db|registry.db-*) return 0 ;;
        .status|.paused|.pause_abort|.headless|.pgid|.step_pgid|.pgid.lock) return 0 ;;
        .socket|.session|config.json.lock|headless.log|setup.log) return 0 ;;
        claude.err|codex.err|grok.err|opencode.err|omp.err|.*-*.tmp) return 0 ;;
    esac
    # ... and its directories (with the commit pipeline's stage excludes):
    # scratch, agent config, engine-materialized system skills, the wiki
    # tool's cache, editor state, bytecode, and virtualenvs
    case "/$1/" in
        */tmp/*|*/.agents/*|*/.claude/*|*/.codex/*|*/.grok/*) return 0 ;;
        */.opencode/*|*/.omp/*|*/skills/.system/*|*/.wiki/cache/*) return 0 ;;
        */.obsidian/*|*/__pycache__/*|*/.venv/*) return 0 ;;
    esac
    # the project's settings file (the shared project-wiki folder, read
    # once at init) is the one tracked record directly under .fractal/;
    # fractal/core/commit.py record allowlist: an estate .fractal/<branch>/
    # holds NODE.md, config.json and _template.toml at its root and text
    # records under memory/, plans/, scripts/, skills/ and steps/, where
    # .wiki/ and .gitkeep are the only dot-named entries
    case "$1" in
        .fractal/.settings.json) return 1 ;;
        .fractal/*/*) ;;
        *) return 0 ;;
    esac
    inside=${1#.fractal/*/}
    case "$inside" in
        NODE.md|config.json|_template.toml) return 1 ;;
        memory/*|plans/*|scripts/*|skills/*|steps/*) ;;
        *) return 0 ;;
    esac
    rest=${inside#*/}
    while [ "$rest" != "${rest#*/}" ]
    do
        case "${rest%%/*}" in
            .wiki) ;;
            .*) return 0 ;;
        esac
        rest=${rest#*/}
    done
    case "$rest" in
        .gitkeep) return 1 ;;
        .*) return 0 ;;
        *.csv|*.json|*.md|*.sh|*.toml|*.tsv|*.txt|*.yaml|*.yml) return 1 ;;
    esac
    return 0
}
refs=$(cat)
printf '%s\n' "$refs" | while read -r local_ref local_oid remote_ref remote_oid
do
    [ -n "$local_ref" ] || continue
    # A deletion has an all-zero local object id (SHA-1 or SHA-256).
    case "$local_oid" in
        *[!0]*) ;;
        *) continue ;;
    esac
    if ! paths=$(git ls-tree -r --name-only "$local_oid" -- \
        .fractal .worktrees tmp wiki/tmp)
    then
        echo "pre-push hook: cannot inspect pushed tip $local_ref" >&2
        exit 1
    fi
    records=$(printf '%s\n' "$paths" | while IFS= read -r path
    do
        if runtime_record "$path"; then printf '%s\n' "$path"; fi
    done)
    if [ -n "$records" ]; then
        echo "pre-push hook: runtime records in pushed tip $local_ref:" >&2
        printf '%s\n' "$records" >&2
        echo "Keep run records local; publish a clean contribution tree." >&2
        exit 1
    fi
done || exit 1
# PDFs are stored in Git LFS; upload the objects behind the pushed pointers.
command -v git-lfs >/dev/null 2>&1 || {
    echo "pre-push hook: git-lfs is not installed; PDFs are stored in Git LFS" >&2
    exit 2
}
printf '%s\n' "$refs" | exec git lfs pre-push "$@"
"""
)


def install_pre_push(root: PathLike) -> tuple[pathlib.Path, bool]:
    """Install the pre-push backstop into ``root``'s common ``hooks``.

    Resolves the repository's common git directory (in a linked
    worktree ``.git`` is a file pointing at it, and hooks run from the
    shared directory), writes the hook executable, and returns the
    hook's resolved path with whether anything changed (``False`` when
    the installed hook is already current). Git LFS's own pre-push stub
    is replaced, since the generated hook runs ``git lfs pre-push``
    itself; any other pre-push hook without the installer's marker
    comment is never overwritten.

    Raises:
        NotADirectoryError: If ``root`` is not a git repository root.
        ValueError: If a pre-push hook that is neither the installer's
            nor Git LFS's stub is installed.

    """
    # locate the common git directory (shared by every linked worktree)
    root = pathlib.Path(root).expanduser().resolve()
    git_dir = root / '.git'
    if not git_dir.exists():
        raise NotADirectoryError(f'No git directory at: {git_dir}')
    result = subprocess.run(
        ['git', 'rev-parse', '--git-common-dir'],
        cwd=root,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise NotADirectoryError(f'No git directory at: {git_dir}')
    # the common dir prints relative to the cwd for the primary layout
    git_dir = (root / result.stdout.strip()).resolve()
    # refuse to clobber a hook this installer did not write, except Git
    # LFS's own stub, whose upload the generated hook performs itself
    hook = git_dir / 'hooks' / 'pre-push'
    if hook.is_file():
        content = hook.read_text(encoding='utf-8')
        if _MARKER not in content and not _is_lfs_stub(content):
            raise ValueError(
                f'Unrecognized pre-push hook at: {hook} (refusing to overwrite)'
            )
        # an identical executable hook is already current
        if content == _PRE_PUSH_HOOK and hook.stat().st_mode & stat.S_IXUSR:
            return hook, False
    # write the hook and mark it executable
    hook.parent.mkdir(exist_ok=True)
    hook.write_text(_PRE_PUSH_HOOK, encoding='utf-8')
    hook.chmod(hook.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    return hook, True


# ------ helper functions


def _is_lfs_stub(content: str) -> bool:
    """Return whether ``content`` is Git LFS's own pre-push hook.

    ``git lfs install``, and a clone made with the LFS filters set,
    write a stub that guards for the ``git-lfs`` binary and runs
    ``git lfs pre-push "$@"``; older releases wrote it without the
    guard. Every non-blank line must be the shebang, a comment, that
    guard, or that command, and the command must be present, so a hook
    doing anything else is never mistaken for the stub.
    """
    # classify every non-blank line; an unrecognized one is not the stub
    seen = False
    for line in content.splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        if line == _LFS_PRE_PUSH:
            seen = True
        elif not (
            line.startswith('command -v git-lfs ') and line.endswith('exit 2; }')
        ):
            return False
    return seen
