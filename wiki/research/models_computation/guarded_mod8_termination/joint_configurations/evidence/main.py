"""Recompute the finite evidence for L1221--L1226 and their scoped diagnostics.

From the repository root:
uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/joint_configurations/evidence/main.py

Exact coverage: seven reader quotients through eight digits, a length-mixture
counterexample, reset and Rees matrix paths, Gaussian-integer Fourier identities,
identity-reader loops, complete K=6 and K=8 rational-tail counts, the actual
S3 x Aff(9) counts, bounded-killed sums and max-plus periodic rates. Three
seeded finite rate samples are diagnostics, not bounds on the limiting iid rate.
Expected full runtime: under five minutes; under 2 GiB resident memory, one thread.
--quick omits K=8 period sweeps and max-plus rate probes and says so explicitly.
Dependencies: repository Python environment and NumPy. No network, SAT or Lean.
Asymptotic and universal conclusions require the retained mathematical proofs.
"""
from fractions import Fraction
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

import group_words
import rate_checks
import reader_checks
import rees_crossings
import rees_phase
import wall_words


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    expected = json.loads((HERE / 'assets/reference_tables.json').read_text())
    inputs = json.loads((HERE / 'assets/inputs.json').read_text())
    checker.check('declared complete wall and window domains',
                  [w['K'] for w in inputs['walls']] == [6,8]
                  and inputs['window_lengths'] == list(range(1,11)))
    checker.check('declared arithmetic progression sample domain',
                  inputs['phase_sample'] == dict(M=7,Vmin=2**16,Vmax=2**17))

    def check_run(label, key, function):
        try:
            value = function()
            (output / f'{key}.json').write_text(json.dumps(value, indent=2)+'\n')
            checker.check(label, value == expected[key])
            return value
        except (ArithmeticError, OSError, ValueError, TypeError, IndexError) as error:
            checker.check(label, False, str(error))
            return None

    print('SCOPE: regenerated finite witnesses and exact tables; no proof of the Collatz target.')
    check_run('seven quotients, length-mixture witness, reset paths and unit centers',
              'reader', reader_checks.small)
    check_run('Rees transformations, exact signed Fourier identities and fixed AP sample',
              'phase', rees_phase.basic)
    check_run('all 11774 Rees/S3/Rees path factorizations and identity-reader loops',
              'crossings', rees_crossings.small)

    for row in inputs['cycles']:
        a, c, values = row['multiplier'], row['offset'], row['values']
        images = [(a*x+c)//2 if x % 2 else x//2 for x in values]
        checker.check(f'positive cyclic control {a}x{c:+}',
                      min(values) > 0 and images == values[1:]+values[:1])
        parities = [x % 2 for x in values]
        checker.check(f'control {a}x{c:+} has no cyclic 111 parity block',
                      all(sum((parities+parities)[i:i+3]) < 3 for i in range(len(values))))

    for wall in inputs['walls']:
        k = wall['K']
        sigma, ones, m, b, d = wall_words.wall_constants(k)
        checker.check(f'exact affine wall parameters K={k}',
                      (ones,m,b,d) == (wall['k'],wall['m'],wall['b'],wall['D'])
                      and '111' not in sigma+sigma and d > 0)
        if args.quick and k == 8:
            print('QUICK: skipping K=8 complete period and joint modulo-nine sweeps.')
            continue
        check_run(f'complete bounded-killed and zero-run-square sums K={k}',
                  f'killed_{k}', lambda: reader_checks.tail(k, wall['period']))
        windows = check_run(f'complete Rees window inequalities K={k}, lengths 1..10',
                            f'windows_{k}', lambda: rees_crossings.windows(k))
        if windows is not None:
            retained = json.loads((HERE / f'assets/window_counts_k{k}.json').read_text())
            previous = None
            for ell in inputs['window_lengths']:
                fresh = json.loads((output / f'window_counts_K{k}_ell{ell}.json').read_text())
                checker.check(f'every decorated count K={k}, ell={ell}',
                              fresh == retained[str(ell)] and sum(fresh) == windows['joint_period'])
                if previous is not None:
                    marginal = [fresh[2*i]+fresh[2*i+1] for i in range(len(previous))]
                    checker.check(f'window marginal consistency K={k}, ell={ell}', marginal == previous)
                previous = fresh

    if not args.quick:
        def joint_mod9():
            word, _ = reader_checks.make_tail(8, inputs['walls'][1]['period'])
            a0 = tuple(2*x % 9 for x in range(9))
            a1 = tuple((2*x+1) % 9 for x in range(9))
            generators = [(1,0,2)+tuple(3+x for x in a0),
                          (1,2,0)+tuple(3+x for x in a1)]
            value, counts = group_words.analyse(generators, word, 26.944, 26,
                                                'S3 x Aff9, actual K8 tail')
            margin = Fraction(26944,1000*648)-26*Fraction(value['max_count'], value['total'])
            if margin <= 0:
                raise ValueError('nonpositive exact joint modulo-nine bracket')
            value['margin_lower'], value['counts'] = str(margin), counts.tolist()
            return value
        check_run('complete actual S3 x Aff(9) period and exact positive bracket',
                  'joint_mod9', joint_mod9)
        rates = check_run('exact periodic arctic rates and three specified finite iid samples',
                          'rates', rate_checks.run)
        if rates is not None:
            checker.check('finite sample length and seeds match the retained domain',
                          inputs['rate_sample'] == dict(length=262144, seeds=[0,1,2]))
    else:
        print('QUICK: skipping the max-plus periodic and sampled-rate probes.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
