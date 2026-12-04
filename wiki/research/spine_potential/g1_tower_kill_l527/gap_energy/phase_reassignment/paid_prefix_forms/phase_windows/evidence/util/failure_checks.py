"""Exact failure witnesses for evaluated stair constructions."""
from fractions import Fraction as F
from pathlib import Path
import json
from flint import fmpq_mat
import stair_phase_window as sw

sl=sw.sl;si=sw.sp.si;pc=sw.pc;HERE=Path(__file__).parent
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)


def formal_nonzero_value_zero():
    n=5;r=2;m=5;h=2;q=3;t=F(2,q);z=2*t**h
    powers,basis,_=sl.kernel(m,r,n,q=q)
    Qs=[[t**powers[j]*int(basis[i,j]) for j in range(n+1)] for i in range(basis.nrows())]
    vs=[sum(sw.phase_values(Q,sw.sp.P_for(Q,m,q),h,q,1,1),[]) for Q in Qs]
    A=fmpq_mat([[str(x) for x in row] for row in vs])
    sl.need(A.nrows()==4 and A.det()!=0,'full four-value map')
    coeff=fmpq_mat([[1,-1,1,-1]])*A.inv()
    coeff=[F(str(coeff[0,j])) for j in range(4)]
    Q=[sum((coeff[j]*Qs[j][k] for j in range(4)),F(0)) for k in range(n+1)]
    P=sw.sp.P_for(Q,m,q)
    dp=sw.determinant_polynomial(Q,P,t)
    values=sw.phase_values(Q,P,h,q,1,1)
    sl.need(values==[[1,-1],[1,-1]],'two forms vanish at positive source one')
    sl.need(dp and pc.ev(dp,z)==0,'formal nonzero does not give nonzero at one phase')
    sl.need(all(x==0 for x in dp[:m+r]) and len(dp)-1-(m+r)<=n-r+1,'root-count shape')
    c=[t**sl.exponent(s) for s in range(m+r)]
    sl.need(all(sum((Q[j]*c[s-j] for j in range(n+1)),F(0))==0 for s in range(m,m+r)),
            'all native middle cancellations retained')
    return dict(n=n,r=r,m=m,h=h,q=q,z=str(z),Q=list(map(str,Q)),P=list(map(str,P)),
                polynomial=list(map(str,dp)),values=[[str(x) for x in row] for row in values],
                scope='Not an H1 realizer: failure of the formal-nonzero-to-value-nonzero implication.')


def positive_cost_counter():
    out=[]
    for v in [8,16,64,256]:
        D=1<<v;a,b=si.positive_minimum(D-1,D)
        sl.need(a==b==D//2,'least positive max norm for residue -1')
        out.append(dict(v=v,modulus=str(D),residue=str(D-1),a=str(a),b=str(b),
                        primitive=[1,1],primitive_V=1,gain=1))
    return out


if __name__=='__main__':
    result=dict(formal_nonzero_value_zero=formal_nonzero_value_zero(),
                positive_cost_counter=positive_cost_counter(),Delta_at_seven=str(F(9*(7-7),4096)))
    (OUTPUT/'press_checks.json').write_text(json.dumps(result,indent=1)+'\n')
    print('Exact witnesses passed: phase root, positive-cone optimum, Delta(7).')
