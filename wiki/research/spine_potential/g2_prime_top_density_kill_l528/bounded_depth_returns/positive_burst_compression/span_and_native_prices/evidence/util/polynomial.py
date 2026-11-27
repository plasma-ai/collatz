"""Complete fraction-free polynomial adjugates and native matrices."""
import random
from .common import P, Y, require, evaluate

def divide(a,b):
    q,r=divmod(a,b)
    require(not r,'Nonexact fraction-free division')
    return q


def adjugate_product(B,C):
    n=len(B); d=len(C[0])
    H=[B[i][:]+C[i][:] for i in range(n)]
    previous=P(1); sign=1
    for k in range(n-1):
        if not H[k][k]:
            pivot=next((i for i in range(k+1,n) if H[i][k]),None)
            require(pivot is not None,'Singular selected pivot')
            H[k],H[pivot]=H[pivot],H[k];sign=-sign
        p=H[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n+d):
                H[i][j]=divide(p*H[i][j]-H[i][k]*H[k][j],previous)
            H[i][k]=P()
        previous=p
    D=sign*H[-1][n-1]
    require(D,'Singular selected pivot at final step')
    R=[[P() for _ in range(d)] for _ in range(n)]
    for i in reversed(range(n)):
        for j in range(d):
            R[i][j]=divide(D*H[i][n+j]-sum((H[i][k]*R[k][j] for k in range(i+1,n)),P()),H[i][i])
    require(all(sum((B[i][k]*R[k][j] for k in range(n)),P())==D*C[i][j]
                for i in range(n) for j in range(d)),'Complete adjugate identity failed')
    return D,R


def native(name,n,M,c=None):
    if name=='TM': eps=[j.bit_count()%2 for j in range(M+n+2)]
    elif name.startswith('random'):
        rng=random.Random(11441+n+int(name[6:] or 0))
        eps=[rng.randrange(2) for _ in range(M+n+2)]
    else: eps=[int(name[j%len(name)]) for j in range(M+n+2)]
    if c is None: c=2+int(eps[M-1]<eps[M-2])
    require(eps[M+1-c]>=eps[M-c],'Non-strict cutoff')
    C=[0]
    for b in eps:C.append(C[-1]+b)
    cols=list(range(c,2*n+1))
    U=[[(i-k)*(i-k-1)//2+C[M+i-k]-C[M] for k in cols] for i in range(1,n+1)]
    return eps,c,cols,U


def record(U,J,s):
    n=len(U);m=len(U[0]);F=[j for j in range(m) if j not in J]
    A=[[Y**e for e in row] for row in U]
    B=[[row[j] for j in J] for row in A];C=[[row[j] for j in F] for row in A]
    D,R=adjugate_product(B,C)
    f=D
    for row in R:
        for p in row:f=f.gcd(p)
    require(evaluate(f,f.degree(),s)!=0,'Divided polynomial factor vanishes at the evaluation point')
    D0=divide(D,f);R0=[[divide(p,f) for p in row] for row in R]
    L=max(D0.degree(),*(p.degree() for row in R0 for p in row))
    d=evaluate(D0,L,s)
    Hq=max(abs(int(a)) for p in [D0]+[v for row in R0 for v in row] for a in p.coeffs())
    return dict(pivot=J,free=F,f=f,D=D0,R=R0,degree=L,scalar=d,quotient_height=Hq)
