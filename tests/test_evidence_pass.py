"""Behavior tests for the campaign's daily evidence pass and its loop.

The clone is a scratch Git repository, and the host is stubbed: `uv` records
its calls and plays the evidence command's outcome, `pgrep`, `vm_stat`, `sysctl`
read their readings from control files, and `fractal` reports an ended tree.
No evidence program runs.
"""

from __future__ import annotations

import os
import pathlib
import re
import subprocess
import sys

import pytest

from tools.constants import MATH_DIR

from ._helpers import run_git, write_page

__all__ = [
    'test_pass_runs_the_quick_set_in_a_fresh_worktree_and_records_it',
    'test_pass_records_each_outcome_with_its_exit',
    'test_pass_skips_while_lean_runs_or_memory_is_short',
    'test_loop_runs_a_pass_and_ends_with_the_tree',
]

_ROOT = pathlib.Path(__file__).resolve().parents[1]
_EVIDENCE_PASS = _ROOT / 'campaign' / 'scripts' / 'ops' / 'evidence_pass.sh'
_EVIDENCE_LOOP = _ROOT / 'campaign' / 'scripts' / 'ops' / 'evidence_loop.sh'

#: pages used by programs at 16 KiB each on the stub's 128 GiB host: 64 GiB used leaves
#: 64 GiB available, above the Lean threshold; 96 GiB used leaves 32 GiB, under it
_USED_PAGES = '4194304'
_HIGH_USED_PAGES = '6291456'

#: the summary lines the stubbed command prints
_SUMMARY_PASSED = (
    'evidence: 2 entry points: 2 passed, 0 failed, 0 stopped, 0 skipped;'
    ' 0 program regions without a main.py (quick run: reduced scope)'
)
_SUMMARY_FAILED = (
    'evidence: 2 entry points: 1 passed, 1 failed, 0 stopped, 0 skipped;'
    ' 0 program regions without a main.py (quick run: reduced scope)'
)

#: the stubs, each reading its control files from the folder beside its bin
_UV = """\
#!/bin/bash
# record the call, then play the sync or the evidence command
control=$(dirname "$0")/../control
{
    printf 'argv:'
    printf ' %q' "$@"
    echo
    echo "cwd: $PWD"
    echo "pythonpath: ${PYTHONPATH:-}"
    echo "selectors: ${VIRTUAL_ENV:-}${UV_PROJECT:-}"
    echo "head: $(git rev-parse HEAD) $(git rev-parse --abbrev-ref HEAD)"
} >>"$control/uv_calls"
if [ "$1" = sync ]; then
    exit "$(cat "$control/sync_exit")"
fi
while [ $# -gt 0 ]; do
    case "$1" in
        --stop-file) stop=$2 ;;
        --report) report=$2 ;;
    esac
    shift
done
if [ -e "$stop" ]; then
    echo "Error: Stop file $stop exists at start." >&2
    exit 2
fi
code=$(cat "$control/command_exit")
if [ "$code" = 2 ]; then
    echo "Error: 1 file under math/ is a Git LFS pointer, not its bytes" >&2
    exit 2
fi
echo '{"record": "header"}' >"$report"
echo "[PASS] math/theory/wall/L1_first/evidence/main.py  0.1 s" >&2
if [ "$code" = 1 ]; then
    echo "[FAIL] math/theory/wall/L2_second/evidence/main.py  exit 1: bad input"
    echo "SUMMARY_FAILED"
else
    echo "SUMMARY_PASSED" >&2
    echo "Evidence run passed."
fi
echo "Report written to $report." >&2
exit "$code"
"""
_PGREP = """\
#!/bin/bash
# `pgrep -x <name>`: one line per process the control file names
cat "$(dirname "$0")/../control/pgrep_$2" 2>/dev/null
"""
_VM_STAT = """\
#!/bin/bash
# the pages programs use come from the control file; nothing is purgeable, wired or compressed
echo "Mach Virtual Memory Statistics: (page size of 16384 bytes)"
echo "Pages free:                   1000."
echo "Pages wired down:             0."
echo "Pages purgeable:              0."
echo "Anonymous pages:              $(cat "$(dirname "$0")/../control/used_pages")."
echo "Pages occupied by compressor: 0."
"""
_SYSCTL = """\
#!/bin/bash
# `sysctl -n hw.memsize`: a 128 GiB host
echo 137438953472
"""
_FRACTAL = """\
#!/bin/bash
# an ended tree: no descendant active or paused, the root completed
case "$2" in
    list) echo '[]' ;;
    status) echo 'completed' ;;
esac
"""

#: the shape of the one line each pass appends
_PASS_LINE = re.compile(r'pass (\d{8}T\d{6}Z) (\w+); (.*)')


