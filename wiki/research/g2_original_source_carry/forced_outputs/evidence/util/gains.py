"""Keep original source clocks in the GE gain and weighted-row tests."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
import json
R=Path(sys.argv[1]);data=json.loads((R/'forced.json').read_text())
def need(c,m):
    if not c:raise ValueError(m)
def T(n):return (3*n+1)//2 if n%2 else n//2
def trace(n,L):
    xs=[n];os=[0]
    for _ in range(L):os.append(os[-1]+xs[-1]%2);xs.append(T(xs[-1]))
    return xs,os
def non23(n):
    while n%2==0:n//=2
    while n%3==0:n//=3
    return n
rows=[];weighted=[];big=[]
for row in data['GE']:
    n,m=int(row['n']),int(row['m']);off=7 if row['first']==row['second']=='1101110' else 8
    xs,ox=trace(n,700);ys,oy=trace(m,700)
    rs=[]
    # This is the ratio of ORIGINAL gains, not restarted gains at a graph cut.
    for j in range(2,100):
        t=7*j;s=t-off
        ratio=F(3)**(ox[t]-oy[s])*F(2)**(s-t)
        rs.append(ratio)
        bound=F(324,115) if off==7 else F(96,115) if row['first']=='1110110' and row['second']=='1101110' else F(209,230)
        original_completion=F((ys[s]+1)*2**s,3**oy[s])
        need(original_completion<=m+1+bound,'whole original GE partial completion bound')
        # Both canonical recodings, at this same current native input X.
        X=xs[t];yg=F(17*X-95,36);yh=F(91*X+95,36)
        need(yg.denominator==yh.denominator==1,'common-cut integer evaluations')
        yg,yh=int(yg),int(yh)
        w=17*non23(yg);ww=91*non23(yh)
        sep=F(10260,1547);J=w*ww*sep
        exact=F(95,24)*(17*X-95)*(91*X+95)
        need(J==exact,'full primitive row weight quadratic identity')
        common = non23(gcd(91*(17*X-95), 17*(91*X+95)))
        need(95 % common == 0 and J/F(common**2) >= J/F(9025),
             'complete shared-core refund preserves the quadratic order')
        if j in [2,25,99]:weighted.append(dict(first=row['first'],second=row['second'],input_clock=t,
                                             input_bits=X.bit_length(),J_over_X2=str(F(J, X**2))))
    need(len(set(rs))==1,'whole origin block gain ratio constant')
    rows.append(dict(first=row['first'],second=row['second'],original_input=str(n),original_source=str(m),
                     source_clock_offset=-off,P_input_over_Q_source=str(rs[0]),block_cuts=98))
for row in data['B2187']:
    n,m=int(row['n']),int(row['m']);r=2 if row['first']=='11110111000' else 1
    xs,ox=trace(n,800);ys,oy=trace(m,800)
    bound=(F(9315,139)-(2**r-1))/2**r
    for j in range(1,71):
        t=11*j;s=t-r
        need(F(3)**(ox[t]-oy[s])*F(2)**(s-t)==F(1,2**r),'B2187 original gain ratio')
        need(F((ys[s]+1)*2**s,3**oy[s])<=m+1+bound,'B2187 whole original partial completion')
    big.append(dict(first=row['first'],original_input=str(n),original_source=str(m),P_input_over_Q_source=str(F(1,2**r)),completion_increment_bound=str(bound),cuts=70))
ans=dict(B2187_gains=big,gain_rows=rows,weighted_samples=weighted,weighted_identity='J=(95/24)(17X-95)(91X+95)',
         weighted_scope='primitive rows (17,-95),(91,95), not all possible original-conditioned rows')
(R/'gains.json').write_text(json.dumps(ans,indent=2)+'\n')
print(json.dumps(dict(gain_ratios=sorted({(r['first'],r['second'],r['source_clock_offset'],r['P_input_over_Q_source']) for r in rows}),
                     weighted_cuts=len(data['GE'])*98,quadratic_leading_coefficient=str(F(146965,24))),indent=2))
