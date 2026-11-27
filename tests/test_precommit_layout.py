"""Behavior test for the pre-commit hook that keeps files inside the top-level layout."""

from __future__ import annotations

import pathlib
import re
import subprocess

import yaml

from tools.core.files import precommit_coverage

__all__ = ['test_only_the_repository_layout_passes_the_layout_hook']

_ROOT = pathlib.Path(__file__).resolve().parents[1]
_CONFIG = _ROOT / '.pre-commit-config.yaml'


def test_only_the_repository_layout_passes_the_layout_hook() -> None:
    """Every tracked path passes the layout hook; a node's records and hook scripts fail it.

    A node's records written at the worktree root fail, and so do its hook
    scripts written into the root ``scripts/`` instead of its own node folder.
    """
    # pre-commit hands a path to a hook when the configuration's top-level
    # filters cover it and the hook's own exclude leaves it, and the fail hook
    # rejects every path
    config = yaml.safe_load(_CONFIG.read_text(encoding='utf-8'))
    hook = next(
        hook
        for repo in config['repos']
        for hook in repo['hooks']
        if hook['id'] == 'reject-paths-outside-the-layout'
    )
    assert hook['language'] == 'fail'
    covers = precommit_coverage(_ROOT)
    allowed = re.compile(hook['exclude']).search

    def rejected(path: str) -> bool:
        return covers(path) and not allowed(path)

    tracked = subprocess.run(
        ['git', 'ls-files', '-z'],
        cwd=_ROOT,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.split('\0')
    assert [path for path in filter(None, tracked) if rejected(path)] == []
    hooks = ('intake', 'lint', 'setup', 'test', 'validate')
    strays = [
        'memory/frontier.md',
        'plans/grading.md',
        'frontier.md',
        *(f'scripts/{name}.sh' for name in hooks),
    ]
    for stray in strays:
        assert rejected(stray), stray
    # the root scripts' own tools pass
    assert not rejected('scripts/notes.py')
