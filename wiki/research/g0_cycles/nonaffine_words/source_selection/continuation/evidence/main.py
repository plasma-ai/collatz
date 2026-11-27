# evidence: full
"""Replay the native selector failure, prefix returns, minimax and local bounds.

Run with the repository Python environment; requires numpy and a C++17 compiler.
The default checks every retained finite domain, including the complete large
sum and signed scans and the independent lowest-1000-phase cubic audit. Allow
several minutes on one thread and a 4 GiB ceiling. No private input or network
is used. Checks remain active under python -O. Infinite deductions are proved
on the owning pages; this does not prove source coverage or L526.
"""

from contextlib import redirect_stdout
from fractions import Fraction
import json
import random
import runpy
import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser

EVIDENCE = Path(__file__).resolve().parent
sys.path.insert(0, str(EVIDENCE / 'util'))
from common import ASSETS, HERE, ROOT, load, need, numerators, strip
import prefix_mixing
import profiles
import signed
import span_repair
import sum_scan


def small_sum_scans():
    rng = random.Random(7181)
    for K in (7, 13, 23):
        w = [1] * K
        for _ in range(int(K * 1.585) + 1 - K):
            w[rng.randrange(K)] += 1
        D, cs = numerators(w)
        bs = [cs[(i + 1) % K] - cs[i] for i in range(K)]
        data = HERE / 'small_sum.in'
        data.write_text(
            str(K)
            + '\n'
            + ''.join(
                f'{c // D} {c % (3**39)} {b // D} {b % (3**39)}\n'
                for c, b in zip(cs, bs)
            )
        )
        result = subprocess.run(
            [str(HERE / 'increments'), str(data), '10000000'],
            capture_output=True,
            text=True,
            check=True,
        )
        need('complete 1 ' in result.stderr, 'complete small sum scan')
        found = set()
        for line in result.stdout.splitlines():
            i, j, k, sign, _ = map(int, line.split())
            if strip(bs[i] + bs[j] + sign * cs[k])[0] < D:
                found.add((i, j, k, sign))
        brute = {
            (i, j, k, sign)
            for i in range(K)
            for j in range(i, K)
            for k in range(K)
            for sign in (-1, 1)
            if strip(bs[i] + bs[j] + sign * cs[k])[0] < D
        }
        need(found == brute, 'sum candidate reduction equals brute force')
    return [7, 13, 23]


def signed_scans():
    signed.compile_scanner()
    signed.validation()
    hits, _, _, _ = signed.scan(load(ASSETS / 'dip_11.json'), 'dip_11')
    need(len(hits) == 5, 'five strict signed tuples on the sum obstruction')
    pair_free = (
        ROOT
        / 'wiki/research/g0_cycles/nonaffine_words/phase_certificates/evidence/assets/binary_small_weight_obstruction.json'
    )
    hits, _, _, _ = signed.scan(load(pair_free), 'small_weight')
    need(
        len(hits) == 15, 'fifteen strict signed tuples on the small-weight obstruction'
    )
    return [5, 15]


def local_profiles():
    rows = [profiles.profile(seed) for seed in range(1, 14)]
    need(sum(r['dip_tuples'] for r in rows) == 43872, 'complete local dip domain')
    need(sum(r['schur_tuples'] for r in rows) == 9927, 'complete local Schur domain')
    need(
        all(not r['dip_hits'] and not r['schur_hits'] for r in rows),
        'scoped local absence',
    )
    capacity = profiles.local_capacity()
    need(capacity['distinct_windows'] == 7880, 'literal local capacity')
    controls = profiles.controls()
    need(controls['native_G5']['strict'] == 6472, 'native signed control')
    return dict(profiles=rows, capacity=capacity, controls=controls)


