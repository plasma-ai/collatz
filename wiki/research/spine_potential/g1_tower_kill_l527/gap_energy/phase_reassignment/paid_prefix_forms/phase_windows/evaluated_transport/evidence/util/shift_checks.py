"""Two-shift nontriviality of the determinant on a single stair kernel."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
from support import OUTPUT, FIXTURES, need
sys.path.insert(0,str(HERE))
sys.path.insert(0, str(HERE.parents[2] / 'evidence/util'))
import word_forms
import stair_phase_pair as sp
import stair_phase_window as sw

pc=word_forms.pc


def run(m,r,h,q,sign):
    n0,m0=r+2,m-2
    need((m0>=n0), 'check: m0 >= n0')
    t=F(2,q);z=2*t**h;N=m+r
    c=[t**(s*s//4) for s in range(N)]
    Q,rank=pc.homogeneous_denominator(c,m0,n0)
    P0=sp.P_for(Q,m0,q)
    W=sw.determinant_polynomial(Q,P0,t)
    need((W and len(W)-1-N<=1 and all(x==0 for x in W[:N])), 'check: W and len(W) - 1 - N <= 1 and all((x == 0 for x in W[:N]))')
    Q1=[x*t**j for j,x in enumerate(Q)]
    P1=sp.P_for(Q1,m,q)
    expected=sw.add(sw.mul([F(1),F(1)],Q1),[F(0),F(0)]+[t*x*t**j for j,x in enumerate(P0)])
    expected+= [F(0)]*(len(P1)-len(expected))
    need((P1==expected), 'check: P1 == expected')
    # Every cancellation in the common kernel is checked, including zero coefficients.
    for QQ in (Q,Q1):
        need((all(sum((QQ[j]*c[s-j] for j in range(len(QQ))),F(0))==0 for s in range(m,N))), 'check: all((sum((QQ[j] * c[s - j] for j in range(len(QQ))), F(0)) == 0 for s in range(m, N)))')
    values=[pc.ev(W,z),pc.ev(W,t*z)]
    need((any(values)), 'check: any(values)')
    rows=pc.rows_for_depths([h+i//2 for i in range(N+3)],[1]*(N+2),q=q,sign=sign)
    priced=[sp.price(QQ,m,r,rows,h,q,sign) for QQ in (Q,Q1)]
    need(([p['nonzero_determinant'] for p in priced]==[bool(x) for x in values]), "check: [p['nonzero_determinant'] for p in priced] == [bool(x) for x in values]")
    pairs0=sw.phase_values(Q,P0,h,q,sign,2)
    pairs1=sw.phase_values(Q1,P1,h,q,sign,1)
    need((pairs1==pairs0[1:]), 'check: pairs1 == pairs0[1:]')
    return dict(m=m,r=r,h=h,q=q,sign=sign,Q_degree=n0,full_pade_rank=rank,
                W_reduced_degree=len(W)-1-N,determinants_nonzero=[bool(x) for x in values],
                fully_paid_pair_gains=[[f['gain'] for f in p['forms']] for p in priced])


if __name__=='__main__':
    out=[]
    for q,sign in ((3,1),(3,-1),(5,1)):
        for h in (2,16):
            for m,r in ((6,2),(8,4),(12,8),(16,8)):
                out.append(run(m,r,h,q,sign))
    (OUTPUT / 'shift_checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Two-shift nontriviality and full prices:',len(out),'cases')
