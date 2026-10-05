"""Behavior tests for the host reading and the memory reading it is taken from.

The host is the shared stub host: `vm_stat`, `sysctl`, `pgrep` and `ps` read
their readings from control files, and the swap window is zero.
"""

from __future__ import annotations

import pathlib
import re
import subprocess
import time

import pytest

from ._helpers import write_page
from ._ops_host import HIGH_USED_PAGES, USED_PAGES, install_host, run_ops

__all__ = [
    'test_reading_applies_each_memory_threshold_to_the_figure_as_read',
    'test_memory_reading_prints_its_lines_or_values_and_fails_loudly',
    'test_sampler_writes_the_memory_figures_on_each_line',
]

_OPS = pathlib.Path(__file__).resolve().parents[1] / 'campaign' / 'scripts' / 'ops'
_HOST_READING = _OPS / 'host_reading.sh'
_MEMORY_READING = _OPS / 'memory_reading.sh'
_SAMPLE_LEAN_COUNT = _OPS / 'sample_lean_count.sh'

#: the memory lines of the default host, as the helper prints them
_AVAILABLE_LINE = (
    'available: 64 GiB of 128 GiB; used by programs 64 GiB = anonymous 4194304'
    ' - purgeable 0 + wired 0 + compressor 0 pages x 16384 bytes;'
    ' free pages 1000 = 0 GiB'
)
_SWAP = 'total = 2048.00M  used = 0.00M  free = 1024.00M  (encrypted)'
_UNPARSEABLE_LINE = 'FAIL: memory reading unparseable (page size)'
_SWAP_FAIL_LINE = 'FAIL: more than 1024 M of swap in use'

#: the values the helper assigns, in order
_VALUES = [
    'PAGE_SIZE',
    'MEMSIZE',
    'FREE_PAGES',
    'ANON_PAGES',
    'PURGEABLE_PAGES',
    'WIRED_PAGES',
    'COMPRESSOR_PAGES',
    'USED_PAGES',
    'USED_GIB',
    'AVAIL_GIB',
    'FREE_GIB',
    'SWAP',
    'SWAP_USED_M',
    'SWAPOUTS',
]


# ------ fixtures


@pytest.fixture
def host(tmp_path: pathlib.Path) -> dict[str, str]:
    """Install the stub host and take the swap window to zero."""
    env = install_host(tmp_path)
    env['HOST_READING_SWAP_WINDOW'] = '0'
    return env


# ------ the host reading


@pytest.mark.parametrize(
    ('control', 'value', 'exit_code', 'lines'),
    [
        (
            'used_pages',
            USED_PAGES,
            0,
            [
                'available: 64 GiB of 128 GiB (threshold 40 GiB); used by programs'
                ' 64 GiB = anonymous 4194304 - purgeable 0 + wired 0 + compressor 0'
                ' pages x 16384 bytes; free pages 1000 = 0 GiB',
                f'swap: {_SWAP} (used 0.00 M; threshold 1024 M)',
                'swapouts: 0 before, 0 after, over 0 s (threshold: no rise)',
            ],
        ),
        ('used_pages', HIGH_USED_PAGES, 1, ['FAIL: available memory under threshold']),
        ('swap_used', '1024.00M', 0, []),
        (
            'swap_used',
            '1024.50M',
            1,
            [
                'swap: total = 2048.00M  used = 1024.50M  free = 1024.00M  (encrypted)'
                ' (used 1024.50 M; threshold 1024 M)',
                _SWAP_FAIL_LINE,
            ],
        ),
        ('swap_used', '1.50G', 1, [_SWAP_FAIL_LINE]),
        (
            'swapouts',
            '10\n11',
            1,
            [
                'swapouts: 10 before, 11 after, over 0 s (threshold: no rise)',
                'FAIL: pages swapped out during the reading',
            ],
        ),
        ('no_header', '', 1, [_UNPARSEABLE_LINE]),
    ],
    ids=[
        'memory available',
        'memory short',
        'swap at the threshold',
        'swap over by a fraction',
        'swap in G',
        'swapouts rising',
        'reading unparseable',
    ],
)
def test_reading_applies_each_memory_threshold_to_the_figure_as_read(
    tmp_path: pathlib.Path,
    host: dict[str, str],
    control: str,
    value: str,
    exit_code: int,
    lines: list[str],
) -> None:
    """Each threshold is applied to the figure as read; an unparseable reading fails."""
    write_page(tmp_path / 'control' / control, value)
    log = tmp_path / 'host_reading.log'
    result = run_ops(_HOST_READING, host, 'lean', str(log))
    assert result.returncode == exit_code, result.stdout + result.stderr
    printed = result.stdout.splitlines()
    for line in lines:
        assert line in printed, result.stdout
    assert printed[0].startswith('== host reading (lean) ')
    assert printed[-1] == (
        'verdict: host reading passes for lean'
        if exit_code == 0
        else 'verdict: HOST READING FAILS for lean'
    )
    # the log carries the report (the figures, or the unparseable line) and the verdict
    logged = log.read_text().splitlines()
    assert printed[1] in logged
    assert logged[-1] == ('verdict: pass' if exit_code == 0 else 'verdict: FAIL')


