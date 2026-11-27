"""Exact checks for the integer-cycle-divisibility arguments.

From the repository root:
uv run --no-sync python wiki/research/g0_cycles/integer_cycle_divisibility/evidence/main.py

Default runs all sections, using integers, rational numbers, exact integer
roots and SymPy resultants. --quick has the same coverage. --section selects
the explicitly named subtheorem. Runtime is normally a few minutes, chiefly
the complete two-arc census and small direct crosschecks. No result is
inferred from cached output; each leg recomputes its inputs and obligations.
The uniform deductions and the published Rhin input are in the proof pages.
Outputs are disposable and confined to evidence/output. Guards remain active
under python -O. A malformed word, failed identity, missed finite remainder,
or changed control value makes the entry point exit nonzero.
"""

import contextlib
import importlib
import json
import math
from fractions import Fraction as F
from pathlib import Path
import sys
import traceback

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE / 'util'))


def require(test, detail):
    if not test:
        raise ValueError(detail)


def transforms():
    module = importlib.import_module('transforms')
    result = module.census(14)
    require(result['counts']==dict(words=8746,positive=5800,negative=2946,
                                  heads=60744,positive_integer=0,negative_integer=9),
            'Coprime word domain or head coverage changed')
    result = module.all_cells(14)
    require(result['counts']==dict(words=16356,heads=114570,noncoprime_words=7610,
                                  paired_recoveries=3308),
            'All-cell domain or paired recovery coverage changed')
    module.controls()
    module.bounds()


def blocks():
    result = importlib.import_module('block_calibration').main()
    require(result['nonunit_blocks']==7136 and result['modular_candidates']==1,
            'Block coverage or modular solutions changed')
    require(result['floor']==dict(starts=1024,distinct_steps=1658,largest=125252),
            'Convergence-floor trajectories changed')


def shell():
    module = importlib.import_module('shell_reconstruction')
    cells = module.exceptional_cells()
    require(cells==[(5,3,5),(8,5,13),(11,7,-139),(19,12,-7153)],
            'Exceptional-cell reduction changed')
    exceptions = [dict(A=A,K=K,Delta=D,admissible=count,invalid_hits=hits)
                  for A,K,D in cells
                  for count,hits in [module.one_arcs(A,K)]]
    counts = [row['admissible'] for row in exceptions]
    require(counts==[4,10,18,53], 'Exceptional arc coverage changed')
    (HERE/'output'/'shell_exact.json').write_text(
        json.dumps(dict(exceptions=exceptions),indent=2)+'\n')
    for A in range(3,36):
        for K in range(2,A):
            if K<A<2*K and math.gcd(A,K)==1 and abs(2**A-3**K)>1:
                module.one_arcs(A,K)
    module.two_arcs_small()


def two_arc():
    result = importlib.import_module('two_arc_census').main()
    require((result['near_cells'],result['far_cells'],result['pairs'],
             result['modular_hits'],result['legal_hits'])==(312,57,13489294,0,0),
            'Complete two-arc remainder changed')
    importlib.import_module('finite_crosscheck').main()


