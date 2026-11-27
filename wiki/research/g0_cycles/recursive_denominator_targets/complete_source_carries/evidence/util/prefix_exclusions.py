"""Uniform arbitrary-negative-prefix exclusion and positive-block cap repair."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json
import sys

HERE = Path(__file__).resolve().parents[1]/'output'
sys.path.insert(0,str(Path(__file__).resolve().parent))
from return_dictionaries import data,require,values,root,rank

S1,S2,S4=(1,1,2),(1,1,2,2),(1,1,2,2,2,2)


def stopping_path(seed):
    x=seed
    out=[x]
    while x!=1:
        require(len(out)<10000,'finite stopping certificate limit, no verdict')
        z=3*x+1
        x=z//(z & -z)
        out.append(x)
    return out


def main():
    # rho(S2)^2*rho(S4)<1 proves the number of short blocks is <2n.
    require(2**22<3**14,'exact short-block count bound')
    require(3*3**84>520*(14*14)**14*(2360*14+3315),'n14 determinant tail base')
    require(3**6*14**15>15**15,'tail ratio increasing from n14')
    rows=[]
    total=0
    for n in range(1,14):
        checked=0
        min_ratio=None
        nv,rem=divmod(1105*(2**(10*n)-3**(6*n)),295)
        require(rem==0,'literal positive-power numerator')
        # Monotone source slope pruning is exact: every appended short block
        # lowers rho(P), so a failed positive test cannot regain positivity.
        stack=[((),0,0,0)]
        while stack:
            tokens,kp,ap,np=stack.pop()
            for j,s in enumerate((S1,S2)):
                ks,ass,ns,_=data(s)
                kk,aa=kp+ks,ap+ass
                if 2**(aa+10*n)<=3**(kk+6*n):
                    continue
                nnew=3**ks*np+2**ap*ns
                ts=tokens+(j,)
                d=2**(aa+10*n)-3**(kk+6*n)
                rr=295*nnew-1105*(2**aa-3**kk)
                require(rr>0,'nonzero complete-prefix determinant')
                whole_n=3**(6*n)*nnew+2**aa*nv
                require(295*whole_n-1105*d==3**(6*n)*rr,'entire source determinant transport')
                require(rr%d!=0,'no ordinary source in exact finite remainder')
                require(whole_n%d!=0,'independent full ordinary divisor test')
                require(len(ts)<2*n,'strict number-of-short-block bound')
                rat=F(d,rr)
                min_ratio=rat if min_ratio is None else min(min_ratio,rat)
                checked+=1
                stack.append((ts,kk,aa,nnew))
        rows.append({'n':n,'positive_prefixes':checked,'smallest_D_over_R':str(min_ratio)})
        total+=checked
    u=(0,0,1,2,2,2,2)
    v=(0,1,0,2,2,2,2)
    ss=(S1,S2,S4)
    ws=[sum((ss[j] for j in z),()) for z in (u,v)]
    bounds=[F(data(w)[2],data(w)[3]) for w in ws]
    bound=max(bounds)
    cap=bound.numerator//bound.denominator
    require(cap==57,'two-block convex bound')
    paths={seed:stopping_path(seed) for seed in range(1,cap+1,2)}
    out={'negative_prefix_finite_remainder':rows,'positive_prefixes_checked':total,
         'tail_nstar':14,'bad_positive_blocks':ws,'boundary_fixed_points':list(map(str,bounds)),
         'integer_boundary_cap':cap,'odd_stopping_paths':paths}
    (HERE/'prefix_exclusions.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'positive_prefixes_checked':total,'nstar':14,
                      'by_n':[r['positive_prefixes'] for r in rows],
                      'bad_block_boundary_cap':cap,'stopping_certificates':len(paths),
                      'maximum_odd_stopping_steps':max(len(p)-1 for p in paths.values())},indent=2))


if __name__=='__main__':
    main()
