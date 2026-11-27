"""Replay exact sampled-head identities and finite source diagnostics.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/late_source_green/sampled_heads/evidence/main.py

The default runs 1460 exact reset inventories, 24 killed-transfer boundaries,
the retained spike/cycle/expansion witnesses, all lower roots 1,...,4095,
strict-record bands 2,...,20, half-head bands 2,...,24, and incoming laws
from every original m<2^25 with roots z<2^25. The --quick mode keeps all
Python exact checks and reduces the C diagnostics to original m<2^14.
Integer paths and rational multipliers are exact; real sums are floating
diagnostics, with no full-source or uniform estimate implied. Dependencies:
standard library, tools, and cc. Full runtime is normally a few minutes,
single threaded, with roughly 300 MiB peak memory. Output is disposable.
Every failed check or exhausted guard fails under python -O as well.
"""

from contextlib import redirect_stdout
import json
from pathlib import Path
import runpy
import shutil
import subprocess

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
UTIL = HERE / 'util'


def main():
    args = evidence_parser(__doc__).parse_args()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    try:
        modules = {}
        for name in ('ladder', 'killed_transfer'):
            with (output / (name + '.out')).open('w') as stream:
                with redirect_stdout(stream):
                    modules[name] = runpy.run_path(str(UTIL / (name + '.py')),
                                                   run_name='__main__')
            checker.check(name, True)
        ladder = json.loads((output / 'ladder.json').read_text())
        killed = json.loads((output / 'killed_transfer.json').read_text())
        checker.check('reset inventory domain',
                      (ladder['finite_inventories'], ladder['sources']) == (1460, 146))
        checker.check('killed inventory domain',
                      (killed['finite_boundary_horizons'], killed['originals'], killed['heads'])
                      == (24, 69, 237))
        checker.check('image and even-ray domain',
                      (killed['image_checks'], killed['even_ray_checks']) == (65535, 804))
        win = modules['ladder']['win']
        largest = 0
        for m in range(1, 4096):
            x = m
            for g in range(1000):
                if x == 1:
                    largest = max(largest, g)
                    break
                x, _, _ = win(x)
            else:
                raise RuntimeError(f'unpaid lower root {m}')
        checker.check('all lower roots paid, full cycle retained analytically', largest == 17)
        compiler = shutil.which('cc')
        if compiler is None:
            raise RuntimeError('cc is required for the declared finite C diagnostics')
        extent = 14 if args.quick else 25
        jobs = [('survival', [str(13 if args.quick else 20)]),
                ('half_survival', [str(extent - 1)]),
                ('fed_heads', [str(extent), str(extent)])]
        for name, argv in jobs:
            binary = output / name
            with (output / (name + '.build')).open('w') as build_log:
                subprocess.run([compiler, '-O3', '-Wall', '-Wextra',
                                str(UTIL / (name + '.c')), '-lm', '-o', str(binary)],
                               check=True, stdout=build_log, stderr=subprocess.STDOUT)
            with (output / (name + '.out')).open('w') as stream:
                subprocess.run([str(binary), *argv], check=True, stdout=stream)
            checker.check(name + ' finite diagnostic replay', True)
        rows = {}
        for line in (output / 'fed_heads.out').read_text().splitlines():
            if line.startswith('B '):
                fields = line.split()
                rows[int(fields[1])] = float(fields[7])
        checker.check('incoming diagnostic band coverage', set(rows) == set(range(1, extent)))
        checker.check('finite floating 4/5 test only',
                      all(rows[h] < 0.8 for h in range(12, extent)))
        if not args.quick:
            counts = {}
            for line in (output / 'survival.out').read_text().splitlines():
                if line.startswith('SURV 20 '):
                    fields = line.split()
                    counts[int(fields[2])] = int(fields[3])
            checker.check('strict survivor witnesses at band 20',
                          (counts.get(1), counts.get(2), counts.get(10)) == (137980, 31773, 3))
    except Exception as exc:
        checker.check('complete replay', False, f'{type(exc).__name__}: {exc}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
