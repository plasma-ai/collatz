"""Test enumeration of the current content before staging."""

from __future__ import annotations

import pathlib
import subprocess

from tools.core.files import repository_files


def test_files_follow_unstaged_moves_and_ignore_scratch(tmp_path: pathlib.Path) -> None:
    """Deleted sources disappear, new destinations remain, and scratch is ignored."""
    subprocess.run(['git', 'init', '-q'], cwd=tmp_path, check=True)
    original = tmp_path / 'old.md'
    original.write_text('# Old\n', encoding='utf-8')
    subprocess.run(['git', 'add', 'old.md'], cwd=tmp_path, check=True)
    moved = tmp_path / 'new.md'
    original.rename(moved)
    (tmp_path / '.gitignore').write_text('tmp/\n', encoding='utf-8')
    scratch = tmp_path / 'tmp'
    scratch.mkdir()
    (scratch / 'run.md').write_text('# Runtime\n', encoding='utf-8')
    assert repository_files(tmp_path) == [tmp_path / '.gitignore', moved]
