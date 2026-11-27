# evidence: full
"""Rebuild complete module, character and positive-image finite certificates.

The default domain is all four integral module completions, 168 small
complete characters, three generic restriction controls, nine staircase
classes, eleven reset/integer character classes, all retained full phase
and short-span comparisons, seven seed-free positive-image constructions
and witnesses, three cycle controls, and six fixed-grade row failures or
repairs. Integer and rational arithmetic uses python-flint and the declared
in-tree contact and exact-CVP helpers. Allow four GiB and several minutes.
No finite table proves the missing arbitrary-actual-H1 height estimate.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/module_images/evidence/main.py
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import json
import math
import sys

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE / 'util'))
sys.set_int_max_str_digits(0)
from tools import Checker, evidence_parser
from core import A, H, S
from flint import fmpq, fmpq_poly
import modules
import classes
import sources
import suppliers


def verify_witness(record, cs):
    """Check stored coefficients by direct sums, independently of lattice reduction."""
    n,N,m = (record[k] for k in ('n','N','m'))
    witness=record['best'];co=witness['coefficients']
    S.require(len(co)==2*n+1 and all(isinstance(x,int) for x in co), 'complete integral coefficient vector')
    q,r=co[:n+1],co[n+1:]
    S.require(any(q), 'nonzero denominator polynomial')
    for i in range(N):
        residual=sum(q[j]*cs[i-j] for j in range(min(n,i)+1))-(r[i] if i<n else 0)
        S.require(residual==0, 'every original contact coefficient vanishes')
    aa=sum(x*(1<<j)*m**(n-j) for j,x in enumerate(q))
    bb=sum(x*(1<<j)*m**(n-j) for j,x in enumerate(r))
    g=math.gcd(aa,bb)
    S.require(g>0 and g==witness['complete_image_content'], 'complete original image gcd')
    a,b=aa//g,bb//g
    if a+b<0:a,b=-a,-b
    S.require([a,b]==witness['primitive_image'] and a>=0 and b>=0 and a+b>0,
              'exact nonzero primitive positive image')
    support=[(k,A.valuation(c,2)) for k,c in enumerate(cs) if c]
    S.require(all(support[i+1][1]>support[i][1] for i in range(len(support)-1)),
              'literal even-block binary orders increase')
    def tail(L):
        terms=[]
        for j,x in enumerate(q):
            if x:
                k,e=next((k,e) for k,e in support if k>=L-j)
                terms.append(j+A.valuation(x,2)+k+e)
        return min(terms)
    T=tail(N)
    S.require(T==witness['raw_value_lower'], 'prefix-only valuation certificate')
    margin=T-A.valuation(g,2)-(a+b).bit_length()
    S.require(margin==witness['guaranteed_margin'], 'all image content and height paid')
    root=28 if record['name']=='C28' else sources.residue(cs,2500)
    if record['name']!='C28':
        S.require(T-A.valuation(g,2)<2500, 'finite seed precision exceeds the tested bound')
        replay,_=H.orbit_data(root-1,N+1)
        S.require(root>1 and replay==cs[:N+1], 'one ordinary finite realizer replays the full tested prefix')
    value=a*root+b
    S.require(value>0 and A.valuation(value,2)>=T-A.valuation(g,2), 'independent ordinary value verifies lower bound')
    # Explicit residual refinement checks cancellation without changing the source.
    for L in (N,N+1,N+8,N+32):
        terms=[tail(L)]
        for i in range(N,L):
            residual=sum(q[j]*cs[i-j] for j in range(min(n,i)+1))-(r[i] if i<n else 0)
            if residual:terms.append(i+A.valuation(residual,2))
        refined=min(terms)-A.valuation(g,2)
        S.require(A.valuation(value,2)>=refined, 'finite residual refinement is a valid bound')
    return margin


def generic_phase_controls():
    for b in (3,31,255):
        a=b+1;q=a*a+b*b
        old=H.odd_dual([1,0],[[2,0],[0,2]])
        new=H.odd_dual([1-a,a],[[2*b,-2*a]])
        S.require(old['exact_minimum'] and new['exact_minimum'], 'both generic minima complete')
        S.require(fmpq(old['minimum2'])==fmpq(1,4) and fmpq(new['minimum2'])==fmpq(1,4*q),
                  'unbounded full restriction debit')
        S.require(len([j for j in range(-b+1,b) if j%2])==b-1, 'unbounded number of cheaper odd branches')


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    checker=Checker();out=HERE/'output';out.mkdir(exist_ok=True)
    expected=json.loads((HERE/'assets/finite_cases.json').read_text())
    witnesses=json.loads((HERE/'assets/positive_witnesses.json').read_text())
    def run(label,function,*args,**kwargs):
        print('CHECK',label,flush=True)
        with redirect_stdout(StringIO()):result=function(*args,**kwargs)
        (out/f'{label}.json').write_text(json.dumps(result,indent=2)+'\n')
        return result
    def compare(row,wanted):
        S.require(all(row.get(k)==v for k,v in wanted.items()), 'declared finite clause agrees')
    try:
        for target in expected['modules']:
            got=run(f"module_{target['source']}_{target['n']}",modules.run,target['source'],target['n'],target['N'])
            compare(got,target)
        cs,pulses=sources.linear_source(2600)
        modules.module_contacts(fmpq_poly(cs),169,331)
        checker.check('complete column-dual modules and independent saturated-kernel equalities',True)

        control=run('character_controls',classes.character_controls)
        S.require(control['full_character_cases']==168, 'all small characters checked')
        generic_phase_controls()
        checker.check('entire-class character bounds, rank allowance and generic phase obstructions',True)

        F=fmpq_poly(cs);root=sources.residue(cs,2500)
        for target in expected['staircase']:
            n,N,t=(target[k] for k in ('n','N','t'))
            replay,_=H.orbit_data(root-1,N+1)
            S.require(replay==cs[:N+1], 'same ordinary finite realizer for every staircase cut')
            got=run(f'staircase_{n}_{N}',classes.endpoint,F,root,n,N,t)
            got['stage']=target['stage'];compare(got,target)
            S.require(got['dual_exact'], 'complete full odd-dual minimum')
            if (n,N)==(169,331):S.require(fmpq(got['upper2'])<1, 'exact fixed-grade complete-class failure')
        for target in expected['characters']:
            name=target['name'];n,N,t=(target[k] for k in ('n','N','t'))
            if name=='C28':coeff,_=H.orbit_data(27,100);seed=28
            else:
                _,stage,extra=name.split('_')
                coeff=sources.coefficients(lambda i:4*i+8+i*i%5,int(stage),int(extra),700)
                seed=sources.residue(coeff,650)
            got=run(f'character_{name}_{n}_{t}',classes.endpoint,fmpq_poly(coeff),seed,n,N,t)
            got['name']=name;compare(got,target)
            if name=='C28':S.require(fmpq(got['character_lower2'])<=785, 'ordinary integer ceiling')
        checker.check('staircase, reset and ordinary-integer character certificates',True)

        for field in ('phases','integer_phases'):
            for i,target in enumerate(expected[field]):
                name=target['name'];n,N,t=(target[k] for k in ('n','N','t'))
                if name=='C28':coeff,_=H.orbit_data(27,100);seed=28
                else:
                    eps=A.SOURCES[name];coeff=A.literal_source(eps,250);seed=A.fast_residue(1200,eps)
                got=run(f'{field}_{i}',classes.experiment,name,n,N,fmpq_poly(coeff),seed,t)
                compare(got,target)
        for target in expected['short_spans']:
            name=target['name'];_,stage,extra=name.split('_')
            coeff=sources.coefficients(lambda i:4*i+8+i*i%5,int(stage),int(extra),700)
            seed=sources.residue(coeff,650);n,N,t=(target[k] for k in ('n','N','t'))
            got=run(f'shortspan_{name}',classes.experiment,name,n,N,fmpq_poly(coeff),seed,t,
                    modules=False,inspect_row=classes.short_span)
            compare(got,target)
            if name=='nongeo_6_32':
                S.require(fmpq(got['old_mu2'])>2**19*fmpq(got['new_mu2']), 'literal reset squared minimum ratio exceeds 2^19')
        checker.check('full Schur phases and selected-subclass membership with exact minima',True)

        linear,_=sources.linear_source(2600);slow,_=sources.slow_source(2600)
        for target in witnesses:
            name=target['name']
            if 'best' not in target:continue
            coeff=linear if name.startswith('linear') else slow
            if name=='C28':coeff,_=H.orbit_data(27,120)
            margin=verify_witness(target,coeff)
            got=run(f'positive_{name}',suppliers.build,coeff,target['n'],target['N'])
            S.require(got['rank']==target['rank'] and got['positive_candidates']==target['positive_candidates'],
                      'full finite constructor domain and positive filter')
            S.require(got['best'] is not None and got['best']['guaranteed_margin']>=margin,
                      'seed-free construction and selection achieve the retained certificate')
            fresh=dict(got,name=name);verify_witness(fresh,coeff)
            if name=='C28':S.require(margin<=4, 'same ordinary integer consumer')
        for name,x,m,s,C in (('3x+1_cycle',1,3,1,2),('3x-1_cycle',5,3,-1,4),('5x+1_cycle',1,5,1,4)):
            coeff,_=sources.cycle_source(x,m,s,50)
            got=run(name,suppliers.build,coeff,8,14,m)
            S.require(C==(m-2)*x+s and all(a*C+b==0 for a,b in got['all_images']), 'entire cycle image is a root direction')
            S.require(got['best'] is None, 'cycle is preserved by the positive filter')
        checker.check('seven original positive witnesses, seed-free selection, residual bounds and three cycles',True)

        seed=sources.residue(linear,2500)
        for stage,extra,wanted in ((10,4,-20),(10,7,119),(12,4,-173),(12,7,81),(16,4,-823),(16,7,-123)):
            N=pulses[stage]['N']+1;n=N//2+extra
            got=run(f'row_stress_{stage}_{extra}',suppliers.measured_rows,f'linear_{stage}',linear,seed,2500,n,N)
            S.require(got['best_positive_margin']==wanted, 'finite fixed-grade basis-row failure or repair')
        checker.check('fixed-grade positive candidate failures and paid degree repairs',True)
    except Exception as exc:
        checker.check('complete declared evidence domain',False,str(exc))
        return checker.finish()
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
