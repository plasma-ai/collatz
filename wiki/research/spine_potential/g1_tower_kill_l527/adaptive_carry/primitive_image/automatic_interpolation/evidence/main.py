"""Regenerate exact finite automatic-interpolation and original-prefix evidence.

Domain and limitations are in the adjoining index. Standard-library exact
integers/fractions and python-flint rationals are used. Sigma ratios alone
are floating calibration, never certified bounds. Expected runtime: minutes.
No cached success or private paths are read; failures remain active under -O.
"""

import contextlib
import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'
sys.path.insert(0, str(HERE / 'util'))
import algebra  # noqa: E402
import calibration  # noqa: E402
import coupled  # noqa: E402
import forms  # noqa: E402
import structure  # noqa: E402
import verify_forms  # noqa: E402
import windows  # noqa: E402


def main():
    evidence_parser('Exact automatic forms, full original prefix, and finite controls.', quick=False).parse_args()
    OUT.mkdir(exist_ok=True)
    check = Checker()
    check.check('fixed-window exact coefficient certificate', 3**306 < 2**485)
    with (OUT / 'details.txt').open('w') as details, contextlib.redirect_stdout(details):
        count = calibration.run()
    check.check('arithmetic-ramp formula and denominator cases', count == 29)
    check.check('zero-deposit window identities', windows.run() == 716)
    d = forms.depths('tm',12000)
    for n in (0,12,20,40):
        clocks = forms.clocks(d,n,100)
        for precision in (100,400,1200):
            if forms.residue(clocks,1,precision) != coupled.fast_residue(clocks,1,precision):
                raise ArithmeticError('independent residue algorithms disagree')
    check.check('two residue algorithms on prescribed domains', True)
    forms.residue = coupled.fast_residue
    with (OUT / 'details.txt').open('a') as details, contextlib.redirect_stdout(details):
        direct=forms.direct_tests()
        blocks=forms.tm_blocks()
        perturb=forms.perturbative()
    for name,rows in (('direct',direct),('blocks',blocks),('perturb',perturb)):
        (OUT / f'{name}.json').write_text(json.dumps(rows,indent=2)+'\n')
    check.check('direct scalar and periodic type-II domain',len(direct)==36)
    check.check('periodic type-II samples have negative certified surplus',
                all(r['global_v'] < r['global_h_bits']-1 for r in direct if '_hp_' in r['tag']))
    check.check('grouped automatic samples have negative certified surplus',
                len(blocks)==24 and all(r['global_v'] < r['global_h_bits']-1 for r in blocks))
    check.check('AP mismatch valuations and negative certified surplus',
                len(perturb)==24 and all(r['global_v'] < r['global_h_bits']-1 for r in perturb))
    with (OUT / 'details.txt').open('a') as details, contextlib.redirect_stdout(details):
        algebra.identities()
        algebra.pullback_check()
        algebra.sigma()
        algebra.minor_content()
    sigma=json.loads((OUT/'sigma.json').read_text())
    check.check('Sigma finite coverage only',sum(r['cases'] for r in sigma)==5289)
    minors=json.loads((OUT/'minor_content.json').read_text())
    check.check('all tested automatic cofactor polynomials have gcd one',
                len(minors)==12 and all(r['common_coefficients']==[1] for r in minors if r['signed']))
    check.check('ordinary cofactor gcd degree controls',
                [r['all_cofactor_gcd_degree'] for r in minors if not r['signed']]==[1,4,10,20,35,56])
    result={'splitting_cases':structure.splitting_tests(),
            'moving_anchor_cases':structure.moving_anchor_tests(),
            'closure':structure.closure_tests()}
    (OUT/'structure.json').write_text(json.dumps(result,indent=2)+'\n')
    check.check('shifted dyadic splitting and moving anchors',
                result['splitting_cases']==6400 and result['moving_anchor_cases']==16 and len(result['closure'])==40)
    rows=[]
    for n in (12,20,40):
        for B,N in ((2,1),(2,2),(4,1),(4,2)):
            for separate in (True,False):
                rows.append(coupled.fast_coupled(d,n,B,N,separate))
    (OUT/'fast_small.json').write_text(json.dumps(rows,indent=2)+'\n')
    check.check('coupled samples have negative certified surplus',
                len(rows)==24 and all(r['global_v'] < r['global_h_bits']-1 for r in rows))
    rows=[]
    for n in (12,20,40):
        for N in (1,2,4,6):
            for multiplier in (2,3):
                rows.append(coupled.off_diagonal(d,n,4,N,multiplier*N))
    (OUT/'offdiag.json').write_text(json.dumps(rows,indent=2)+'\n')
    check.check('off-diagonal samples have negative certified surplus',
                len(rows)==24 and all(r['global_v'] < r['global_h_bits']-1 for r in rows))
    with (OUT / 'details.txt').open('a') as details, contextlib.redirect_stdout(details):
        verify_forms.main()
    verified=json.loads((OUT/'verified.json').read_text())
    check.check('separate original-x and y-prefix verification, full gcd, roots, and cycles',
                verified['original_prefix_forms']==48 and verified['control_steps']==10)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
