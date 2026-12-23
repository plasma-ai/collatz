# evidence: manual
"""Check the finite estimates for L14009.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14009_variable_inversion_density/evidence/main.py
from the repository root. Allow tens of minutes, 12 GiB free RAM and
a C++17 compiler with 128-bit integers. Check six sweeps and the
tree bounds with integers, rationals and outward-rounded intervals.
--quick checks the original policies, initial headers, scalar bounds
and depth 11. The full run also regenerates the variance curves, tests
all 443 new policies, builds five starting tables and checks depth 20.
Neither mode derives the adaptive starting bounds, proves the binary
likelihood inequalities or establishes the imported score, support,
expansion and counting hypotheses or the infinite argument.
"""

from __future__ import annotations

import sys
from pathlib import Path
from subprocess import PIPE, run
from tempfile import TemporaryDirectory

from util.policies import read

from tools import Checker, evidence_parser

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / 'assets'
UTIL = ROOT / 'util'


def expand_cells(target: Path) -> int:
    """Expand rows k a1 x1 a2 x2 ... from the fine ledger in increasing order."""
    last = (0, 0)
    rows = set()
    count = 0
    with target.open('w') as out:
        for line in (ASSETS / 'cells.txt').read_text().splitlines():
            k, *entries = map(int, line.split())
            if not 39 <= k <= 140 or not entries or len(entries) % 2:
                raise ValueError(f'bad row {k}')
            rows.add(k)
            for a, x in zip(entries[::2], entries[1::2], strict=True):
                clock = 187 * k - 276 + 107 * a
                if not (
                    last < (k, a)
                    and 0 <= a < 4096
                    and 0 < clock <= 170686
                    and 0 < x <= 900 * 65536
                ):
                    raise ValueError(f'bad cell {k}, {a}, {x}')
                print(2436 + 13 * k, clock, x, file=out)
                last = (k, a)
                count += 1
    if rows != set(range(39, 141)):
        raise ValueError('incomplete fine ledger')
    return count