def witnesses():
    import sympy as sp
    w = importlib.import_module('word_arithmetic')
    A,K,qs = 13,8,(0,1,2,3,4,6,8,9)
    D,rr = 2**A-3**K,w.rho(A,qs)
    orbit = w.orbit(A,qs)
    require((D,rr,orbit[0])==(1631,7553,F(1079,233)), 'Norm-converse word changed')
    N = w.multiscale_norm(A,qs,1,0)
    require(N==380023 and N%D==0 and rr%D!=0, 'Norm-converse witness failed')
    coeff = (2,4,2,8,2,2,4,1)
    poly = lambda x:sum(c*pow(x,i,233) for i,c in enumerate(coeff))%233
    require(pow(122,8,233)==2 and pow(122,13,233)==3 and poly(122)!=0,
            'Selected conductor prime was lost in the wrong place')
    require(pow(111,8,233)==2 and poly(111)==0, 'Other norm prime missing')
    original_coeff=[0]*K
    for i,q in enumerate(qs):
        e=A*(K-1-i)+K*q
        original_coeff[e%K]+=2**(e//K)
    require(original_coeff==[256*c for c in coeff],
            'The selected-prime polynomial is not the normalized word')

    A,K,qs = 10,6,tuple(range(6))
    orbit = w.orbit(A,qs)
    eta = [F(0)]*K
    for i,q in enumerate(qs):
        e = A*(K-1-i)+K*q
        eta[e%K] += orbit[q]*2**(e//K)
    require(orbit[0]==F(133,59) and eta==[1568,0,1216,0,992,0],
            'Noncoprime grouped-coordinate witness failed')
    X=sp.Symbol('X')
    xi=sum(X**(A*(K-1-i)+K*q) for i,q in enumerate(qs))
    quotient=sum(int(c)*X**i for i,c in enumerate(eta))
    require(sp.rem(xi-(X**A-3)*quotient,X**K-2)==0, 'Grouped field identity failed')

    A,K,qs = 13,8,(0,1,2,3,4,7,9,11)
    orbit = w.orbit(A,qs)
    ys = [orbit[q] for q in qs]
    coeff=[0]*K
    for i,q in enumerate(qs):
        e=A*(K-1-i)+K*q
        coeff[e%K]+=2**(e//K)
    N=w.sfree(sp.resultant(X**K-2,sum(c*X**i for i,c in enumerate(coeff)),X),primes=(2,))
    require(N==1217<1631 and max(ys)/min(ys)==F(59443,10433)>4,
            'Wide-spread exact norm exclusion failed')

    require(w.multiscale_norm(8,tuple(range(5)),1,0)==2401,
            'Original representative norm changed')
    require(w.rho(8,tuple(range(5)))==211 and 211%13==3 and w.sfree(3)==1,
            'Degree-one remainder witness failed')
    for p in range(1,10):
        for q in range(1,10):
            gaps=[3]*p+[1]*q
            qs=[0]
            for gap in gaps[:-1]:
                qs.append(qs[-1]+gap)
            D=2**sum(gaps)-3**len(gaps)
            rr=w.rho(sum(gaps),qs)
            require(5*rr-D==6*8**p*(3**q-2**q), 'Forward residual identity failed')
    require((2**5-3**3, w.rho(5,(0,3,4)))==(5,49),
            'Forward residual converse control changed')
    require(math.gcd(3433,1805)==1 and math.gcd(5,1805)==5 and 5**5>1805,
            'Nonunit scalar residual control changed')
    require((3*1+1)*3-6*2==0 and 27-6*9*2+4*3*8+2*32==79!=47,
            'The local false-Q control changed')
    t=importlib.import_module('transforms')
    mixed=t.data(9,tuple(range(5)))
    require(mixed['scale']==4 and
            [F(x) for x in mixed['transformed_odd']]==
            [F(x,269) for x in (-116,364,542,541,473)] and
            all(F(y)>0 for y in mixed['odd']),
            'The positivity-preservation control changed')
    lost=t.all_cell_data(55,tuple(range(32))+(34,),h_override=26)
    recovered=t.all_cell_data(55,tuple(range(32))+(34,),h_override=29)
    require(lost['Delta']==30469736452408445 and
            lost['rho']==5559064861522819 and
            math.gcd(lost['rho'],lost['Delta'])==1 and
            lost['scale']==1048576 and
            F(lost['Q'])==F(-1160346324254317674496,1324771150104715) and
            F(recovered['Q']).denominator==lost['Delta'],
            'The stated factor-23 witness or its repair changed')
    w.probe_control()


def presentations():
    rows=importlib.import_module('word_arithmetic').probe_scales()
    require(len(rows)==26 and len({(row['A'],row['K']) for row in rows})==5,
            'Multiscale sample coverage changed')
    require(all(row['scale_count']==9 and row['baseline']==row['best'][0]
                for row in rows),
            'The original presentation no longer attains the finite sample minimum')


def geometry():
    module = importlib.import_module('operation_checks')
    module.near_checks()
    base = module.repair_controls()['base_censuses']
    require([row['count'] for row in base] == [6,35], 'Base-cell domain changed')
    require(base[1]['m_values'] == [1,2,3], 'The m=3 base words were lost')
    result = module.all_cell_positivity()
    require(result['totals'] == dict(words=1299,noncoprime_words=867,
            near_words=99,near_noncoprime_words=87,positive_coordinates=2142),
            'All-cell sample coverage changed')


def three_block():
    result = importlib.import_module('operation_checks').triple_checks()
    require(result['finite_remainder_words'] == 152683 and result['integral'] == [],
            'The complete three-block remainder changed')
    require(result['convergence_floor'] == dict(starts=1024,distinct_steps=1658,largest=125252),
            'The small-start convergence proof changed')
    require(result['random_identity_checks'] == 3000, 'Three-block identity sample changed')


def residuals():
    module = importlib.import_module('paired_residuals')
    require(module.identity_checks() == 2000, 'Residual identity coverage changed')
    adaptive = module.adaptive_checks()
    require(adaptive['unit_offset_starts'] == 1023, 'Adaptive integer domain changed')
    require(len(module.retained_controls()) == 5, 'A retained witness event was omitted')
    controls = importlib.import_module('operation_checks').residual_and_affine_controls()
    require(len(controls['affine_cycles']) == 8, 'A signed or multiplier control was omitted')


def spacing():
    importlib.import_module('spacing_controls').main()


def main():
    parser = evidence_parser(__doc__)
    legs = dict(transforms=transforms,blocks=blocks,shell=shell,
                two_arc=two_arc,witnesses=witnesses,presentations=presentations,
                geometry=geometry,three_block=three_block,residuals=residuals,
                spacing=spacing)
    parser.add_argument('--section', choices=['all',*legs],default='all')
    args = parser.parse_args()
    checks = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    for name,run in legs.items():
        if args.section not in ('all',name):
            continue
        with (output / (name+'.txt')).open('w') as log:
            try:
                with contextlib.redirect_stdout(log):
                    run()
            except Exception:
                detail = traceback.format_exc()
                log.write(detail)
                checks.check(name+' exact obligations',False,detail)
            else:
                checks.check(name+' exact obligations',True)
    return checks.finish()


if __name__=='__main__':
    raise SystemExit(main())
