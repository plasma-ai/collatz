"""Exact hypotheses for the quadratic-image saturation argument."""
from fractions import Fraction as Q
from pathlib import Path
import json
from flint import fmpq_mat
from source_moments import CHECKER, OUTPUT, ramp_nodes, burst_nodes, orbit_nodes, check, fq
from source_positive_cone import minimum_pair
from source_weighted_quadratic import source_residue


records=[]
for name,rows,p in [('ramp',ramp_nodes(32),3),('curved',burst_nodes(80),3),
                    ('seed27',orbit_nodes(27,80),3),('minus5',orbit_nodes(5,80,3,-1),3),
                    ('quinary7',orbit_nodes(7,80,5,1),5)]:
    for n,L in ((4,5),(4,10),(5,6),(5,12)):
        t=[Q(2,p)**s for s,e,c in rows[:L]]
        w=[c*ti for ti,(s,e,c) in zip(t,rows[:L])]
        mu=[sum((wi*ti**j for wi,ti in zip(w,t)),Q(0)) for j in range(2*n+1)]
        A=fmpq_mat([[str(mu[i+j]) for j in range(n+1)] for i in range(n+1)])
        inv=A.inv(); F=mu[0]
        H=rows[L][0]+rows[L][1]
        a,b=minimum_pair(source_residue(rows,H,p),2**H,F)
        for r in {F/3,F/2,Q(a,b)}:
            if not 0<r<F:
                continue
            C=fmpq_mat([[str((F-r)*fq(inv[i,j])-(1 if i==j==0 else 0)) for j in range(n+1)] for i in range(n+1)])
            check(fq(C.det())==-r*(F-r)**n/fq(A.det()),'full image determinant identity')
            beta=fmpq_mat([[str(mu[i])] for i in range(n+1)])
            check(fq((beta.transpose()*C*beta)[0,0])==-r*F,'explicit negative direction')
            for k in range(1,n+1):
                minor=fmpq_mat([[C[i,j] for j in range(1,k+1)] for i in range(1,k+1)])
                check(minor.det()>0,'positive hyperplane via exact Sylvester minors')
            records.append(dict(name=name,n=n,L=L,r=str(r),determinant=str(fq(C.det())),negative_value=str(-r*F)))
        if L==n+1:
            # Interpolation is a rational change of variables, not a norm claim.
            z=list(range(1,L+1))
            beta=[sum((wi*zi*ti**j for wi,zi,ti in zip(w,z,t)),Q(0)) for j in range(n+1)]
            D=sum((beta[i]*fq(inv[i,j])*beta[j] for i in range(n+1) for j in range(n+1)),Q(0))
            check(D==sum((wi*zi*zi for wi,zi in zip(w,z)),Q(0)),'exact weighted-node coordinate identity')
records_path=(OUTPUT / (Path(__file__).stem + '.json'))
records_path.write_text(json.dumps(records,indent=2)+'\n')
print('PASS:',len(records),'exact indefinite-form certificates; Meyer is the stated published premise, not numerically proved')

if __name__ == '__main__':
    raise SystemExit(CHECKER.finish())