def main() -> int:
    quick = evidence_parser(__doc__).parse_args().quick
    check = Checker()
    if quick:
        print(
            'Reduced replay. Skipping large trees, headers above 11, coverage tables, variance policies, starting cells and all sweeps.'
        )
    with TemporaryDirectory() as directory:
        work = Path(directory)
        cells = work / 'cells.txt'
        check.check('Fine ledger domain and order', expand_cells(cells) == 70571)
        policies = ASSETS / 'policies.txt'
        validated = list(read(policies))
        check.check(
            'Binomial inequalities for 342 policies in 66 families',
            len(validated) == 342 and len({r[:5] for r in validated}) == 66,
        )
        for name in (
            'five',
            'band',
            'treeplus',
            'price',
            'opening',
            'segments',
            'adaptive',
            'terminal',
        ):
            result = run([sys.executable, '-B', UTIL / f'{name}.py'], cwd=work)
            check.check(
                f'{name} integer and rational inequalities', result.returncode == 0
            )

        def compile_program(name: str, *flags: str) -> Path:
            exe = work / name
            run(
                [
                    'c++',
                    '-O3',
                    '-std=c++17',
                    '-pthread',
                    '-UNDEBUG',
                    *flags,
                    UTIL / f'{name}.cpp',
                    '-o',
                    exe,
                ],
                cwd=work,
                check=True,
            )
            return exe

        if not quick:
            for name in ('preparations', 'renewal'):
                result = run([sys.executable, '-B', UTIL / f'{name}.py'], cwd=work)
                check.check(f'{name} forecast bounds', result.returncode == 0)
            for name in ('variance', 'histograms'):
                result = run([sys.executable, '-B', UTIL / f'{name}.py'], cwd=work)
                check.check(f'{name} comparisons', result.returncode == 0)
            for name in ('small', 'differences', 'average', 'either'):
                run([compile_program(name)], cwd=work, check=True)
            tables = (
                'prefix',
                'counts',
                'independent',
                'smallcov',
                'cond',
                'paircoverage',
            )
            for name in tables:
                args = (
                    '8 9 10 11 12 16 18 19 20 21 22'.split()
                    if name == 'paircoverage'
                    else []
                )
                table = run(
                    [compile_program(name), *args],
                    cwd=work,
                    stdout=PIPE,
                    text=True,
                    check=True,
                )
                check.check(
                    f'{name} table',
                    table.stdout == (ASSETS / f'{name}.txt').read_text(),
                )
            curves = work / 'curves.txt'
            with curves.open('w') as stream:
                run(
                    [sys.executable, '-B', UTIL / 'curves.py'],
                    cwd=work,
                    check=True,
                    stdout=stream,
                )
            programs = [
                compile_program(name) for name in ('coarse', 'fast', 'quantile')
            ]
            run(
                [sys.executable, '-B', UTIL / 'receivers.py', *programs, curves],
                cwd=work,
                check=True,
            )
            result = run(
                [
                    compile_program('opening', '-DVARIANCE'),
                    ASSETS / 'variance.txt',
                    work / 'starts.txt',
                    ASSETS / 'charged.txt',
                ],
                cwd=work,
                check=True,
                text=True,
                stdout=PIPE,
            )
            print(result.stdout, end='')
            check.check(
                'Deficit from variance and quantile estimates',
                result.stdout.splitlines()[-1] == 'n=6860 clock=103757 units=43387383',
            )

            # Reuse the starting bounds above and append a third grid only
            # for the whole-word comparison.
            run([compile_program('chain')], cwd=work, check=True)
            run(
                [sys.executable, '-B', UTIL / 'tilted.py', curves], cwd=work, check=True
            )
            run(
                [
                    sys.executable,
                    '-B',
                    UTIL / 'receivers.py',
                    compile_program('tilted'),
                    programs[2],
                    curves,
                ],
                cwd=work,
                check=True,
            )
            run([compile_program('openings')], cwd=work, check=True)
            mix = work / 'discounts.txt'
            with mix.open('w') as stream:
                run(
                    [
                        sys.executable,
                        '-B',
                        UTIL / 'rates.py',
                        compile_program('propose'),
                    ],
                    cwd=work,
                    stdout=stream,
                    check=True,
                )
            check.check(
                'Six-state transfer rates', len(mix.read_text().splitlines()) == 24
            )
            entry = work / 'whole.txt'
            with entry.open('w') as stream:
                run(
                    [
                        compile_program('whole'),
                        mix,
                        work / 'starts.txt',
                        ASSETS / 'charged.txt',
                    ],
                    cwd=work,
                    stdout=stream,
                    check=True,
                )
            print(entry.read_text(), end='')
            result = run([sys.executable, '-B', UTIL / 'whole.py', entry], cwd=work)
            check.check(
                'Six-state deficit and both exponent costs', result.returncode == 0
            )
            # Two independent receiver calculations give alternative witnesses.
            shorter = compile_program('tilted', '-DSHORT_GRID').rename(work / 'shorter')
            run(
                [
                    sys.executable,
                    '-B',
                    UTIL / 'receivers.py',
                    '--union',
                    compile_program('tilted'),
                    shorter,
                    programs[2],
                    curves,
                ],
                cwd=work,
                check=True,
            )
            union = work / 'union.txt'
            check.check(
                'Receiver rows at threshold 4.352',
                len(union.read_text().splitlines()) == 115374 + 89897,
            )
            run([compile_program('openings', '-DTHREE_TRITS')], cwd=work, check=True)
            run([compile_program('short')], cwd=work, check=True)
            steady = compile_program('moves', '-DREDUCED').rename(work / 'steady')
            mix = work / 'weights.txt'
            with mix.open('w') as stream:
                run(
                    [
                        sys.executable,
                        '-B',
                        UTIL / 'moves.py',
                        work / 'propose',
                        compile_program('moves'),
                        steady,
                    ],
                    cwd=work,
                    stdout=stream,
                    check=True,
                )
            check.check(
                'Transfer rates on the eighteen units',
                len(mix.read_text().splitlines()) == 61,
            )
            grid = run(
                [sys.executable, '-B', UTIL / 'grid.py'],
                cwd=work,
                check=True,
                stdout=PIPE,
            )
            with (ASSETS / 'stationary.txt').open('rb') as law:
                startup = run(
                    [compile_program('bridge'), '6', '34', '13'],
                    cwd=work,
                    check=True,
                    stdin=law,
                    stdout=PIPE,
                )
            run(
                [compile_program('hinges')],
                cwd=work,
                check=True,
                input=grid.stdout + startup.stdout,
            )
            factors = run(
                [sys.executable, '-B', UTIL / 'products.py'],
                cwd=work,
                check=True,
                stdout=PIPE,
            )
            run(
                [compile_program('products')],
                cwd=work,
                check=True,
                input=factors.stdout,
            )
            run([compile_program('interval')], cwd=work, check=True)
            transfer = compile_program('whole', '-DTHREE_TRITS')
            run(
                [
                    transfer,
                    mix,
                    ASSETS / 'starts.txt',
                    ASSETS / 'charged.txt',
                    ASSETS / 'continuations.txt',
                ],
                cwd=work,
                check=True,
            )
            entry = work / 'eighteen.txt'
            with entry.open('w') as stream:
                run(
                    [
                        transfer,
                        mix,
                        union,
                        ASSETS / 'charged.txt',
                    ],
                    cwd=work,
                    stdout=stream,
                    check=True,
                )
            print(entry.read_text(), end='')
            result = run(
                [sys.executable, '-B', UTIL / 'exclusions.py', entry], cwd=work
            )
            check.check(
                'Simultaneous exclusions, deficit and both costs',
                result.returncode == 0,
            )
        limit = 11 if quick else 22
        header = compile_program('headers')
        computed = run(
            [header, '1', str(limit)],
            cwd=work,
            text=True,
            capture_output=True,
            check=True,
        )
        expected = (ASSETS / 'headers.txt').read_text().splitlines()
        check.check(
            f'Header widths through {limit}',
            computed.stdout.splitlines() == expected[:limit],
        )
        band = compile_program('band')
        for depth in [11] if quick else [11, 19, 20]:
            result = run([band, str(depth)], cwd=work)
            check.check(f'First crossing at depth {depth}', result.returncode == 0)
        if not quick:
            for name in ('treeplus', 'five'):
                result = run([compile_program(name)], cwd=work)
                check.check(f'{name} certificate', result.returncode == 0)
            replay = run(
                [compile_program('replay'), policies, cells],
                cwd=work,
                text=True,
                stdout=PIPE,
                check=True,
            )
            print(replay.stdout, end='')
            check.check(
                'Deficit in 1/65536 bits at the required clocks',
                replay.stdout.splitlines()[-1] == 'n=7108 clock=170686 units=48490392',
            )
            gap = run(
                [compile_program('gaps')], cwd=work, text=True, stdout=PIPE, check=True
            )
            check.check(
                'Missing header classes',
                gap.stdout.splitlines()
                == (ASSETS / 'gaps.txt').read_text().splitlines(),
            )
            for name in ('direct', 'near', 'paired'):
                run([compile_program(name)], cwd=work, check=True)
            result = run([sys.executable, '-B', UTIL / 'paired.py'], cwd=work)
            check.check(
                'Paired tree coefficients and crossing sum', result.returncode == 0
            )
            with cells.open('a') as output:
                run(
                    [sys.executable, '-B', UTIL / 'nested.py'],
                    cwd=work,
                    stdout=output,
                    check=True,
                )
            check.check(
                'Nested and fine cells',
                len(cells.read_text().splitlines()) == 70571 + 13218,
            )
            sharp = run(
                [
                    compile_program('opening'),
                    ASSETS / 'opening.txt',
                    cells,
                    ASSETS / 'preliminary.txt',
                ],
                cwd=work,
                text=True,
                stdout=PIPE,
                check=True,
            )
            print(sharp.stdout, end='')
            check.check(
                'Deficit after five doublings',
                sharp.stdout.splitlines()[-1] == 'n=7073 clock=147436 units=45282304',
            )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
