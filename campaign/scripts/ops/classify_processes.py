#!/usr/bin/env python3
"""Classify the host's processes for the live-node and paid-run check.

The idle test of campaign/guides/captain.md "Before the first launch": the
process table `ps -axo pid,pgid,comm,args` is classified by executable name
(`fractal`, `codex`, `claude`, `lake`, `lean`) and by a node-worktree path
(`.worktrees/` or `/.fractal/`) in the arguments. Interactive `claude`
sessions are listed and excluded by the absence of a worktree argument; a
bare `pgrep -f` is never the test (campaign/guides/operations.md "Observation
and resources"). The script's own process and the `ps` it runs are excluded.

The headless loop's own line is `<python> -m fractal node _loop
--path=<node worktree>`, a module run, so the executable rule also takes the
module name after `-m`. Only a `fractal` row whose arguments carry the loop's
subcommand (`node _loop`) means a running node; every other `fractal` CLI row
(a `fractal node list` or `cost spent` run by a liveness check, a `fractal
--version`) is transient and is reported under the "candidate to read"
category, not counted as live, so the idle test does not fail on the check
that runs it. Any other row whose arguments name `fractal` in a form the
rules missed is reported the same way: live when it also carries a
node-worktree path, otherwise a candidate the captain reads.

Exit 0 when nothing live was found; exit 1 otherwise. Paths in the printed
lines are the process table's own; the caller filters them before keeping the
output. Interactive claude sessions are counted; their command lines (which
can name other repositories or sessions) are printed only with --verbose, so
a kept log stays free of them.
"""

import os
import re
import subprocess
import sys

NAMES = ('fractal', 'codex', 'claude', 'lake', 'lean')
WORKTREE = re.compile(r'(\.worktrees/|/\.fractal/)')
FRACTAL_WORD = re.compile(r'(^|[\s/])fractal([\s/]|$)')


def main() -> int:
    stamp = subprocess.run(
        ['date', '-u'], capture_output=True, text=True
    ).stdout.strip()
    print(f'== {stamp}')
    print('$ ps -axo pid,pgid,comm,args')
    table = subprocess.run(
        ['ps', '-axo', 'pid,pgid,comm,args'], capture_output=True, text=True
    ).stdout
    rows = table.splitlines()[1:]
    print(f'process rows: {len(rows)}')
    me = os.getpid()
    live = []  # rows that mean a live node or a paid run
    interactive = []  # claude rows without a worktree argument
    candidates = []  # fractal-named rows without a worktree argument
    for line in rows:
        parts = line.split(None, 3)
        if len(parts) < 4:
            continue
        pid, pgid, comm, args = parts
        if int(pid) == me:
            continue
        if args.startswith('ps -axo'):
            continue
        argv = args.split()
        names = {os.path.basename(comm)}
        if argv:
            names.add(os.path.basename(argv[0]))
        # A Python interpreter running a console script (the fractal loop,
        # the codex or claude shims) names the script as its second word.
        if len(argv) > 1 and os.path.basename(argv[0]).startswith('python'):
            names.add(os.path.basename(argv[1]))
            # A module run (`python -m fractal node _loop ...`, the headless
            # loop's own form) names the module as its third word.
            if argv[1] == '-m' and len(argv) > 2:
                names.add(argv[2])
        hit = None
        for name in NAMES:
            if name in names:
                hit = name
                break
        has_worktree = bool(WORKTREE.search(args))
        row = f'  pid {pid} pgid {pgid} {hit or "fractal-named"}: {args}'
        if hit is None:
            if FRACTAL_WORD.search(args):
                if has_worktree:
                    live.append(('fractal-named process in a node worktree', row))
                else:
                    candidates.append(row)
            continue
        if hit == 'claude':
            if has_worktree:
                live.append(('claude in a node worktree', row))
            else:
                interactive.append(row)
        elif hit in ('lake', 'lean'):
            live.append(('Lean build', row))
        elif hit == 'codex':
            live.append(('codex process', row))
        elif '_loop' in argv:
            # the headless loop itself (`fractal node _loop --path=...`, as a
            # console script or a module run)
            live.append(('fractal loop', row))
        else:
            # a transient fractal CLI command (list, status, cost, version):
            # read, not counted
            candidates.append(row)
    print(f'live rows: {len(live)}')
    for kind, row in live:
        print(f'  [{kind}]')
        print(row)
    print(
        f'interactive claude sessions (no worktree argument, excluded): {len(interactive)}'
    )
    if '--verbose' in sys.argv[1:]:
        for row in interactive:
            print(row)
    print(
        f'fractal CLI rows and fractal-named candidates (no loop, no worktree argument; read, not counted): {len(candidates)}'
    )
    for row in candidates:
        print(row)
    verdict = (
        'no live node, paid run or Lean build found'
        if not live
        else 'LIVE PROCESS FOUND'
    )
    print(f'verdict: {verdict}')
    return 0 if not live else 1


if __name__ == '__main__':
    sys.exit(main())
