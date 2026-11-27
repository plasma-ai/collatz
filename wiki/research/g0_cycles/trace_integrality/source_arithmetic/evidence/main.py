"""Exact evidence for L2640-L2642 and the source-arithmetic limitations.

Full default scope: 3506 primitive necklaces with 2<=K<=9 and
3^K<2^A<4^K at minimal positive forcing; all 13 literal controls;
the four-low-phase count cutoff K<=2800 and every odd start <=10000;
all mixed-forcing patterns in the one/two/three-low finite reductions;
every residual divisor for 2<=H<=30; every sparse fixed-331 candidate
with at most three high rows; 320 determinant cells paired with all
coprime source cells through K=80; all bounded proper-window closings.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_arithmetic/evidence/main.py
Expected runtime: under a few minutes; memory below four GiB.
Dependencies: Python integers/fractions, SymPy exact orders, tools.Checker.
No scratch files, cached passes, numerical logarithms or ordinary-source
sampling assumptions are consumed. The written proofs carry the infinite
reductions. The general ordinary target-existence assertion is not checked.
"""

from collections import Counter
import json
from math import gcd
from pathlib import Path

from tools import evidence_parser
from util import alphabet, gaps, heights, localization, mechanical, sparse, windows
from util.common import CHECKER, canon, carry, comps, literal, need, primitive
from util.controls import controls

HERE = Path(__file__).resolve().parent


def small_words():
    for K in range(2, 10):
        for A in range(K+1, 2*K):
            D = (1 << A)-3**K
            if D <= 0:
                continue
            for e in comps(A, K):
                if primitive(e) and canon(e) == e:
                    yield e, D, D // gcd(D, carry(e, 3))


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    expected = json.loads((HERE / 'assets/finite_counts.json').read_text())
    sources = controls()
    need(len(sources) == 13, 'all source controls retained')
    for c in sources:
        if c['m'] == 3:
            gaps.check(c['source'], c['b'])
        mechanical.geometry(c['source'], c['source_values'], c['m'], c['b'])
    gs, hs = Counter(), Counter()
    for e, D, b in small_words():
        g = gaps.check(e, b)
        gs['sources'] += 1
        gs['with_height_at_least_three'] += max(g['heights']) >= 3
        gs['positive_length_paths'] += g['longest'] > 0
        h = heights.check(e, 3, b)
        need('skipped' not in h, 'every small source height box completed')
        hs['sources'] += 1
        hs['ordinary_sources'] += b == 1
        tag = 'E1' if h['E'] == 1 else 'E>1'
        hs[tag+'_sources'] += 1
        hs[tag+'_nonzero_heights'] += h['feasible_nonzero']
        hs[tag+'_E_hits'] += h['E_hits']
        hs[tag+'_full_D_hits'] += h['D_hits']
        hs[tag+'_D_intervals_nonempty'] += h['D_multiples'] > 0
        hs[tag+'_E_intervals_nonempty'] += h['E_multiples'] > 0
        hs[tag+'_nonempty_E_interval_no_hit'] += h['E_multiples'] > 0 and h['E_hits'] == 0
    need(gs == expected['gap_census'], 'complete gap graph census')
    need(hs == expected['height_census'], 'complete attainable height images')
    print('Checked all 3506 actual changed-forcing sources and their height images.', flush=True)

    floor = gaps.convergence_floor(10000)
    need(floor == expected['floor'], 'complete ordinary finite convergence floor')
    four = gaps.four_low(floor['bound'])
    need({k: four[k] for k in expected['four_low']} == expected['four_low'],
         'all four-low count cells discharged')
    print('Checked four-low cutoff, all 657 cells and the finite convergence floor.', flush=True)

    cases = [mechanical.finite(q) for q in (1, 2, 3)]
    need([dict(c['stats']) for c in cases] == expected['mechanical'],
         'all one/two/three-low forcing patterns')
    need(mechanical.direct_composition(cases) == expected['direct'],
         'separate composition of every positive-exponent model')
    print('Checked full determinant divisibility and original literal reconstruction.', flush=True)

    ar = alphabet.run()
    need(len(ar['census']) == 67, 'all applicable small two-letter words')
    need(ar['control']['Q'] == 331 and ar['composite_control']['Q'] == 35,
         'primitive and composite residual controls')
    need(sparse.run() == expected['sparse'], 'all fixed-forcing sparse first-test cells')
    need(localization.run() == expected['localization'], 'all determinant-sharing pairs')
    print('Checked state residual orders, fixed forcing and determinant localization.', flush=True)

    need([windows.run(c) for c in sources] == expected['windows'],
         'all complete window caps, interval extensions and literal closings')
    for c in sources:
        h = heights.check(c['source'], c['m'], c['b'])
        if 'skipped' in h:
            need(c['b'] in (191, 251, 277), 'only declared large raw height boxes are skipped')
    e = (1, 1, 2, 2, 2, 2)
    h = heights.check(e, 3, 59)
    need(h['interval'] == [977, 1967] and h['E_multiples'] == 99
         and h['D_multiples'] == 1 and h['E_hits'] == 0,
         'interval overlap does not imply attained carry')
    need(carry((2, 1, 2, 2, 2, 1), 3) == 1967 > carry(e, 3) == 1105,
         'individual target phase carry need not decrease')
    e = (1, 2, 1, 3, 1, 2, 2, 1, 3, 2, 1, 2, 3)
    D = (1 << sum(e))-3**len(e)
    xs = literal(e, 3, D // gcd(D, carry(e, 3)))
    need(D == 15182893 and gcd(D, carry(e, 3)) == 1669
         and max(xs)*7955 == min(xs)*28373 and max(xs) < 4*min(xs),
         'ratio-four small-content extrapolation fails')
    print('Checked all control windows and corrected arithmetic counterexamples.', flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
