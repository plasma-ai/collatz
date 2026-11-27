"""Replay the band-renewal certificates and the scoped finite first tests.

Run from the repository root with uv run --no-sync python <this path>.
Exact checks: Base(8); FF(9,9/8) with its full positive-operator tail;
three delayed reset boundaries and preceding windows; the 63728127 clock
counterexample; guarded shorter-clock capacities; shallow coalescence bounds;
and complete merged histograms for K=30,...,36 and 12 future steps. The full
run rebuilds each histogram and compares it with the retained exact input.
No cached success is accepted. Python checks remain active under -O.

Floating Fourier and coalescence calculations are explicitly diagnostic.
They certify no infinite supplier. Full run: sequential, single threaded,
under 3 GiB, normally several minutes; requires a C++17 compiler and numpy.
--quick omits the seven large histograms and floating diagnostics; it still
replays all other exact finite certificates and the direct K=12,M=8 check.
Only ignored output/ is written. No Lean or external service is used.
"""

import json
import os
from fractions import Fraction as F
from pathlib import Path
import shutil
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    args = evidence_parser(__doc__).parse_args()
    out = HERE / 'output'
    out.mkdir(exist_ok=True)
    checker = Checker()
    data = {}
    env = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1')
    flags = ['-O'] if sys.flags.optimize else []

    def run(name, argv):
        try:
            with (out / (name + '.log')).open('w') as log:
                subprocess.run(argv, check=True, stdout=log,
                               stderr=subprocess.STDOUT, env=env)
            return True
        except Exception as exc:
            checker.check(name + ' completed', False, str(exc))
            return False

    exact = ('base_certificate', 'predecessor_capacity', 'coalescence_bound',
             'coalescence_certificate', 'reset_certificate', 'delayed_reset_controls')
    for name in exact:
        if run(name, [sys.executable, *flags, str(HERE / 'util' / (name + '.py')), str(out)]):
            data[name] = json.loads((out / (name + '.json')).read_text())
            checker.check(name + ' exact obligations', True)
    if len(data) != len(exact):
        return checker.finish()

    try:
        checker.check('Base(8): every band and complete two-phase tails',
            [r['max_hit'] for r in data['base_certificate']]
            == [0, 5, 11, 13, 70, 71, 75, 81, 91])
        cap = data['predecessor_capacity']
        checker.check('shorter-clock guarded inverse domain',
            [r['K'] for r in cap] == [1, 2, 4, 8, 9, 12, 16, 20, 24, 28, 32]
            and all(F(r['best_ratio_fourth']) == F(1, 24) for r in cap))
        ff = data['coalescence_certificate']
        checker.check('FF(9,9/8): full comparator support and boundary',
            ff['K'] == 9 and ff['future_boundary'] == 103
            and ff['comparison_sources'] == 49149
            and ff['compared_destination_bands'] == [0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15]
            and sorted(r['x'] for r in ff['pointwise_boundary']) == [1, 2]
            and all(8*r['lhs_upper_numerator'] <= 9*r['rhs_lower_denominator']
                    for r in ff['pointwise_boundary']))
        resets = data['reset_certificate']
        checker.check('three reset certificates retain noncycle images',
            [(r['K'], r['H'], r['max_image'], r['original_images_outside_cycle'])
             for r in resets] == [(9, 93, 433, 6), (12, 112, 3349, 136), (14, 141, 3644, 182)]
            and max(resets[0]['destination_bands']) <= 8
            and all(10*sum((1 << int(j))*w for j, w in r['density_numerators'].items())
                    <= 9*r['denominator'] for r in resets))
        clocks = data['delayed_reset_controls']
        witness = next(r for r in clocks['retained'] if r['E'] == 63728127)
        checker.check('exact high-band 11K counterexample',
            (witness['K'], witness['t'], witness['x'], witness['o'])
            == (25, 275, 8885169058, 178)
            and F(witness['fourth_num'], witness['fourth_den']) == F(3**178, 2**243)
            and 3**178 > 879**4 * 2**243)
        checker.check('no atom-level reset allowance before age 378',
            clocks['record_first_possible_reset']['t'] == 378
            and clocks['moving_tested_K'] == [9, 256]
            and clocks['moving_violations'] == [])
        checker.check('native minus expanding cycle and native five free-band loss',
            [(3*5-1)//2, (3*7-1)//2, 10//2] == [7, 10, 5]
            and F(3, 2)**2 * F(1, 2) == F(9, 8) > 1
            and F(1, 2)*F(5, 2) == F(5, 4) > 1)
    except Exception as exc:
        checker.check('exact domain and witness validation', False, str(exc))

    compiler = shutil.which('clang++') or shutil.which('c++')
    if not checker.check('C++17 compiler available', compiler is not None):
        return checker.finish()
    binary = out / 'merged_window'
    if run('compile_merged', [compiler, '-O3', '-std=c++17',
                             str(HERE / 'util' / 'merged_window.cpp'), '-o', str(binary)]):
        domains = [(12, 8)] + ([] if args.quick else [(K, 12) for K in range(30, 37)])
        complete = True
        for K, M in domains:
            name = f'window{K}_{M}'
            ok = run(name, [str(binary), str(K), str(M), str(out / (name + '.json'))])
            if ok:
                fresh = json.loads((out / (name + '.json')).read_text())
                retained = json.loads((HERE / 'assets' / (name + '.json')).read_text())
                ok = (fresh['K'], fresh['M'], fresh['hist']) == (
                    retained['K'], retained['M'], retained['hist'])
            complete = complete and ok
            checker.check(name + ' fresh exact histogram equals retained input', ok)
        if complete and not args.quick:
            name = 'window_certificate'
            if run(name, [sys.executable, *flags, str(HERE / 'util' / (name + '.py')), str(out)]):
                rows = json.loads((out / (name + '.json')).read_text())
                checker.check('all 84 finite FF windows certified by rational enclosures',
                    [(r['K'], r['s']) for r in rows]
                    == [(K, s) for K in range(30, 37) for s in range(1, 13)])

    if not args.quick:
        for name in ('fourier_probe', 'resonance', 'ap_filter', 'signed_defect'):
            if run(name, [sys.executable, *flags, str(HERE / 'util' / (name + '.py')), str(out)]):
                checker.check(name + ' finite floating diagnostic replay (no uniform inference)', True)
        binary = out / 'coalescence'
        if run('compile_coalescence', [compiler, '-O3', '-std=c++17',
                                      str(HERE / 'util' / 'coalescence.cpp'), '-o', str(binary)]):
            for K, boundary in ((9, 103), (12, 152), (14, 179)):
                name = f'coalescence{K}'
                target = out / (name + '.jsonl')
                if run(name, [str(binary), str(K), '220', str(target)]):
                    rows = [json.loads(s) for s in target.read_text().splitlines()]
                    domination = next(r['t'] for r in rows if r['pointwise_ratio'] <= r['A'])
                    cycle = next(r['t'] for r in rows if r['mu_outside_cycle'] == 0)
                    checker.check(name + ' floating first-boundary observation',
                                  domination == cycle == boundary)
    print('Coverage: reduced exact domain' if args.quick else 'Coverage: full declared domain')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
