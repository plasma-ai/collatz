"""Exact finite checks for mixed minors, source bounds, height spikes and root removal.

From the repository root run uv run --no-sync python PATH/evidence/main.py,
with PATH the owning repairs directory. Uses Python integers, Fraction and
python-flint, one FLINT thread. Expected runtime: about a minute, depending on
the large endpoint powers. Default is the full replay. No unbounded estimate,
independent verification, or exclusion of an infinite block class is claimed.
"""
import json
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from flint import ctx
from tools import evidence_parser

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
from checks import checker,require
import attack_tests
import native_borders
import finite_endpoints
import circulant_skew
import two_period_spike
import root_peeling
import native_root_gap
import arc_decoupling

ctx.threads=1


def read(name):
    return json.loads((HERE/'assets'/name).read_text())


def native_certificates():
    records=read('native_rows.json')
    require(len(records)==6,'two ordinary sources and four actual cycle controls')
    for rec in records:
        N,L,a,c=rec['N'],rec['L'],rec['multiplier'],rec['carry']
        b=N+1
        xs,gs,ys,ds=native_root_gap.native(rec['original'],b+L,a,c)
        for kind,witness in rec['witnesses'].items():
            if witness is None:
                continue  # No nonexistence assertion accompanies an absent witness.
            row=list(map(int,witness['row']))
            require(len(row)==N+1 and gcd(*row)==1,'primitive row with declared dimension')
            require(all(sum(row[i]*ds[k-i] for i in range(N+1))==0
                        for k in range(b,b+L)),'all original native kernel equations')
            gamma=sum(row[i]*gs[b-i] for i in range(N+1))
            source=sum(row[i]*ys[b-i] for i in range(N+1))
            point=sum((F(row[i],a**i) for i in range(N+1)),F(0))
            point_two=sum((row[i]*F(2,a)**i for i in range(N+1)),F(0))
            require(gamma==int(witness['gamma']) and source==int(witness['source']),
                    'exact native Gamma and source evaluation')
            require(point==F(witness['point']) and point_two==F(witness['point_two']),
                    'both polynomial point evaluations')
            require(sum(map(abs,row))==witness['l1'],'declared coefficient norm')
            if kind=='gamma_zero_point_nonzero':
                require(gamma==0 and point!=0,'Gamma zero does not force point zero')
            else:
                require(point==0 and gamma!=0,'point zero does not force Gamma zero')
    return records


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    results={}
    try:
        results['binary']=attack_tests.main()
        results['borders']=[native_borders.run(seed,a,c) for seed,a,c in
                           [(27,3,1),(837799,3,1),(5,3,-1),(17,3,-1),(1,5,1),(13,5,1)]]
        witness=results['borders'][0]['witness']
        require(F(witness['zeta'])==F(-12920017,8560),'ordinary27 signed interpolation witness')
        require(F(witness['output_ratio'])==F(9551,4),'ordinary27 interpolated ratio')
        cases=read('finite_cases.json')
        require(len(cases)==7,'seven exact finite endpoint certificates')
        for rec in cases:
            finite_endpoints.exact(rec['p'],rec['q'],10**rec['B_power10'],rec['N0'],rec['Ns'])
            require(rec['excluded_path_length']==2*rec['Ns'],'correct transition count')
        results['finite_cases']=cases
        results['periods']=[]
        for rec in read('periods.json'):
            result=circulant_skew.instance(rec['t'],rec)
            require(result is not None,'invertible retained circulant')
            require(result['primitive_height']==rec['primitive_height'],'primitive inverse height')
            require(result['N']==rec['N'] and result['missing_row']==rec['missing_row'],
                    'actual missing window equation')
            results['periods'].append(result)
        results['period_pairs']=[]
        for rec in read('period_pairs.json'):
            result=two_period_spike.instance(rec['u'],rec['v'],rec)
            require('nonminimal_degree' not in result,'coprime numerator and denominator')
            require(result['primitive_height']==rec['primitive_height'] and
                    result['reduction_norm']==rec['reduction_norm'],'two-period quotient height certificate')
            require(result['height_violates']==rec['height_violates'] and
                    result['repeat_below']==rec['repeat_below'],'all clauses of repeat counterexample')
            results['period_pairs'].append(result)
        results['peeling_controls']=root_peeling.crafted_peels()
        results['tiny_values']=[root_peeling.tiny_polynomial(p,q,N)
                               for p,q in [(3,2),(9,8),(243,128),(2187,2048)] for N in [8,24,96]]
        results['ceiling_rows']=[]
        for rec in read('ceiling_rows.json'):
            result=root_peeling.orbit_test(rec['N'],rec['original_row'])
            require(result['gamma']==rec['gamma'] and result['phi']==rec['phi'],
                    'retained integer ceiling row and exact small value')
            results['ceiling_rows'].append(result)
        results['native_rows']=native_certificates()
        results['arc']=arc_decoupling.run()
    except Exception as exc:
        checker.check('complete declared finite replay',False,f'{type(exc).__name__}: {exc}')
        print(f'{type(exc).__name__}: {exc}',flush=True)
    output=HERE/'output'
    output.mkdir(exist_ok=True)
    (output/'records.json').write_text(json.dumps(results,indent=2)+'\n')
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
