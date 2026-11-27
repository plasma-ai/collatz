# ruff: noqa: E402
"""Rebuild L10289 finite signs and the linked finite-word source controls.

From the repository root: uv run --no-sync python -O <this file>.
Inputs: explicit sources, cuts and grids below and in util/; no saved output.
Arithmetic: exact integers/rationals, 100-bit Arb input enclosures, and
binary64 round-to-nearest operations/square root as proved in _proof.md.
Dependencies: tools, NumPy and python-flint from the repository environment.
Runtime normally under a minute; --quick keeps full coverage.
Infinite cycle limits and probability lower bounds have separate proofs.
These finite checks establish no original-source supplier or independent tier.
"""
import json
import sys
from pathlib import Path
from fractions import Fraction as Q
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import certificate
import orbits
import source_checks


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--outdir', type=Path, default=HERE / 'output')
    args = parser.parse_args()
    checker = Checker()
    records = {}
    try:
        records['finite_controls'] = source_checks.collect()
        data = records['finite_controls']
        checker.check('rational full-pd curvature regression',
                      data['full_pd_absorption']['certified_margin'] == '2/5')
        checker.check('source-sensitive weights and collision-free lift',
                      data['lift_weights']['W_source_density'] == 21 and
                      data['lift_weights']['W_lift_density'] == 24 and
                      data['long_lift']['P'] == 0)
        checker.check('exact run-state probability and independent calibration',
                      data['dp_bruteforce_checks'] == 4 and
                      all(Q(r['lower']) <= Q(r['upper']) for rows in data['pd_probabilities'].values() for r in rows) and
                      all(Q(rows[-1]['lower']) > 0 for rows in data['pd_probabilities'].values()))
        for source in (1,27,256,85):
            states, terminal = orbits.complete(source)
            # Extend the period so both named cuts are explicit original cuts.
            states += states[terminal:] * 4
            ds, shallow = orbits.full_pd_flags(states, terminal)
            checker.check('complete shallow cuts4,6 on source'+str(source), shallow[4] and shallow[6])
        xs, cycle = orbits.complete(10075)
        depths, flags = orbits.full_pd_flags(xs, cycle)
        row = dict(t=0, g=29, h=24)
        word = orbits.word_equation(xs, row)
        checker.check('completed source10075 full-pd collision',
                      len(xs) == 62 and flags[0] and depths[0] == 2 and
                      [xs[t] for t in (0,24,29,53)] == [10075,2875,7280,80] and
                      word == dict(D=-8155476229523, Num=-82166423012444225))
        records['collision_witness'] = dict(source=10075, states=xs, cycle=cycle, depths=depths, word=word)
        records['haar_certificate'] = certificate.collect()
        cert = records['haar_certificate']
        err = Q(cert['quadrature_error']) + Q(cert['arithmetic_error'])
        checker.check('certified original Haar normalization comparison',
                      Q(cert['normalization_minus_curvature']) + err < -Q(1,5))
        checker.check('certified positive signed remainder',
                      Q(cert['antisymmetric_flux']) - err > Q(1,25))
        # Retained finite census: it is not a divergent-orbit inference.
        configs = [(27,3,1,10000,True,71,36),
                   (27,3,1,130,False,130,26597),
                   (2**60-1,3,1,10000,True,551,41),
                   ((4**30-1)//3,3,1,10000,True,61,0),
                   (10**40+7,3,1,10000,True,646,27),
                   (7,5,1,600,True,600,0),
                   (5,3,-1,120,False,120,152880)]
        census = []
        for n,a,c,cap,stop,want_n,want_p in configs:
            seq, seen, x = [], set(), n
            while len(seq)<cap and (not stop or x not in seen):
                seen.add(x)
                seq.append(x)
                x=orbits.step(x,a,c)
            rows=orbits.collisions(seq)
            checker.check('finite census '+str((n,a,c,cap)), len(seq)==want_n and len(rows)==want_p)
            census.append(dict(source=n,a=a,c=c,N=len(seq),P=len(rows)))
        records['finite_census'] = census
    except Exception as exc:
        checker.check('evidence completed with all guards active', False, repr(exc))
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir / 'results.json').write_text(json.dumps(records,indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
