"""Exact complete-conductor identities, a compact rational counterexample,
and bounded tests of the sum-height supplier.

Default: 1209 positive rational denominator tests and three controls;
2000 second-implementation literal affine tests; 2068 noncommutative
mechanical-word comparisons; the complete compact H42 certificate; fixed
sum graphs for H=2..12; sum cycles reached from odd S<=8(2^H+1), H=2..20;
and ten finite searches from every odd S<=20000000 with their derived
period bounds. --quick omits the last two search domains, but replays
the retained cycles without claiming their completeness. Python integers
and fractions are exact. The C++17 traversal checks uint64 overflow and
path limits, and refuses unresolved starts. Usually a few minutes, within
4 GiB; requires an installed C++ compiler for the default full check.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence/main.py

Universal statements rely on the prose proofs. Finite success does not
prove SH, SC, E_min, convergence, or an unbounded period estimate.
"""

import json
from fractions import Fraction
from math import gcd
from pathlib import Path
import shutil
import subprocess
import sys

from tools import Checker, evidence_parser


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here / 'util'))
    import balanced_kernel
    import check_links
    import kernel_grid
    import period_bounds
    import press_controls
    import sum_cycles

    checker = Checker()
    out = here / 'output'
    out.mkdir(exist_ok=True)
    report = {}
    kernel = report['kernel'] = kernel_grid.main()
    checker.check('full and separate plane denominators at every cut',
                  kernel['counts'] == {'3,1': 400, '3,-1': 1, '5,1': 394,
                                       '3,59': 400, '3,-1,chosen': 14})
    affine = report['affine'] = check_links.main()
    checker.check('second affine construction, full literal phases and controls',
                  affine['random_cases'] == 2000
                  and affine['forcing59']['integral']
                  and affine['mixed_order']['first'] == ['17803', '19'])
    balanced = report['balanced'] = balanced_kernel.main()
    witness = json.loads((here / 'assets/balanced_witness.json').read_text())
    canonical = json.loads(json.dumps(balanced))
    checker.check('all exact fields of the compact H42 witness recomputed',
                  all(canonical[k] == v for k, v in witness.items()))
    checker.check('2068 ordered products and three literal small-word comparisons',
                  balanced['mechanical_product_tests'] == 2068
                  and [x['r'] for x in balanced['small_bound_tests']] == [17, 31, 127])
    controls = report['weaker_controls'] = press_controls.main()
    checker.check('coarse guards do not replace actual conductors',
                  controls['sum'][0]['actual_denominator'] == 1760063159
                  and controls['paired']['K'] == 166
                  and controls['paired']['A'] == 266
                  and controls['paired']['sum_denominator'] > 1
                  and controls['paired']['difference_denominator'] > 1)

    # Only the new normalization arithmetic is checked here. The long
    # H31 orbit and its K=M/(B-1) identity remain the cited held premises.
    h, t, a = 31, 11545611, 23091106
    B = 1 << h
    gd = gcd(pow(2, a, B+1)-pow(3, t, B+1), B+1)
    gm = gcd(pow(2, a, B-1)+pow(3, t, B-1), B-1)
    checker.check('H31 normalization J=1, v=1/D conditional on the held kernel',
                  gd == 1 and gm == B-1 and t % 3 == 0
                  and a > 5*(t//3) and 27 < 32)
    report['H31'] = dict(H=h, t=t, a=a, gd=gd, gm=gm,
                         premise='Held K=M/(B-1); long orbit not replayed here.',
                         J=1, v='1/D', residual_sum_guard=False)

    graphs = report['fixed_sum_graphs'] = sum_cycles.main()
    checker.check('complete fixed-loop state sets and circuit transitions',
                  not any(x['unresolved'] for x in graphs)
                  and sum(y['graph']['states'] for x in graphs for y in x['cycles']) == 29
                  and sum(y['graph']['edges'] for x in graphs for y in x['cycles']) == 0)
    margins = [z for x in graphs for y in x['cycles'] for z in y['marginals']]
    checker.check('inconclusive joint-residue domain is reproduced exactly',
                  len(margins) == 8 and sum(x['words'] for x in margins) == 1574
                  and sum(x['primitive_words'] for x in margins) == 1566
                  and not any(x['joint'] for x in margins)
                  and all(x['minimum'] == 1 for x in margins))

    cases = json.loads((here / 'assets/period_cases.json').read_text())
    for row in cases:
        h = row['H']
        f = (1 << h) + 1
        for cycle in row['cycles']:
            values, word = cycle['values'], cycle['word']
            checker.check(f'retained actual sum cycle H={h}, minimum={min(values)}',
                          min(values) == values[0] > f
                          and len(set(values)) == len(values) == len(word)
                          and f//gcd(f, values[0]) == cycle['denominator'] > 1
                          and max(word) <= h
                          and all((3*x+f) == (1 << alpha)*y
                                  for x, y, alpha in zip(values, values[1:]+values[:1], word)))

    if args.quick:
        print('REDUCED COVERAGE: omitting the H<=20 seed scan and ten 20-million seed scans.')
    else:
        sh_rows = []
        for h in range(2, 21):
            f = (1 << h) + 1
            cycles, unresolved, visited = sum_cycles.sum_cycles(h)
            above = []
            for cyc in cycles:
                delta = f//gcd(f, cyc[0])
                if cyc[0] > f and delta > 1:
                    word = [sum_cycles.val2(3*x+f) for x in cyc]
                    above.append(dict(values=cyc, word=word, delta=delta))
            checker.check(f'all specified H={h} starts resolved; SH checked in its domain',
                          not unresolved and (h == 2 or all(max(x['word']) <= h for x in above)))
            sh_rows.append(dict(H=h, seed_bound=8*f, visited=visited,
                                cycles=len(cycles), above=above))
        report['SH_first_test'] = sh_rows
        checker.check('first-test scope: 275 cycles, 21 above one, 19 at H>=3',
                      sum(x['cycles'] for x in sh_rows) == 275
                      and sum(len(x['above']) for x in sh_rows) == 21
                      and sum(len(x['above']) for x in sh_rows if x['H'] >= 3) == 19)

        compiler = shutil.which('c++')
        if compiler is None:
            raise RuntimeError('The full finite search requires an installed C++17 compiler')
        binary = out / 'sum_cycles'
        subprocess.run([compiler, '-O2', '-std=c++17', str(here / 'util/sum_deep.cpp'),
                        '-o', str(binary)], check=True)
        derived = []
        for expected in cases:
            h = expected['H']
            run = subprocess.run([str(binary), str(h), '20000000', '3'],
                                 capture_output=True, text=True, check=True)
            # Read only this fresh process's output, never a saved success log.
            actual = dict(H=h, **period_bounds.verify_report(h, run.stdout),
                          **period_bounds.first_uncovered(h))
            checker.check(f'fresh complete seed search and bounded-period reduction H={h}',
                          actual == expected)
            derived.append(actual)
        report['bounded_periods'] = derived

    (out / 'results.json').write_text(json.dumps(report, indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
