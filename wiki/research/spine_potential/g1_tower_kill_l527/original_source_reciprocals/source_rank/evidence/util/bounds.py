"""Small exact constant and tropical-face checks for rank-one head deflation."""
import sys,json
from pathlib import Path
from fractions import Fraction as F
HERE=Path(__file__).resolve().parents[1]/'output'
import positive_hankel as h
import paired_forcing as p

lo=h.r*(h.c1+h.c0*(1+h.z0))
hi=h.c1*(1+h.r*h.z1)
actual_ratio_bound=hi/lo*p.nodes[1]
delta=F(1,100)
c_tail=p.Q*(lo/hi*(1-delta))**2
for label,v in [('Q',p.Q),('lo',lo),('hi',hi),('node1',p.nodes[1]),
                ('delta',delta),('curvature',c_tail)]:
    print(label,float(v),str(v),flush=True)
h.require(lo>0,'positive forcing lower bound')
h.require(actual_ratio_bound<delta,'one percent consecutive tail bound')
h.require(c_tail>100,'uniform strong concavity')
h.require(h.bank*hi/(1-delta)<29,'entire real head L below64')
h.require(h.bank*hi*p.nodes[1]/(1-delta)<1,'entire real tail R1 below one')
h.require(delta/(1-delta)**2<F(1,98),'exact adjacent tail/difference ratio')
h.require(F(200,999)<F(1,4),'off-diagonal row sum is below one quarter')
out=[]
data=json.loads((HERE/'head_deflation.json').read_text())
for row in data['rows']:
    if row['stride']!=2:continue
    n=row['N'];a=row['start'];b=a+n-1
    nu=lambda k:11+20*k*k+67*k+k.bit_count()%2
    B=lambda k:16*k*k+37*k
    predicted=n*nu(b)-(n-1)*nu(b-1)
    h.require(predicted==row['V'],'all-order binary face matches full source')
    cs=list(map(int,row['polynomial']))
    def v3(z):
        v=0
        while z%3==0:z//=3;v+=1
        return v
    h.require(v3(cs[0])==0 and v3(cs[1])==B(a)+3,
              'exact ternary face after complete primitive division')
    out.append(dict(N=n,V=predicted,linear_ternary=B(a)+3))
HERE.joinpath('bounds.json').write_text(json.dumps(dict(checks=h.CHECKS,
    constants={k:str(v) for k,v in [('lo',lo),('hi',hi),('delta',delta),
                                  ('curvature',c_tail)]},rows=out),indent=2)+'\n')
print('PASS',h.CHECKS)
