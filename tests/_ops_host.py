"""The stubbed host the ops-script tests run on.

`vm_stat`, `sysctl`, `pgrep`, `top` and `ps -e` read their readings from the
``control`` folder beside the stub bin, so a test sets the memory, swap and
process picture by writing control files: ``used_pages`` (the anonymous pages),
``swapouts`` (one count per line, each ``vm_stat`` call taking the next and the
last one standing), ``swap_used`` (the ``vm.swapusage`` used figure),
``pgrep_<name>`` (one line per process), ``top_rows`` (one ``<pid> <mem> <user>``
row per line, none by default), ``no_header`` (present, ``vm_stat`` drops its
page-size header) and ``top_no_header`` (present, ``top`` drops its ``PID``
header). Any other ``ps`` form is the real one, so a script can read a real
process. The defaults are a quiet 128 GiB host with 64 GiB available, no swap
in use and no swap-outs.
"""

from __future__ import annotations

import os
import pathlib
import subprocess
import sys
import time
from collections.abc import Callable

from ._helpers import write_page

__all__ = [
    'USED_PAGES',
    'HIGH_USED_PAGES',
    'OPS_VARIABLES',
    'install_host',
    'run_ops',
    'wait_until',
]

#: the environment variables the ops scripts read; a test sets the ones it needs
OPS_VARIABLES = (
    'RUN_CLONE',
    'RUN_CAMPAIGN',
    'RUN_REPO',
    'RUNAWAY_GUARD_LIMIT_GIB',
    'RUNAWAY_GUARD_EXEMPT',
    'RUNAWAY_GUARD_INTERVAL',
    'RUNAWAY_GUARD_KILL_WAIT',
    'HOST_READING_SWAP_WINDOW',
    'FRACTAL_PY',
)

#: pages used by programs at 16 KiB each on the stub's 128 GiB host: 64 GiB used leaves
#: 64 GiB available, above the Lean threshold; 96 GiB used leaves 32 GiB, under it
USED_PAGES = '4194304'
HIGH_USED_PAGES = '6291456'

#: the stubs, each reading its control files from the folder beside its bin
_PGREP = """\
#!/bin/bash
# `pgrep -x <name>`: one line per process the control file names
cat "$(dirname "$0")/../control/pgrep_$2" 2>/dev/null
"""
_VM_STAT = """\
#!/bin/bash
# the pages programs use and the Swapouts count come from control files; nothing is
# purgeable, wired or compressed; `no_header` drops the page-size header; each call
# takes the next Swapouts line, and the last one stands
control=$(dirname "$0")/../control
if [ ! -e "$control/no_header" ]; then
    echo "Mach Virtual Memory Statistics: (page size of 16384 bytes)"
fi
echo "Pages free:                   1000."
echo "Pages wired down:             0."
echo "Pages purgeable:              0."
echo "Anonymous pages:              $(cat "$control/used_pages")."
echo "Pages occupied by compressor: 0."
echo "Swapouts:                     $(head -n 1 "$control/swapouts")."
if [ "$(wc -l <"$control/swapouts")" -gt 1 ]; then
    tail -n +2 "$control/swapouts" >"$control/swapouts.next"
    mv "$control/swapouts.next" "$control/swapouts"
fi
"""
_SYSCTL = """\
#!/bin/bash
# `sysctl -n hw.memsize`: a 128 GiB host; `sysctl -n vm.swapusage`: the used figure
# from the control file
case "$2" in
    hw.memsize) echo 137438953472 ;;
    vm.swapusage) echo "total = 2048.00M  used = $(cat "$(dirname "$0")/../control/swap_used")  free = 1024.00M  (encrypted)" ;;
esac
"""
_TOP = """\
#!/bin/bash
# `top -l 1 -stats pid,mem,user`: top's header block, then the rows of the control file;
# `top_no_header` drops the PID header
control=$(dirname "$0")/../control
echo "Processes: 5 total, 1 running, 4 sleeping, 40 threads"
echo "2026/10/05 00:00:00"
echo "PhysMem: 37G used (3848M wired, 942M compressor), 90G unused."
echo
if [ ! -e "$control/top_no_header" ]; then
    echo "PID    MEM   USER                 "
fi
cat "$control/top_rows"
"""
_PS = """\
#!/bin/bash
# `ps -e | wc -l`: a quiet host, the header and three rows; any other form is the real ps
if [ "$1" = -e ]; then
    printf 'PID TTY TIME CMD\\n1 ?? 0:00.01 launchd\\n2 ?? 0:00.01 bash\\n3 ?? 0:00.01 ps\\n'
else
    exec /bin/ps "$@"
fi
"""


def install_host(tmp_path: pathlib.Path, **stubs: str) -> dict[str, str]:
    """Install the host stubs and ``stubs`` first on ``PATH``; return the environment."""
    control = tmp_path / 'control'
    control.mkdir()
    write_page(control / 'used_pages', USED_PAGES)
    write_page(control / 'swapouts', '0')
    write_page(control / 'swap_used', '0.00M')
    write_page(control / 'top_rows', '')
    binaries = tmp_path / 'bin'
    binaries.mkdir()
    host = {
        'pgrep': _PGREP,
        'vm_stat': _VM_STAT,
        'sysctl': _SYSCTL,
        'top': _TOP,
        'ps': _PS,
    }
    for name, body in (host | stubs).items():
        stub = binaries / name
        stub.write_text(body, encoding='utf-8')
        stub.chmod(0o755)
    # the stubs first, then the interpreter's own bin for python3
    env = dict(os.environ)
    env['PATH'] = os.pathsep.join(
        (f'{binaries}', f'{pathlib.Path(sys.executable).parent}', env.get('PATH', ''))
    )
    env['GIT_CONFIG_GLOBAL'] = os.devnull
    env['GIT_CONFIG_SYSTEM'] = os.devnull
    # the variables the ops scripts read come from the test alone, never from the
    # shell that runs the tests (a captain's exported folders or guard settings)
    for name in OPS_VARIABLES:
        env.pop(name, None)
    return env


def run_ops(
    script: pathlib.Path,
    env: dict[str, str],
    *arguments: str,
) -> subprocess.CompletedProcess:
    """Run one ops script with the stubbed host."""
    return subprocess.run(
        ['bash', str(script), *arguments],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )


def wait_until(condition: Callable[[], bool], timeout: float = 20) -> bool:
    """Poll ``condition`` until it holds or ``timeout`` seconds pass."""
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if condition():
            return True
        time.sleep(0.05)
    return False
