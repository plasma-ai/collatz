"""Read the current repository content without requiring staging.

File enumeration and prospective tree ids, both read from the working
tree as a commit made now would see it.
"""

from __future__ import annotations

import os
import pathlib
import shutil
import subprocess
import tempfile
from typing import Optional

__all__ = [
    'repository_files',
    'prospective_tree',
]


def repository_files(root: pathlib.Path) -> list[pathlib.Path]:
    """Return existing tracked and non-ignored untracked files under ``root``.

    Git supplies the ignore policy, so renamed destinations are checked before
    staging and ignored scratch does not enter a gate. Outside a Git checkout,
    walk ordinary source directories while omitting common runtime locations.
    """
    listing = subprocess.run(
        ['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z'],
        cwd=root,
        capture_output=True,
        text=True,
    )
    if listing.returncode == 0:
        return sorted(
            path
            for name in set(filter(None, listing.stdout.split('\0')))
            if (path := root / name).is_file()
        )
    result = []
    excluded = {'node_modules', 'tmp', '__pycache__', 'venv', 'env'}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(
            name
            for name in dirnames
            if not name.startswith('.') and name not in excluded
        )
        result.extend(pathlib.Path(dirpath) / name for name in sorted(filenames))
    return sorted(result)


def prospective_tree(
    root: pathlib.Path,
    prefix: str,
    *,
    exclude: tuple[str, ...] = (),
) -> Optional[str]:
    """Return the tree id a commit made now would record for ``prefix``.

    The paths such a commit would include under ``prefix`` -- the
    tracked ones plus the untracked ones the ignore rules admit, with
    the ``exclude`` pathspecs (runtime content) left out -- are staged
    into a scratch copy of the checkout's index, so additions,
    modifications, deletions, renames, and tracked files that match
    ignore rules are all captured; excluded entries the real index
    carries are dropped from the copy before its ``prefix`` subtree is
    written. The copy's ``assume-unchanged`` and ``skip-worktree`` marks
    are cleared first, so an entry the checkout tells Git not to inspect
    is still hashed from its working bytes. The real index is never
    touched, and excluded content is never hashed. Returns ``None``
    outside a Git checkout.

    Raises:
        RuntimeError: If Git cannot produce the tree inside a checkout,
            for instance when ``prefix`` holds no trackable content;
            the message carries Git's own reason.

    """
    # normalize the prefix
    prefix = prefix.rstrip('/')
    # locate the checkout's index (a linked worktree keeps its own)
    located = _git('rev-parse', '--git-path', 'index', cwd=root, check=False)
    if located.returncode != 0:
        return None
    index = (root / located.stdout.strip()).resolve()
    # stage the prefix into a scratch copy of the index, never the real one
    with tempfile.TemporaryDirectory(prefix='index_') as tmp:
        scratch = pathlib.Path(tmp) / 'index'
        if index.is_file():
            shutil.copyfile(index, scratch)
        env = {**os.environ, 'GIT_INDEX_FILE': f'{scratch}'}
        # list the paths a commit would include, excluded content left out
        # NOTE: `git add -A` cannot make this exclusion -- it exits 1 on an
        #   exclusion pathspec naming an ignored directory, and without one
        #   it hashes every excluded file into the object database as soon
        #   as the ignore rules go missing
        excluded = [f':(exclude){path}' for path in exclude]
        # clear the marks that make update-index trust the copied entry over
        # the working file (one mark per invocation: update-index applies
        # the first mark option it sees and returns)
        tracked = _git(
            'ls-files', '-z', '--cached', '--', prefix, *excluded, cwd=root, env=env
        )
        for mark in ('--no-assume-unchanged', '--no-skip-worktree'):
            if tracked.stdout:
                _git(
                    'update-index',
                    mark,
                    '-z',
                    '--stdin',
                    cwd=root,
                    env=env,
                    input=tracked.stdout,
                )
        listed = _git(
            'ls-files',
            '-z',
            '--cached',
            '--others',
            '--exclude-standard',
            '--',
            prefix,
            *excluded,
            cwd=root,
            env=env,
        )
        # stage exactly those paths into the copy (a missing one is a removal)
        if listed.stdout:
            _git(
                'update-index',
                '--add',
                '--remove',
                '-z',
                '--stdin',
                cwd=root,
                env=env,
                input=listed.stdout,
            )
        # drop the excluded entries the real index carried over
        if exclude:
            _git(
                'rm',
                '-r',
                '--cached',
                '--quiet',
                '--ignore-unmatch',
                '--force',
                '--',
                *exclude,
                cwd=root,
                env=env,
            )
        # write the prefix's subtree and return its id
        written = _git('write-tree', f'--prefix={prefix}/', cwd=root, env=env)
        return written.stdout.strip()


# ------ helper functions


def _git(
    *args: str,
    cwd: pathlib.Path,
    env: Optional[dict[str, str]] = None,
    input: Optional[str] = None,
    check: bool = True,
) -> subprocess.CompletedProcess:
    """Run ``git`` with ``args`` in ``cwd``, capturing output for the caller to read.

    Raises:
        RuntimeError: If ``check`` and ``git`` exits nonzero; the message
            is Git's stderr folded to one line.

    """
    result = subprocess.run(
        ['git', *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        env=env,
        input=input,
    )
    # surface a failure with git's own reason, on one line
    if check and result.returncode != 0:
        reason = ' '.join(result.stderr.split())
        raise RuntimeError(reason or f'git {args[0]} exited {result.returncode}')
    return result
