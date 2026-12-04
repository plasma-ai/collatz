"""First test of the critical-discount repair, by ordinary-height preimages.

Finite sums are lower bounds on the unconditional critical Green series.
Numerical discovery is separated from any exact lower-bound certificate.
"""
from checks import require
from collections import defaultdict
from fractions import Fraction
import json
import math
from pathlib import Path

from density import solve_profile

BASE = Path(__file__).resolve().parents[1] / "output"
BASE.mkdir(exist_ok=True)
HEIGHTS=(255,1023,4095,16383)
s=math.log2(3)


def edge(n):
    y=3*n+1
    a=(y&-y).bit_length()-1
    return y>>a,a


def path(n):
    seen=set()
    k,A=0,0
    while n!=1:
        require(n not in seen and k<2000, 'critical_green.py: n not in seen and k<2000')
        seen.add(n)
        yield n,k,A
        n,a=edge(n)
        k+=1
        A+=a
    yield n,k,A


def main():
    mass=defaultdict(float)
    largest=1
    rows=[]
    bad_target=None
    for start in range(1,max(HEIGHTS)+1,2):
        for y,k,A in path(start):
            largest=max(largest,y)
            value=math.exp(s*(k*math.log(3)-A*math.log(2)))
            mass[y]+=value/(1-(3/4)**s) if y==1 else value
        if start in HEIGHTS:
            ratios={y:value*(1-(3*y/(3*y+1))**s) for y,value in mass.items() if y>1}
            y=max(ratios,key=ratios.get)
            bad=[n for n,v in ratios.items() if v>1+1e-8]
            rows.append(dict(source_height=start,targets=len(mass),max_height=largest,
                worst_target=y,worst_ratio=ratios[y],bad_count=len(bad),
                examples=sorted(bad)[:12]))
            print(rows[-1],flush=True)
            if bad and bad_target is None:
                bad_target=(start,y)
    result=dict(ordinary_height_lower_bounds=rows)
    # Fixed exact witness; independent of the floating discovery ranking.
    H,y=255,3077
    counts=defaultdict(int)
    for n in range(1,H+1,2):
        for z,k,A in path(n):
            if z==y:
                counts[k,A]+=1
    # 5.7 < 3^(log_2 3). Each summand has the exact lower bound
    # (57/10)^k / 3^A. No numerical evaluation is used in this certificate.
    require(2**15849<3**10000, 'critical_green.py: 2**15849<3**10000')
    require(3**15849*10**10000>57**10000, 'critical_green.py: 3**15849*10**10000>57**10000')
    require(2**317>3**200 and 3**317<6**200, 'critical_green.py: 2**317>3**200 and 3**317<6**200')
    require(Fraction(6*27,728)<Fraction(1,4), 'critical_green.py: Fraction(6*27,728)<Fraction(1,4)')
    lower=sum(c*Fraction(57,10)**k/Fraction(3**A) for (k,A),c in counts.items())
    # Since s>3/2, 1/(1-(3y/(3y+1))^s) < 2y+1.
    simple_success=lower>2*y+1
    # At y=3077 all predecessors are >=2051. Excluding multiples of 3
    # removes normalized incoming mass less than 1/4 (a=3 mod 6).
    unit_threshold=Fraction(5,4)*(2*y+1)
    unit_success=(y==3077 and y%9==8 and lower>unit_threshold)
    require(unit_success, 'critical_green.py: unit_success')
    result['exact_lower_bound']=dict(source_height=H,target=y,
        lower=str(lower),value=float(lower),simple_threshold=2*y+1,
        simple_certificate_passed=simple_success,
        unit_domain_threshold=str(unit_threshold),unit_domain_certificate_passed=unit_success,
        counts=[dict(k=k,A=A,count=c) for (k,A),c in sorted(counts.items())])
    print('exact lower',y,float(lower),'versus',2*y+1,'passed',simple_success,flush=True)
    controls=[]
    for name,Q,m,sign in (
        ('terminal',(4,),3,1),('rational19_5',(8,2,2),3,1),
        ('rational5_7',(8,2),3,1),('plus5_13',(32,2,2),5,1),
        ('plus5_17',(8,2,8),5,1),('minus3_5',(4,2),3,-1),
        ('minus3_17',(16,2,2,2,4,2,2),3,-1),
        ('threshold10',(10,2,2,2,2,4,4,2,4),3,1)):
        xs=solve_profile(Q,m,sign)
        gamma=Fraction(m**len(Q),math.prod(Q))
        row=dict(name=name,gamma=str(gamma),positive_affine_input=sign==1)
        if sign==1:
            require(gamma<1, 'critical_green.py: gamma<1')
            factors=[(m/q)**s for q in Q]
            cycle_G=[]
            for i in range(len(Q)):
                term=total=1.0
                for j in range(len(Q)-1):
                    term*=factors[(i-j)%len(Q)]
                    total+=term
                cycle_G.append(total/(1-float(gamma)**s))
            for i,G in enumerate(cycle_G):
                require(abs(G-(1+factors[i]*cycle_G[i-1]))<1e-8*max(1,G), 'critical_green.py: abs(G-(1+factors[i]*cycle_G[i-1]))<1e-8*max(1,G)')
            gs=[G/(float(x)+1/m)**s for G,x in zip(cycle_G,xs)]
            drift=[gs[i]-gs[i-1] for i in range(len(Q))]
            require(min(drift)<=1e-12, 'critical_green.py: min(drift)<=1e-12')
            row.update(critical_cycle_series='finite',numerical_cycle_field_drift=drift)
        else:
            require(gamma>1, 'critical_green.py: gamma>1')
            row['critical_cycle_series']='diverges by the exact repeating slope'
        controls.append(row)
    result['critical_controls']=controls
    (BASE/'critical_green.json').write_text(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