# ------ the memory reading


def test_memory_reading_prints_its_lines_or_values_and_fails_loudly(
    tmp_path: pathlib.Path,
    host: dict[str, str],
) -> None:
    """The helper prints three lines or eval-safe values; without the page size it fails."""
    lines = run_ops(_MEMORY_READING, host)
    assert lines.returncode == 0, lines.stdout + lines.stderr
    assert lines.stdout.splitlines() == [
        _AVAILABLE_LINE,
        f'swap: {_SWAP} (used 0.00 M)',
        'swapouts: 0',
    ]
    values = run_ops(_MEMORY_READING, host, '--values')
    assert values.returncode == 0, values.stdout + values.stderr
    assert [line.split('=', 1)[0] for line in values.stdout.splitlines()] == _VALUES
    # the assignments eval back into the figures, the swap line quoted whole
    evaluated = subprocess.run(
        [
            'bash',
            '-c',
            'eval "$1" && echo "$AVAIL_GIB|$FREE_PAGES|$SWAP_USED_M|$SWAPOUTS|$SWAP"',
            '_',
            values.stdout,
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert evaluated.stdout.strip() == f'64|1000|0.00|0|{_SWAP}'
    # a G figure is converted to MiB with its decimals
    write_page(tmp_path / 'control' / 'swap_used', '1.50G')
    assert (
        'SWAP_USED_M=1536.00'
        in run_ops(_MEMORY_READING, host, '--values').stdout.splitlines()
    )
    # without the page-size header both forms print the FAIL line alone and exit 1
    write_page(tmp_path / 'control' / 'no_header', '')
    for arguments in ((), ('--values',)):
        failed = run_ops(_MEMORY_READING, host, *arguments)
        assert failed.returncode == 1, failed.stdout + failed.stderr
        assert failed.stdout == f'{_UNPARSEABLE_LINE}\n'


# ------ the sampler


@pytest.mark.parametrize(
    ('no_header', 'figures'),
    [
        (False, 'free_pages=1000 avail_gib=64 swap_used_m=0.00'),
        (True, 'free_pages=? avail_gib=? swap_used_m=?'),
    ],
    ids=['reading', 'reading unparseable'],
)
def test_sampler_writes_the_memory_figures_on_each_line(
    tmp_path: pathlib.Path,
    host: dict[str, str],
    no_header: bool,
    figures: str,
) -> None:
    """Each sampled line carries the process counts and the memory figures."""
    if no_header:
        write_page(tmp_path / 'control' / 'no_header', '')
    log = tmp_path / 'samples.log'
    marker = write_page(tmp_path / 'marker', '')
    sampler = subprocess.Popen(
        ['bash', str(_SAMPLE_LEAN_COUNT), str(log), str(marker), '1'],
        env=host,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline and not log.exists():
            time.sleep(0.05)
    finally:
        marker.unlink()
    assert sampler.wait(timeout=10) == 0
    lines = log.read_text().splitlines()
    assert lines
    shape = re.compile(rf'\d\d:\d\d:\d\dZ lean=0 lake=0 {re.escape(figures)}')
    assert all(shape.fullmatch(line) for line in lines), lines
