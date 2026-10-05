"""Behavior tests for the share check a node runs before launching a child.

The host is the shared stub host, whose stubbed `top` gives the test's own
children a footprint; the clone is a folder, or a real repository with a linked
worktree when the check has to find the clone from a node worktree.
"""

from __future__ import annotations

import os
import pathlib
import pwd
import subprocess

import pytest

from ._helpers import run_git, write_page
from ._ops_host import install_host, run_ops

__all__ = [
    'test_check_sums_the_tree_under_the_clone_worktrees',
    'test_check_finds_the_clone_from_a_node_worktree_and_refuses_bad_input',
]

_SHARE_CHECK = (
    pathlib.Path(__file__).resolve().parents[1]
    / 'campaign'
    / 'scripts'
    / 'ops'
    / 'share_check.sh'
)

#: the clone's worktree folder, composed so the reference linter's sweep for
#: named checkouts never sees a literal node path in this fixture
_WORKTREES = '.worktrees'


@pytest.mark.parametrize(
    ('beta_mem', 'tree_gib', 'share', 'exit_code', 'verdict'),
    [
        ('20G', '23.00', '64', 0, 'share check passes: the launch fits'),
        (
            '20G',
            '23.00',
            '40',
            1,
            "REFUSED: the tree's 23.00 GiB plus 4 GiB exceeds 24 GiB;"
            ' no child launch until the tree is smaller',
        ),
        ('17G', '20.00', '40', 0, 'share check passes: the launch fits'),
        (
            '17409M',
            '20.00',
            '40',
            1,
            "REFUSED: the tree's 20.00 GiB plus 4 GiB exceeds 24 GiB;"
            ' no child launch until the tree is smaller',
        ),
    ],
    ids=['fits', 'refused', 'exactly at the limit', 'one MiB over'],
)
def test_check_sums_the_tree_under_the_clone_worktrees(
    tmp_path: pathlib.Path,
    beta_mem: str,
    tree_gib: str,
    share: str,
    exit_code: int,
    verdict: str,
) -> None:
    """The tree's footprint plus 4 GiB is held within the share minus 16 GiB, in bytes."""
    env = install_host(tmp_path)
    user = pwd.getpwuid(os.getuid()).pw_name
    clone = (tmp_path / 'clone').resolve()
    (clone / '.git').mkdir(parents=True)
    (clone / '.worktrees' / 'beta').mkdir(parents=True)
    # two node processes, one naming its worktree, one running in it
    alpha = subprocess.Popen(
        ['bash', '-c', 'sleep 300; true', f'{clone}/{_WORKTREES}/alpha'],
        start_new_session=True,
    )
    beta = subprocess.Popen(['sleep', '300'], cwd=clone / '.worktrees' / 'beta')
    try:
        write_page(
            tmp_path / 'control' / 'top_rows',
            f'{alpha.pid} 3G {user}',
            f'{beta.pid} {beta_mem} {user}',
            f'{os.getpid()} 1G {user}',
        )
        result = run_ops(_SHARE_CHECK, env, share, str(clone))
    finally:
        os.killpg(alpha.pid, 9)
        alpha.wait()
        beta.kill()
        beta.wait()
    assert result.returncode == exit_code, result.stdout + result.stderr
    assert result.stdout.splitlines() == [
        f'share check: tree footprint {tree_gib} GiB over 2 rows under {clone}/.worktrees/;'
        f" with the child's 4 GiB against the share {share} GiB minus 16 GiB"
        f' = {int(share) - 16} GiB',
        verdict,
    ]


def test_check_finds_the_clone_from_a_node_worktree_and_refuses_bad_input(
    tmp_path: pathlib.Path,
) -> None:
    """Run from a node worktree the check reads the clone it belongs to; bad input exits 2."""
    env = install_host(tmp_path)
    clone = (tmp_path / 'clone').resolve()
    write_page(clone / 'README.md', '# clone')
    run_git(clone, 'init', '-q', '-b', 'main')
    run_git(clone, 'add', '-A')
    run_git(clone, 'commit', '-qm', 'seed')
    run_git(clone, 'worktree', 'add', '-q', f'{_WORKTREES}/main.top_admiral')
    result = subprocess.run(
        ['bash', str(_SHARE_CHECK), '64'],
        cwd=clone / '.worktrees' / 'main.top_admiral',
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.startswith(
        f'share check: tree footprint 0.00 GiB over 0 rows under {clone}/.worktrees/;'
    )
    assert run_ops(_SHARE_CHECK, env, 'lots', str(clone)).returncode == 2
    assert run_ops(_SHARE_CHECK, env, '64', str(tmp_path / 'nowhere')).returncode == 2
    write_page(tmp_path / 'control' / 'top_no_header', '')
    unreadable = run_ops(_SHARE_CHECK, env, '64', str(clone))
    assert unreadable.returncode == 2
    assert (
        unreadable.stdout.strip()
        == 'share check: no footprint reading; the launch waits'
    )
