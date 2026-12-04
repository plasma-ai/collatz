"""Exact ordinary-height boundary refinement of the finite Green construction."""
from checks import require
from fractions import Fraction
import json
from pathlib import Path

from density import next_density

BASE = Path(__file__).resolve().parents[1] / "output"
BASE.mkdir(exist_ok=True)


def predecessors(y,H,N=11,m=3,sign=1):
    # Full ordinary integer labels survive: no target or source is reduced mod 3^k.
    a=1
    while 2**a*y<=m*H+sign:
        z=2**a*y-sign
        if z%m==0:
            n=z//m
            if N<=n<=H and n%2 and n%m:
                yield n,a
        a+=1


def experiment(m,sign,N):
    beta=Fraction(1001,1000)
    K=4
    levels=[([1],1)]
    for k in range(1,K+2):
        levels.append(next_density(m,sign,*levels[-1]))
    def h(k,n):
        a,d=levels[k]
        return Fraction(len(a)*a[n%len(a)],d)
    def G(n):
        return sum(beta**(-k)*h(k,n) for k in range(K+1))
    def P_all(n):
        return beta*(G(n)-1)+beta**(-K)*h(K+1,n)
    def P_height(n,H):
        return sum(Fraction(2*m,3**a)*G(x) for x,a in predecessors(n,H,N,m,sign))
    rows=[]
    for H in (255,1023,4095,16383):
        rows_changed=0
        largest_new_count=0
        for y in range(N,H+1,2):
            if y%m==0:
                continue
            old=list(predecessors(y,H,N,m,sign))
            new=list(predecessors(y,2*H+1,N,m,sign))
            added=[x for x in new if x not in old]
            require(len(added)<=1, 'density_boundary.py: len(added)<=1')
            largest_new_count=max(largest_new_count,len(added))
            b0=P_all(y)-P_height(y,H)
            b1=P_all(y)-P_height(y,2*H+1)
            require(b0>=b1>=0, 'density_boundary.py: b0>=b1>=0')
            require(b0-b1==sum(Fraction(2*m,3**a)*G(n) for n,a in added), 'density_boundary.py: b0-b1==sum(Fraction(2*m,3**a)*G(n) for n,a in added)')
            rows_changed+=bool(added)
        rows.append(dict(H=H,K=K,rows_changed=rows_changed,max_new_predecessors=largest_new_count))
    result=dict(m=m,sign=sign,N=N,height_refinement=rows)
    if (m,sign)==(3,1):
        pair={str(n):str(G(n)) for n in (19,25)}
        require((25,2) in list(predecessors(19,255)), 'density_boundary.py: (25,2) in list(predecessors(19,255))')
        require(G(19)>G(25) and 19<25, 'density_boundary.py: G(19)>G(25) and 19<25')
        result.update(pair_25_19=pair,source_threshold=4)
    return result


def main():
    result={name:experiment(m,sign,N) for name,m,sign,N in (
        ('plus3',3,1,11),('minus3',3,-1,3),('plus5',5,1,3))}
    # At the height extension 63 -> 127, the custom edge contributes a new
    # threshold-10 term at target 31. No dyadic term has this source.
    require(103 not in [n for n,a in predecessors(31,127)], 'density_boundary.py: 103 not in [n for n,a in predecessors(31,127)]')
    require(63<103<=127 and 3*103+1==10*31, 'density_boundary.py: 63<103<=127 and 3*103+1==10*31')
    result['threshold10']=dict(H=63,new_height=127,target=31,additional_source=103,
        additional_formal_term='6 * 10^(-s) * G_K(103)',
        full_operator_defect='G_K(103) * (6*10^(-s)*e_31 - 2*e_155)',
        calibration_source_already_inside=[255,1023,4095,16383])
    (BASE/'density_boundary.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