# ------ fixtures


@pytest.fixture
def clone(tmp_path: pathlib.Path) -> pathlib.Path:
    """Build a committed clone on ``main`` beside a campaign folder."""
    root = tmp_path / 'clone'
    write_page(root / '.gitignore', '.venv', 'tmp/')
    write_page(root / 'math' / '_index.md', f'# {MATH_DIR}')
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    return root


@pytest.fixture
def host(tmp_path: pathlib.Path) -> dict[str, str]:
    """Install the stubs first on ``PATH`` and return the environment to run with."""
    control = tmp_path / 'control'
    control.mkdir()
    write_page(control / 'sync_exit', '0')
    write_page(control / 'command_exit', '0')
    write_page(control / 'used_pages', _USED_PAGES)
    binaries = tmp_path / 'bin'
    binaries.mkdir()
    uv = _UV.replace('SUMMARY_FAILED', _SUMMARY_FAILED)
    uv = uv.replace('SUMMARY_PASSED', _SUMMARY_PASSED)
    for name, body in (
        ('uv', uv),
        ('pgrep', _PGREP),
        ('vm_stat', _VM_STAT),
        ('sysctl', _SYSCTL),
        ('fractal', _FRACTAL),
    ):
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
    # inherited project selection the pass must clear for the worktree
    env['VIRTUAL_ENV'] = f'{tmp_path}/elsewhere'
    env['UV_PROJECT'] = f'{tmp_path}/elsewhere'
    return env


# ------ helpers


