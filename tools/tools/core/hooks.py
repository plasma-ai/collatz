"""Implements the repo-local git hook installer.

One hook is managed: a ``pre-push`` backstop that refuses every push,
per ``helm/orders.md`` standing order 1 (no node or operator ever
pushes this repo). The installer recognizes its own hook by its marker
comment and never clobbers a pre-push hook it did not write.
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
_MARKER = '# standing order 1 backstop: no node or operator ever pushes this repo'

#: the managed pre-push hook, refusing every push
_PRE_PUSH_HOOK = f"""#!/bin/sh
{_MARKER}
echo "pre-push hook: pushes are refused on this clone (helm/orders.md standing order 1)" >&2
exit 1
"""


def install_pre_push(root: PathLike) -> bool:
    """Install the pre-push backstop into ``root``'s common ``hooks``.

    Resolves the repository's common git directory (in a linked
    worktree ``.git`` is a file pointing at it, and hooks run from the
    shared directory), writes the hook executable, and returns whether
    anything changed (``False`` when the installed hook is already
    current). A pre-push hook without the installer's marker comment
    is never overwritten.

    Raises:
        NotADirectoryError: If ``root`` is not a git repository root.
        ValueError: If a foreign pre-push hook is installed.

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
    # refuse to clobber a hook this installer did not write
    hook = git_dir / 'hooks' / 'pre-push'
    if hook.is_file():
        content = hook.read_text(encoding='utf-8')
        if _MARKER not in content:
            raise ValueError(
                f'Unrecognized pre-push hook at: {hook} (refusing to overwrite)'
            )
        # an identical executable hook is already current
        if content == _PRE_PUSH_HOOK and hook.stat().st_mode & stat.S_IXUSR:
            return False
    # write the hook and mark it executable
    hook.parent.mkdir(exist_ok=True)
    hook.write_text(_PRE_PUSH_HOOK, encoding='utf-8')
    hook.chmod(hook.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    return True
