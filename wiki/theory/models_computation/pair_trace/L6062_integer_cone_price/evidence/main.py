"""Check exact full-cone minima, saturation, witnesses and actual-source repairs.

Run from the repository root with uv run --no-sync python -O and this path.
Full and quick modes are identical; normally below one minute and 1 GiB.
Integer/rational certificates are checked without an optimization solver.
The finite calculations do not prove a cofinal growing-width supplier.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

from sympy import Matrix, Rational, ZZ
from tools import Checker, evidence_parser
from sympy.matrices.normalforms import smith_normal_form

HERE=Path(__file__).resolve().parent / "assets"


def require(ok,message):
    if not ok:raise AssertionError(message)


def actual(n,count,p=3,sigma=1):
    a=[];y=[];x=n;t=0
    while len(a)<count:
        if x&1:a.append(t);y.append(x)
        x=(p*x+sigma)//2 if x&1 else x//2;t+=1
    c=[2**(v-j) for j,v in enumerate(a)]
    previous=n
    for j in range(len(c)-1):
        g=c[j+1]*y[j+1]
        require(c[j]==(previous&-previous),'maximal original lowbit')
        require(2*g==p*previous+sigma*c[j],'actual carry recurrence')
        previous=g
    return a,y,c


def data(n,d,m):
    a,y,c=actual(n,d+m+3)
    C=Matrix([[c[k-i] for i in range(d+1)] for k in range(d+1,d+m+1)])
    E=Matrix([[2**(i+a[d+1-i])*y[d+1-i] for i in range(d+1)]])
    return c,C,E


def check_form(f,c,n,p=3,sigma=1):
    q=Matrix(list(map(int,f['integer_q'])));d=len(q)-1
    P=[sum(q[i]*c[k-i] for i in range(k+1)) for k in range(d+1)]
    U=int(sum(P[i]*2**i*p**(d-i) for i in range(d+1)))
    V=int(sum(q[i]*2**i*p**(d-i) for i in range(d+1)))
    g=gcd(U,V)
    require(g==int(f['content']) and (U//g,V//g)==(int(f['U']),int(f['V'])),'full content and pair')
    E=(sigma*U+p*n*V)//g
    require(str(E)==f['error'],'primitive error')
    if E:
        s=(abs(E)&-abs(E)).bit_length()-1
        require(s==f['precision'] and str(abs(E)//2**s)==f['odd_error'],'all extra error precision')
        require(F(2**s,max(abs(U//g),abs(V//g)))==F(f['quality']),'true primitive quality')
    return q


def integer_cones():
    rows=json.loads((HERE/'integer_cone.json').read_text())
    results=[]
    for row in rows:
        n,d,m=row['n'],row['d'],row['width']
        c,C,E=data(n,d,m)
        B=Matrix([[int(v) for v in rr] for rr in row['saturated_kernel']])
        require(C.rank()==m and B.cols==d+1-m and C*B==Matrix.zeros(m,B.cols),'full kernel span')
        snf=smith_normal_form(B,domain=ZZ)
        require(all(abs(snf[i,i])==1 for i in range(B.cols)),'saturated integer kernel')
        period=gcd(*map(int,E*B))
        require(period==int(row['error_period']),'complete integer error image')
        require(gcd(*map(int,B[0,:]))==1,'constant-coefficient image is Z')
        w=Matrix(list(map(int,row['error_period_witness'])))
        require(C*w==Matrix.zeros(m,1) and (E*w)[0]==period,'image-period witness')
        q=Matrix(list(map(Rational,row['maximum_error_q'])))
        weights=[Rational(2,3)**i for i in range(1,d+1)]
        require(q[0]==1 and C*q==Matrix.zeros(m,1),'whole-cone primal')
        require(sum(abs(q[i])*weights[i-1] for i in range(1,d+1))==1,'cone boundary')
        dual=Matrix(list(map(Rational,row['cone_dual'])))
        A=C[:,1:].row_join(-C[:,1:]).col_join(Matrix([weights+weights]))
        objective=Matrix([-x for x in E[0,1:]]+list(E[0,1:]))
        require(dual[-1]<=0 and all(x<=y for x,y in zip(A.T*dual,objective)),'whole-cone dual inequality')
        rhs=(-C[:,0]).col_join(Matrix([1]))
        upper=E[0]-(rhs.T*dual)[0]
        require(upper==Rational(row['whole_cone_error_bound'])==(E*q)[0],'sharp error bound')
        lower=(period*int(upper.q)+int(upper.p)-1)//int(upper.p)
        require(lower==row['minimum_possible_integer_q0'],'quantized lower bound')
        file='cone_witness_width10.json' if m==10 else 'cone_witness.json'
        wf=json.loads((HERE/file).read_text())['form']
        witness=check_form(wf,c,n)
        require(witness[0]==lower and C*witness==Matrix.zeros(m,1),'attaining integer constant')
        require(sum(abs(witness[i])*weights[i-1] for i in range(1,d+1))<lower,'strict dominance of witness')
        require((E*witness)[0]==period,'first nonzero error level attained')
        require(gcd(*map(int,witness))==1,'primitive polynomial coefficients')
        results.append((m,lower,wf['content'],wf['precision']))
    require(results==[(10,2,'2',38),(11,8,'8',38)],'exact integer minimum and numerical cancellation')
    print('Exact minimal q0: width 10 -> 2; width 11 -> 8. Primitive errors both 2^38.')


def row_metric():
    result=json.loads((HERE/'row_extension.json').read_text())
    row=result['extension'];d=20;m=10
    c,C,E=data(27,d,m+1)
    weights=[Rational(2,3)**i for i in range(1,d+1)]
    h=Matrix(list(map(Rational,row['unit_repair'])))
    dual=Matrix(list(map(Rational,row['repair_dual'])))
    require(C[:,1:]*h==Matrix([0]*m+[1]),'unit row repair')
    cost=sum(abs(x)*w for x,w in zip(h,weights))
    require(cost==dual[-1]==1/Rational(row['capacity']),'sharp quotient capacity')
    require(all(abs(x)<=w for x,w in zip(C[:,1:].T*dual,weights)),'unit-repair dual')
    old=Matrix(list(map(Rational,row['old']['q'])))
    repaired=Matrix(list(map(Rational,row['repaired']['q'])))
    require(old[0]==1 and C[:m,:]*old==Matrix.zeros(m,1),'normalized old form')
    residual=(C[m:,:]*old)[0]
    require(residual==Rational(row['residual']),'new-row residual on the old form')
    require(abs(residual)*cost==Rational(row['minimum_repair_cost']),'exact additional norm')
    require(repaired==old-residual*Matrix([0]+list(h)),'attaining least-norm correction')
    best=Matrix(list(map(Rational,row['reoptimized']['q'])))
    bd=Matrix(list(map(Rational,row['new_optimum_dual'])))
    rho=sum(abs(best[i])*weights[i-1] for i in range(1,d+1))
    require(C*best==Matrix.zeros(m+1,1),'reoptimized cancellations')
    require(all(abs(x)<=w for x,w in zip(C[:,1:].T*bd,weights)),'dominance optimum dual')
    require((-C[:,0].T*bd)[0]==rho==Rational(row['new_minimum_tail']),'exact rational norm optimum')
    for key in ('old','repaired','reoptimized'):
        q=check_form(row[key],c,27)
        normalized=Matrix(list(map(Rational,row[key]['q'])))
        require(normalized[0]==1 and normalized*q[0]==q,'exact coefficient clearing')
        tail=sum(abs(normalized[i])*weights[i-1] for i in range(1,d+1))
        require(tail==Rational(row[key]['weighted_tail']),'recomputed normalized tail')
        needed=C[:m,:] if key=='old' else C
        require(needed*q==Matrix.zeros(needed.rows,1),'retained cancellations')
    for rr in result['family']:
        K=rr['K'];n=2**K-1;B=4*K
        aa,yy,cc=actual(n,K+4)
        require(cc[:K]==[1]*K and cc[K:K+3]==[B,4*B,4*B],'actual family pattern')
        require(rr['constant_coefficient_ideal']==(B-1)//gcd(B-1,3),'full-support odd q0 ideal')
        rho=F(2*B,B-1)+F(B*(B-4),B-1)*F(2,3)**(K-1)
        require(rho==F(rr['next_degree_exact_tail']) and rho>2,'exact cone obstruction')
        factored=check_form(rr['leading_factor_repair'],cc,n)
        require(list(factored)==[1,-1] and rr['leading_factor_repair']['precision']==K,'leading-factor repair')
        require(2**K==n+1 and all(cc[k]==cc[k-1] for k in range(2,K)),'fixed-source payment of long initial repetition')
        for key,degree in [('signed_cone_repair',K-1),('degree_repair',K)]:
            q=check_form(rr[key],cc,n)
            for k in (degree+1,degree+2):
                require(sum(q[i]*cc[k-i] for i in range(degree+1))==0,'family repair cancellations')
            require(int(rr[key]['U'])>int(rr[key]['V'])>0,'evaluation-sign repair')
    for control in result['controls']:
        n,p,sigma=control['n'],control['p'],control['sigma']
        aa,yy,cc=actual(n,32,p,sigma)
        q=check_form(control['form'],cc,n,p,sigma)
        for k in range(len(q),len(cc)):
            require(sum(q[i]*cc[k-i] for i in range(len(q)))==0,'control cancellations')
        require(control['form']['error']=='0','control zero error retained')
    print('Exact row capacity, rational norms, actual-prefix repairs and both signed controls verified.')



def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker=Checker()
    integer_cones()
    checker.check('saturated full-cone minima and attaining primitive evaluations', True)
    row_metric()
    checker.check('sharp quotient metric, actual repairs and signed controls', True)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
