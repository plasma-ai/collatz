"""Behavior tests for the runaway guard.

The host is the shared stub host, whose stubbed `top` reports the rows of a
control file, so the test names real child processes at invented footprints;
`ps` and the signals are real.
"""

from __future__ import annotations

import os
import pathlib
import pwd
import re
import signal
import subprocess

import pytest

from ._helpers import write_page
from ._ops_host import install_host, wait_until

__all__ = [
    'test_guard_ends_over_limit_processes_of_this_user_and_logs_each',
    'test_second_guard_exits_3_and_leaves_the_stop_file',
    'test_guard_replaces_a_stale_lock_left_by_a_killed_guard',
    'test_guard_logs_a_blind_poll',
]

_RUNAWAY_GUARD = (
    pathlib.Path(__file__).resolve().parents[1]
    / 'campaign'
    / 'scripts'
    / 'ops'
    / 'runaway_guard.sh'
)

#: the `date -u` stamp that opens every log line
_STAMP = r'\w{3} \w{3} +\d+ \d\d:\d\d:\d\d UTC \d{4}'


def _guard(
    log: pathlib.Path, stop: pathlib.Path, interval: str, env: dict[str, str]
) -> subprocess.Popen:
    """Start a guard on ``log`` and ``stop`` in the background."""
    return subprocess.Popen(
        ['bash', str(_RUNAWAY_GUARD), str(log), str(stop), interval],
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def test_guard_ends_over_limit_processes_of_this_user_and_logs_each(
    tmp_path: pathlib.Path,
) -> None:
    """TERM, then KILL, for this user's processes over the limit; the rest are left alone."""
    env = install_host(tmp_path)
    user = pwd.getpwuid(os.getuid()).pw_name
    env['USER'] = user
    env['RUNAWAY_GUARD_KILL_WAIT'] = '1'
    env['RUNAWAY_GUARD_EXEMPT'] = 'sleep 7200'
    # three children: one that dies on TERM, one that ignores it, one exempt
    plain = subprocess.Popen(['sleep', '300'])
    stubborn = subprocess.Popen(['bash', '-c', 'trap "" TERM; exec sleep 400'])
    exempt = subprocess.Popen(['sleep', '7200'])
    log = tmp_path / 'ledger' / 'runaway_guard.log'
    stop = write_page(tmp_path / 'ledger' / 'STOP', '')
    try:
        write_page(
            tmp_path / 'control' / 'top_rows',
            f'{plain.pid} 40G {user}',
            f'{stubborn.pid} 48G {user}',
            f'{exempt.pid} 50G {user}',
            f'{os.getpid()} 1024M {user}',
            '1 64G root',
        )
        guard = _guard(log, stop, '1', env)
        try:
            assert wait_until(
                lambda: plain.poll() is not None and stubborn.poll() is not None
            ), log.read_text() if log.exists() else 'no log'
        finally:
            write_page(stop, '')
            assert guard.wait(timeout=20) == 0
    finally:
        for child in (plain, stubborn, exempt):
            if child.poll() is None:
                child.kill()
                child.wait()
    assert plain.returncode == -15
    assert stubborn.returncode == -9
    assert exempt.returncode == -9  # alive until the test killed it
    lines = log.read_text().splitlines()
    assert re.fullmatch(f'{_STAMP} a stale stop file was removed first', lines[0])
    assert re.fullmatch(
        f'{_STAMP} guard started: limit 32 GiB, interval 1 s, kill wait 1 s,'
        " exempt 'sleep 7200'",
        lines[1],
    )
    for pid, footprint, command in (
        (plain.pid, '40.00', 'sleep 300'),
        (stubborn.pid, '48.00', 'sleep 400'),
    ):
        assert any(
            re.fullmatch(
                f'{_STAMP} TERM pid {pid} footprint {footprint} GiB \\(limit 32 GiB\\)'
                f' command: {command}',
                line,
            )
            for line in lines
        ), lines
    assert any(
        re.fullmatch(
            f'{_STAMP} KILL pid {stubborn.pid} still alive 1 s after TERM', line
        )
        for line in lines
    ), lines
    assert re.fullmatch(
        f'{_STAMP} guard stopped: stop file {re.escape(str(stop))} present', lines[-1]
    )
    # the exempt child, the test's own process and another user's row are left alone
    for untouched in (f'pid {exempt.pid} ', f'pid {os.getpid()} ', 'pid 1 '):
        assert not any(untouched in line for line in lines), lines
    assert not pathlib.Path(f'{log}.lock').exists()


def test_second_guard_exits_3_and_leaves_the_stop_file(tmp_path: pathlib.Path) -> None:
    """While a guard holds the lock a second start exits 3 and removes nothing."""
    env = install_host(tmp_path)
    user = pwd.getpwuid(os.getuid()).pw_name
    env['USER'] = user
    write_page(tmp_path / 'control' / 'top_rows', f'{os.getpid()} 1G {user}')
    log = tmp_path / 'ledger' / 'runaway_guard.log'
    stop = tmp_path / 'ledger' / 'STOP'
    first = _guard(log, stop, '5', env)
    try:
        assert wait_until(lambda: log.exists() and 'guard started' in log.read_text())
        # the stop request is made, and a second guard starts before the first sees it
        write_page(stop, '')
        second = subprocess.run(
            ['bash', str(_RUNAWAY_GUARD), str(log), str(stop), '1'],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        assert second.returncode == 3, second.stdout + second.stderr
        assert second.stderr.strip() == (
            f'runaway guard: another guard holds {log}.lock (pid {first.pid}); not started'
        )
        assert stop.exists()
    finally:
        write_page(stop, '')
        assert first.wait(timeout=20) == 0
    lines = log.read_text().splitlines()
    assert sum('guard started' in line for line in lines) == 1
    assert not any('stale stop file' in line for line in lines)
    assert lines[-1].endswith(f'guard stopped: stop file {stop} present')
    assert not pathlib.Path(f'{log}.lock').exists()


def test_guard_replaces_a_stale_lock_left_by_a_killed_guard(
    tmp_path: pathlib.Path,
) -> None:
    """A lock whose pid is dead is replaced and logged; the new guard runs."""
    env = install_host(tmp_path)
    user = pwd.getpwuid(os.getuid()).pw_name
    env['USER'] = user
    write_page(tmp_path / 'control' / 'top_rows', f'{os.getpid()} 1G {user}')
    log = tmp_path / 'ledger' / 'runaway_guard.log'
    stop = tmp_path / 'ledger' / 'STOP'
    lock = pathlib.Path(f'{log}.lock')
    killed = _guard(log, stop, '5', env)
    assert wait_until(lambda: log.exists() and 'guard started' in log.read_text())
    os.kill(killed.pid, signal.SIGKILL)
    killed.wait()
    assert lock.is_dir()  # the trap never ran
    replacement = _guard(log, stop, '1', env)
    try:
        assert wait_until(lambda: log.read_text().count('guard started') == 2), (
            log.read_text()
        )
        assert (lock / 'pid').read_text().strip() == str(replacement.pid)
    finally:
        write_page(stop, '')
        assert replacement.wait(timeout=20) == 0
    lines = log.read_text().splitlines()
    assert any(
        re.fullmatch(f'{_STAMP} stale lock from pid {killed.pid} replaced', line)
        for line in lines
    ), lines
    assert lines[-1].endswith(f'guard stopped: stop file {stop} present')
    assert not lock.exists()


@pytest.mark.parametrize(
    ('control', 'line'),
    [
        (
            'top_no_header',
            'blind poll: footprints.sh failed: FAIL: footprints unparseable (no PID header)',
        ),
        (None, 'blind poll: footprints.sh returned no rows'),
    ],
    ids=['top unparseable', 'no rows'],
)
def test_guard_logs_a_blind_poll(
    tmp_path: pathlib.Path, control: str | None, line: str
) -> None:
    """A failed or empty footprint reading is written down and the guard keeps polling."""
    env = install_host(tmp_path)
    if control:
        write_page(tmp_path / 'control' / control, '')
    log = tmp_path / 'ledger' / 'runaway_guard.log'
    stop = tmp_path / 'ledger' / 'STOP'
    guard = _guard(log, stop, '1', env)
    try:
        assert wait_until(lambda: log.exists() and line in log.read_text())
    finally:
        write_page(stop, '')
        assert guard.wait(timeout=20) == 0
    entries = log.read_text().splitlines()
    assert any(re.fullmatch(f'{_STAMP} {re.escape(line)}', entry) for entry in entries)
