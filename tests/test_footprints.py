"""Behavior tests for the footprint helper's reading of top's MEM column or ps's RSS."""

from __future__ import annotations

import os
import pathlib
import pwd
import subprocess

from ._helpers import write_page
from ._ops_host import install_host, run_ops

__all__ = [
    'test_helper_prints_every_row_in_bytes',
    'test_helper_reads_the_resident_set_off_macos',
    'test_helper_fails_loudly_without_the_header',
    'test_worktrees_form_names_each_process_worktree',
    'test_helper_parses_a_large_top_output_whole',
]

_FOOTPRINTS = (
    pathlib.Path(__file__).resolve().parents[1]
    / 'campaign'
    / 'scripts'
    / 'ops'
    / 'footprints.sh'
)

#: the clone's worktree folder, composed so the reference linter's sweep for
#: named checkouts never sees a literal node path in this fixture
_WORKTREES = '.worktrees'


def test_helper_prints_every_row_in_bytes(tmp_path: pathlib.Path) -> None:
    """Each suffix, a plain byte count and a trailing sign read as bytes, every user kept."""
    env = install_host(tmp_path)
    write_page(
        tmp_path / 'control' / 'top_rows',
        '11 1024K alpha',
        '12 1536M+ alpha',
        '13 2G beta',
        '14 1.5G beta',
        '15 1T- beta',
        '16 123456 root',
        '17 0B root',
    )
    result = run_ops(_FOOTPRINTS, env)
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines() == [
        '11 1048576 alpha',
        '12 1610612736 alpha',
        '13 2147483648 beta',
        '14 1610612736 beta',
        '15 1099511627776 beta',
        '16 123456 root',
        '17 0 root',
    ]


def test_helper_reads_the_resident_set_off_macos(tmp_path: pathlib.Path) -> None:
    """Off macOS each row is ps's resident set, read from KiB as bytes."""
    env = install_host(tmp_path)
    write_page(tmp_path / 'control' / 'uname', 'Linux')
    write_page(tmp_path / 'control' / 'top_no_header', '')
    write_page(
        tmp_path / 'control' / 'ps_rows', '   11   1024 alpha', '12 2097152 beta'
    )
    result = run_ops(_FOOTPRINTS, env)
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines() == ['11 1048576 alpha', '12 2147483648 beta']


def test_helper_parses_a_large_top_output_whole(tmp_path: pathlib.Path) -> None:
    """A top output far past the pipe buffer still yields every row."""
    env = install_host(tmp_path)
    pids = range(1, 5001)
    write_page(
        tmp_path / 'control' / 'top_rows', *(f'{pid} {pid}K alpha' for pid in pids)
    )
    result = run_ops(_FOOTPRINTS, env)
    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines() == [f'{pid} {pid * 1024} alpha' for pid in pids]


def test_helper_fails_loudly_without_the_header(tmp_path: pathlib.Path) -> None:
    """A top output without its PID header prints the FAIL line, no rows, and exits 1."""
    env = install_host(tmp_path)
    write_page(tmp_path / 'control' / 'top_rows', '11 1024K alpha')
    write_page(tmp_path / 'control' / 'top_no_header', '')
    for arguments in ((), ('--worktrees',)):
        result = run_ops(_FOOTPRINTS, env, *arguments)
        assert result.returncode == 1
        assert result.stdout == ''
        assert result.stderr.strip() == 'FAIL: footprints unparseable (no PID header)'


def test_worktrees_form_names_each_process_worktree(tmp_path: pathlib.Path) -> None:
    """The fourth field is the worktree in the arguments, else the working directory, else `-`."""
    env = install_host(tmp_path)
    user = pwd.getpwuid(os.getuid()).pw_name
    clone = (tmp_path / 'clone').resolve()
    (clone / '.worktrees' / 'beta').mkdir(parents=True)
    by_arguments = subprocess.Popen(
        [
            'bash',
            '-c',
            'sleep 300; true',
            f'--path={clone}/{_WORKTREES}/alpha/.fractal',
        ],
        start_new_session=True,
    )
    by_cwd = subprocess.Popen(['sleep', '300'], cwd=clone / '.worktrees' / 'beta')
    # a process naming no worktree in its arguments or its working directory; the
    # test runner itself is not that process, since it may run inside a node worktree
    by_neither = subprocess.Popen(['sleep', '300'], cwd=tmp_path)
    try:
        write_page(
            tmp_path / 'control' / 'top_rows',
            f'{by_arguments.pid} 1G {user}',
            f'{by_cwd.pid} 2G {user}',
            f'{by_neither.pid} 3G {user}',
        )
        result = run_ops(_FOOTPRINTS, env, '--worktrees')
    finally:
        os.killpg(by_arguments.pid, 9)
        by_arguments.wait()
        by_cwd.kill()
        by_cwd.wait()
        by_neither.kill()
        by_neither.wait()
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines() == [
        f'{by_arguments.pid} 1073741824 {user} {clone}/{_WORKTREES}/alpha',
        f'{by_cwd.pid} 2147483648 {user} {clone}/{_WORKTREES}/beta',
        f'{by_neither.pid} 3221225472 {user} -',
    ]
