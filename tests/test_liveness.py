"""Behavior tests for the liveness block's memory lines and the loop's baseline.

The host is the shared stub host with a stubbed `fractal` reporting an ended
root, so a loop run writes its start marker, one block and its end line, and a
stubbed `top` naming the test's own children; the classifier and the node
attribution read the real process table.
"""

from __future__ import annotations

import os
import pathlib
import pwd
import re
import subprocess

from ._helpers import write_page
from ._ops_host import install_host, run_ops

__all__ = [
    'test_blocks_carry_the_memory_lines_the_swapouts_rise_and_the_node_footprints'
]

_OPS = pathlib.Path(__file__).resolve().parents[1] / 'campaign' / 'scripts' / 'ops'
_LIVENESS = _OPS / 'liveness.sh'
_LIVENESS_LOOP = _OPS / 'liveness_loop.sh'

#: an ended root with no descendants, no cost rows and an empty inbox
_FRACTAL = """\
#!/bin/bash
case "$1 $2" in
    "node status") echo 'completed' ;;
    "node list" | "radio messages") echo '[]' ;;
esac
"""

#: the memory lines of a block on the default host, under their heading
_HEADING = (
    '$ memory reading (observation only; the launch thresholds are not applied here)'
)
_AVAILABLE_LINE = (
    'available: 64 GiB of 128 GiB; used by programs 64 GiB = anonymous 4194304'
    ' - purgeable 0 + wired 0 + compressor 0 pages x 16384 bytes;'
    ' free pages 1000 = 0 GiB'
)
_SWAP_LINE = (
    'swap: total = 2048.00M  used = 0.00M  free = 1024.00M  (encrypted) (used 0.00 M)'
)
_PROCESSES_LINE = 'processes (ps -e | wc -l): 4'

#: the node memory lines: one per node, the largest footprint first (the child's
#: process ran in its worktree; the root's loop named its worktree in its
#: arguments), then the tree total
_NODE_LINES = [
    'node main.top_admiral.child: 3.00 GiB footprint over 1 rows',
    'node main.top_admiral: 2.00 GiB footprint over 1 rows',
    'tree total under the worktree prefix: 5.00 GiB footprint over 2 rows',
]

#: a block starts with its own stamp line; the loop's start marker is not a block
_BLOCK_START = re.compile(r'^==== liveness (?!loop start)', re.M)


def test_blocks_carry_the_memory_lines_the_swapouts_rise_and_the_node_footprints(
    tmp_path: pathlib.Path,
) -> None:
    """Two loop runs each start a swap-out baseline; every block prints the node footprints."""
    env = install_host(tmp_path, fractal=_FRACTAL)
    user = pwd.getpwuid(os.getuid()).pw_name
    clone = (tmp_path / 'clone').resolve()
    worktrees = clone / '.worktrees'
    (worktrees / 'main.top_admiral.child').mkdir(parents=True)
    log = tmp_path / 'liveness.log'
    loop = subprocess.Popen(
        [
            'bash',
            '-c',
            'sleep 300; true',
            f'node _loop --path={worktrees}/main.top_admiral',
        ],
        start_new_session=True,
    )
    child = subprocess.Popen(['sleep', '300'], cwd=worktrees / 'main.top_admiral.child')
    # a process outside every worktree; the test runner itself is not that process,
    # since it may run inside a node worktree
    outside = subprocess.Popen(['sleep', '300'], cwd=tmp_path)
    try:
        write_page(
            tmp_path / 'control' / 'top_rows',
            f'{loop.pid} 2048M {user}',
            f'{child.pid} 3G {user}',
            f'{outside.pid} 1G {user}',
        )
        # two loop runs of one block each (the root has ended), then a block by hand
        # inside the second run: 0 then 4,148 then 5,000 pages swapped out
        for swapouts, script in (
            ('0', _LIVENESS_LOOP),
            ('4148', _LIVENESS_LOOP),
            ('5000', _LIVENESS),
        ):
            write_page(tmp_path / 'control' / 'swapouts', swapouts)
            result = run_ops(script, env, 'main.top_admiral', str(clone), str(log))
            assert result.returncode == 0, result.stdout + result.stderr
    finally:
        os.killpg(loop.pid, 9)
        loop.wait()
        child.kill()
        child.wait()
        outside.kill()
        outside.wait()
    text = log.read_text()
    lines = text.splitlines()
    markers = [line for line in lines if line.startswith('==== liveness loop start ')]
    assert len(markers) == 2
    assert all(line.endswith(' node main.top_admiral') for line in markers)
    assert [line for line in lines if line.startswith('loop: ')] == 2 * [
        next(line for line in lines if line.startswith('loop: '))
    ] or all(
        line.startswith(
            'loop: main.top_admiral is completed and no descendant is active'
        )
        and line.endswith('; last check appended')
        for line in lines
        if line.startswith('loop: ')
    )
    blocks = _BLOCK_START.split(text)[1:]
    assert len(blocks) == 3
    # the second run's first block is a first block again; the hand block follows it
    expected = [
        ['swapouts: 0', 'swapouts since previous block: first block', _PROCESSES_LINE],
        [
            'swapouts: 4148',
            'swapouts since previous block: first block',
            _PROCESSES_LINE,
        ],
        ['swapouts: 5000', 'swapouts since previous block: 852', _PROCESSES_LINE],
    ]
    for block, memory_lines in zip(blocks, expected, strict=True):
        printed = block.splitlines()
        start = printed.index(_HEADING) + 1
        assert printed[start : start + 5] == [
            _AVAILABLE_LINE,
            _SWAP_LINE,
            *memory_lines,
        ]
        node_start = next(
            i for i, line in enumerate(printed) if line.startswith('$ node memory: ')
        )
        assert printed[node_start + 1 : node_start + 4] == _NODE_LINES