def prefix_returns():
    prefix_mixing.small()
    small = json.loads((HERE / 'small_mixing.json').read_text())
    need(small['source_words'] == 620, 'complete overlapping small prefix domains')
    prefix_mixing.mechanical()
    cells = [
        span_repair.cell(w)
        for w in [(1, 1, 2, 2, 2, 2), (1, 2, 2), (1, 1, 1, 2, 2, 2, 2, 2)]
    ]
    need([len(c['targets']) for c in cells] == [22, 2, 99], 'complete count cells')
    need(
        [sum(bool(t.get('strict')) for t in c['targets']) for c in cells] == [1, 0, 29],
        'strict admitted targets in complete cells',
    )
    w, b, coeff, q = (1, 1, 2, 2, 2, 2), (1, 2, 1, 2, 1, 3), [4, -2, 1, -1, 2, -2], 2
    powers = prefix_mixing.prefixes(b, 0)
    paths = [prefix_mixing.prefixes(w, i) for i in range(6)]
    for t in range(7):
        need(
            sum(n * 2 ** p[t] for n, p in zip(coeff, paths)) == q * 2 ** powers[t],
            'six-phase power-prefix identity',
        )
    row = prefix_mixing.certify(w, list(range(6)), coeff, q, powers, 'six_phase')
    need(
        row['strict'] and row['forcing'] == 59,
        'six-phase literal original-rank descent',
    )
    D, cs = numerators(w)
    _, ct = numerators(b)
    xs, ys = [c // 5 for c in cs], [c // 5 for c in ct]
    weights = [
        [Fraction(n * 2 ** p[t], q * 2 ** powers[t]) for n, p in zip(coeff, paths)]
        for t in range(6)
    ]
    need(xs == [221, 361, 571, 443, 347, 275], 'six source states')
    need(ys == [217, 355, 281, 451, 353, 559], 'six target states')
    for t, ws in enumerate(weights):
        need(
            sum(ws) == 1
            and sum(v * xs[(i + t) % 6] for i, v in enumerate(ws)) == ys[t],
            'all transported phase weights',
        )
    need(max(sum(map(abs, ws)) for ws in weights) == 15, 'complete coefficient norm')
    need(
        max(v.denominator for ws in weights for v in ws) == 2,
        'complete denominator price',
    )
    blocks = [(1, 2), (2, 1), (2, 3)]
    g5word = []
    for j in range(10):
        residue = 7 * j % 10
        g5word.extend(blocks[0 if residue < 2 else 1 if residue < 3 else 2])
    native_D, native_cs = numerators(g5word)
    need(
        (native_D, native_cs[0]) == (17588699260015, 5735576165285),
        'literal native G=5 input',
    )
    native = prefix_mixing.inspect(g5word)
    need(
        len(native) == 14
        and all(
            r['admitted'] and not r['strict'] and r['forcing'] == 3517739852003
            for r in native
        ),
        'native G=5 prefix control',
    )
    return dict(
        small=small,
        cells=cells,
        six_phase=row,
        weights=[[str(v) for v in ws] for ws in weights],
        native_G5=native,
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    HERE.mkdir(exist_ok=True)
    checker = Checker()
    report = {}

    def run(name, function):
        with (HERE / 'trace.txt').open('a') as trace:
            try:
                with redirect_stdout(trace):
                    report[name] = function()
            except Exception as exc:
                checker.check(name, False, repr(exc))
                raise
        checker.check(name, True)

    (HERE / 'trace.txt').write_text('')
    run('complete native sum scan', sum_scan.full)
    run('sum scan against cubic brute force', small_sum_scans)
    run(
        'independent lowest-1000-phase audit',
        lambda: sum_scan.low(ASSETS / 'dip_11.json', 1000),
    )
    run('signed repair and brute calibration', signed_scans)
    run(
        'pair overlap and literal projections',
        lambda: runpy.run_path(str(EVIDENCE / 'util/repairs.py'))['result'],
    )
    run(
        'integer window qualification and transport classes',
        lambda: runpy.run_path(str(EVIDENCE / 'util/invariants.py'))['result'],
    )
    run('local geometry and controls', local_profiles)
    run(
        'corrected local-time numerical checks',
        lambda: runpy.run_path(str(EVIDENCE / 'util/local_time.py'))['result'],
    )
    run('prefix returns with complete coefficient prices', prefix_returns)
    run(
        'fixed-count minimax and multiplier controls',
        lambda: runpy.run_path(str(EVIDENCE / 'util/minimax.py'))['result'],
    )
    (HERE / 'summary.json').write_text(json.dumps(report, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
