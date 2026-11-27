"""Release the one-center constraint to a paid rational functional."""
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path
from flint import fmpq_mat
from source_moments import CHECKER, OUTPUT, ramp_nodes, burst_nodes, orbit_nodes, fq, val, bits, check


records=[]
for name,rows,actual in [('ramp',ramp_nodes(60),None),('curved',burst_nodes(80),None),('seed27',orbit_nodes(27,80),28)]:
    theta=Q(2,3)
    Ffull=sum((c*theta**s for s,e,c in rows[:-1]),Q(0))
    cap=rows[-1][0]+rows[-1][1]
    for n in (2,3,4,6):
        for L in ((n+1,) if n==6 else (n+1,2*n+2)):
            moments=[sum((c*theta**((k+1)*s) for s,e,c in rows[:L]),Q(0)) for k in range(2*n+1)]
            F=moments[0]
            A=fmpq_mat([[str(moments[i+j]) for j in range(n+1)] for i in range(n+1)])
            inv=A.inv()
            metric=[[fq(inv[i,j]) for j in range(n+1)] for i in range(n+1)]
            best=None
            for tail in itertools.product((-1,0,1),repeat=n):
                beta=[1,*tail]
                d=sum((metric[i][j]*beta[i]*beta[j] for i in range(n+1) for j in range(n+1)),Q(0))
                check(d>0 and d*F>=1,'complete positive quadratic cost')
                r=F-1/d
                check(r>=0,'arbitrary-functional negative-root guard')
                a,b=r.numerator,r.denominator
                order=val(a-b*Ffull,2)
                V=cap if order is None else min(order,cap)
                if actual is not None:
                    check((a+b*actual)%2**V==0,'one original bank precision')
                    check(0<a+b*actual<=actual*(a+b),'positive original bank bound')
                rec=dict(name=name,n=n,L=L,beta=beta,V=V,height_bits=bits(a+b),gain_bits=V-bits(a+b),image=[str(b),str(a)])
                records.append(rec)
                if best is None or rec['gain_bits']>best['gain_bits']:
                    best=rec
            print(json.dumps({k:v for k,v in best.items() if k!='image'}),flush=True)
(OUTPUT / (Path(__file__).stem + '.json')).write_text(json.dumps(records,indent=2)+'\n')
print('PASS:',len(records),'complete quadratic-functional certificates; no asymptotic inference')

if __name__ == '__main__':
    raise SystemExit(CHECKER.finish())