def _run(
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


def _uv_calls(tmp_path: pathlib.Path) -> list[dict[str, str]]:
    """Return the recorded ``uv`` calls, one mapping per call."""
    calls = []
    for block in (tmp_path / 'control' / 'uv_calls').read_text().split('argv:')[1:]:
        lines = block.splitlines()
        call = {'argv': lines[0].strip()}
        for line in lines[1:]:
            key, _, value = line.partition(': ')
            call[key] = value
        calls.append(call)
    return calls


def _worktrees(clone: pathlib.Path) -> list[str]:
    """Return the paths of the clone's worktrees, the clone first."""
    listing = run_git(clone, 'worktree', 'list', '--porcelain').stdout
    return [
        line.split(' ', 1)[1]
        for line in listing.splitlines()
        if line.startswith('worktree ')
    ]


# ------ the pass


def test_pass_runs_the_quick_set_in_a_fresh_worktree_and_records_it(
    tmp_path: pathlib.Path,
    clone: pathlib.Path,
    host: dict[str, str],
) -> None:
    """A pass runs the quick set in a detached worktree of main, then removes it."""
    out = tmp_path / 'campaign' / 'receipts' / 'evidence'
    write_page(out / 'STOP', '')
    result = _run(_EVIDENCE_PASS, host, str(clone), str(out))
    assert result.returncode == 0, result.stdout + result.stderr
    # one line on stdout and in the log: the verdict, the HEAD run and the summary
    match = _PASS_LINE.fullmatch(result.stdout.strip())
    assert match, result.stdout
    stamp, verdict, detail = match.groups()
    head = run_git(clone, 'rev-parse', 'main').stdout.strip()
    assert verdict == 'passed'
    assert detail == f'HEAD {head}; {_SUMMARY_PASSED}'
    assert (out / 'evidence.log').read_text() == result.stdout
    # the sync and the command ran in the worktree with its own environment
    checkout = f'{out}/checkout'
    sync, command = _uv_calls(tmp_path)
    assert sync['argv'] == 'sync --group test --group lint --group type'
    assert command['argv'] == (
        f'run --no-sync collatz evidence --quick --jobs 1 --stop-file {out}/STOP'
        f' --report {out}/{stamp}-quick.jsonl'
    )
    for call in (sync, command):
        assert call['cwd'] == checkout
        assert call['pythonpath'] == checkout
        assert call['selectors'] == ''
        assert call['head'] == f'{head} HEAD'
    # the stale stop file went first, the report landed, the worktree is gone
    assert not (out / 'STOP').exists()
    assert (out / f'{stamp}-quick.jsonl').read_text() == '{"record": "header"}\n'
    assert not (out / 'checkout').exists()
    assert _worktrees(clone) == [str(clone)]
    # the pass log carries the steps, filtered
    log = (out / f'{stamp}-quick.log').read_text()
    assert 'a stale stop file was removed first' in log
    assert (
        '$ git worktree add --detach <campaign folder>/receipts/evidence/checkout main'
        in log
    )
    assert 'Evidence run passed.' in log
    assert 'checkout removed' in log
    assert str(tmp_path) not in log


@pytest.mark.parametrize(
    ('sync_exit', 'command_exit', 'exit_code', 'verdict', 'detail'),
    [
        ('0', '1', 1, 'failures', f'; {_SUMMARY_FAILED}'),
        ('0', '2', 5, 'unrun', 'the command exited 2 before any program ran'),
        ('1', '0', 5, 'unrun', 'the environment sync failed'),
    ],
    ids=['failures reported', 'preflight failed', 'sync failed'],
)
def test_pass_records_each_outcome_with_its_exit(
    tmp_path: pathlib.Path,
    clone: pathlib.Path,
    host: dict[str, str],
    sync_exit: str,
    command_exit: str,
    exit_code: int,
    verdict: str,
    detail: str,
) -> None:
    """Each outcome gets its documented exit and verdict; the worktree always goes."""
    write_page(tmp_path / 'control' / 'sync_exit', sync_exit)
    write_page(tmp_path / 'control' / 'command_exit', command_exit)
    out = tmp_path / 'receipts'
    result = _run(_EVIDENCE_PASS, host, str(clone), str(out))
    assert result.returncode == exit_code, result.stdout + result.stderr
    match = _PASS_LINE.fullmatch(result.stdout.strip())
    assert match, result.stdout
    assert match.group(2) == verdict
    assert detail in match.group(3)
    assert not (out / 'checkout').exists()
    assert _worktrees(clone) == [str(clone)]


@pytest.mark.parametrize(
    ('control', 'value', 'reading'),
    [
        (
            'pgrep_lean',
            'lean\n',
            'lean processes 1, lake processes 0, available 64 GiB',
        ),
        (
            'pgrep_lake',
            'lake\nlake\n',
            'lean processes 0, lake processes 2, available 64 GiB',
        ),
        (
            'used_pages',
            _HIGH_USED_PAGES,
            'lean processes 0, lake processes 0, available 32 GiB',
        ),
    ],
    ids=['lean process', 'lake processes', 'memory short'],
)
def test_pass_skips_while_lean_runs_or_memory_is_short(
    tmp_path: pathlib.Path,
    clone: pathlib.Path,
    host: dict[str, str],
    control: str,
    value: str,
    reading: str,
) -> None:
    """A skip logs its readings and runs nothing; the second in a row is reported."""
    out = tmp_path / 'receipts'
    (tmp_path / 'control' / control).write_text(value, encoding='utf-8')
    first = _run(_EVIDENCE_PASS, host, str(clone), str(out))
    assert first.returncode == 3, first.stdout + first.stderr
    second = _run(_EVIDENCE_PASS, host, str(clone), str(out))
    assert second.returncode == 4, second.stdout + second.stderr
    verdicts = [
        _PASS_LINE.fullmatch(line)
        for line in (out / 'evidence.log').read_text().splitlines()
    ]
    assert [match.group(2) for match in verdicts] == ['skipped', 'skipped']
    assert verdicts[0].group(3) == f'{reading} (threshold 40 GiB)'
    assert verdicts[1].group(3) == (
        f'{reading} (threshold 40 GiB); second skip in a row, report to the maintainer'
    )
    assert not (tmp_path / 'control' / 'uv_calls').exists()
    assert list(out.iterdir()) == [out / 'evidence.log']
    # the host clears: the pass runs, and the next skip is a first skip again
    (tmp_path / 'control' / control).write_text(
        _USED_PAGES if control == 'used_pages' else '', encoding='utf-8'
    )
    assert _run(_EVIDENCE_PASS, host, str(clone), str(out)).returncode == 0
    (tmp_path / 'control' / control).write_text(value, encoding='utf-8')
    assert _run(_EVIDENCE_PASS, host, str(clone), str(out)).returncode == 3


# ------ the loop


def test_loop_runs_a_pass_and_ends_with_the_tree(
    tmp_path: pathlib.Path,
    clone: pathlib.Path,
    host: dict[str, str],
) -> None:
    """The loop runs its pass, reads the ended tree and stops after one last pass."""
    out = tmp_path / 'receipts'
    result = _run(_EVIDENCE_LOOP, host, 'main.top_admiral', str(clone), str(out), '1')
    assert result.returncode == 0, result.stdout + result.stderr
    lines = (out / 'evidence.log').read_text().splitlines()
    assert len(lines) == 2
    assert _PASS_LINE.fullmatch(lines[0]).group(2) == 'passed'
    assert lines[1].startswith(
        'loop: main.top_admiral is completed and no descendant is active or paused at '
    )
    assert lines[1].endswith('; last pass appended')
    assert len(_uv_calls(tmp_path)) == 2
    assert _worktrees(clone) == [str(clone)]
