"""Enumerate the current repository content without requiring staging."""

from __future__ import annotations

import os
import pathlib
import subprocess

__all__ = ['repository_files']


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
