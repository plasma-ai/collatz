"""Reconstruct exact evidence for L1233--L1237.

From the repository root:
uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/finite_lift_comparison/evidence/main.py

Integer/rational obligations include every K6/K8 joint decoration, the four
additional walls, all 43 attained numerator cosets in the declared families,
the complete 125-word (16,25) obstruction, finite group/kernel countertests,
and the finite-state normality identities. No randomized diagnostics occur.
Dependencies: repository environment, NumPy, retained joint/reset helpers.
Expected runtime is on the order of a minute, one thread, below 5 GiB.
--quick skips the complete period reconstructions and is explicitly partial.
Universal theorems require the written arguments; no termination is certified.
"""

from contextlib import redirect_stdout
from pathlib import Path
import json
import runpy
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
UTIL = HERE / 'util'
OUTPUT = HERE / 'output'
sys.path.insert(0, str(UTIL))


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    OUTPUT.mkdir(exist_ok=True)
    inputs = json.loads((HERE / 'assets/inputs.json').read_text())

    def run(label, action):
        try:
            with (OUTPUT / 'details.txt').open('a') as details, redirect_stdout(details):
                action()
            checker.check(label, True)
        except Exception as error:
            checker.check(label, False, str(error))

    def script(name):
        runpy.run_path(str(UTIL / f'{name}.py'), run_name='__main__')

    def compare(output, asset):
        actual = json.loads((OUTPUT / output).read_text())
        expected = json.loads((HERE / 'assets' / asset).read_text())
        if actual != expected:
            raise ValueError(f'Reconstructed exact input differs: {asset}')

    (OUTPUT / 'details.txt').write_text('Fresh mathematical evidence run.\n')
    if args.quick:
        print('QUICK: complete-tail reconstruction omitted; retained count inputs only.')
        for target, source in (('joint_bracket_out.json','joint_counts.json'),
                               ('coset_bracket_counts.json','coset_counts.json'),
                               ('numerator_cosets_out.json','coset_inputs.json')):
            (OUTPUT / target).write_text((HERE / 'assets' / source).read_text())
    else:
        def joint_counts():
            import joint_bracket
            records = [joint_bracket.run(k) for k in inputs['joint_walls']]
            (OUTPUT / 'joint_bracket_out.json').write_text(json.dumps(records))
            compare('joint_bracket_out.json','joint_counts.json')
        run('complete K6/K8 joint periods and retained raw counts',joint_counts)

    run('joint laws, kernels, pooling, same-type marginals and finite counterexamples',
        lambda: script('attack_checks'))
    run('Poisson transfer, carry intervals and unit-reduction fibers',
        lambda: script('normality_checks'))

    if not args.quick:
        run('four additional guarded walls with strict bracket failures',
            lambda: script('additional_walls'))
        def numerator_inputs():
            script('numerator_cosets')
            compare('numerator_cosets_out.json','coset_inputs.json')
            actual=json.loads((OUTPUT/'numerator_cosets_out.json').read_text())
            if [[x['A'],x['B']] for x in actual] != inputs['coset_families']:
                raise ValueError('Coset family coverage differs from the declared domain')
        run('all actual numerator cosets and positive unit guard witnesses',numerator_inputs)
        def coset_counts():
            script('coset_brackets')
            compare('coset_bracket_counts.json','coset_counts.json')
        run('complete periods and strict failures for all 43 numerator cosets',coset_counts)
        run('rotation invariance, scalar recount and all 125 eligible parity words',
            lambda: script('coset_validation'))

    for control in inputs['cycles']:
        a,c,xs=control['a'],control['c'],control['values']
        images=[(a*x+c)//2 if x%2 else x//2 for x in xs]
        checker.check(f'positive cyclic control {a}x{c:+}',
                      min(xs)>0 and images==xs[1:]+xs[:1])
        bits=[x%2 for x in xs]
        checker.check(f'cyclic 111 avoidance in control {a}x{c:+}',
                      all(sum((bits+bits)[i:i+3])<3 for i in range(len(bits))))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
