"""Projective saturation test with every Padé cancellation retained."""
from fractions import Fraction as F
from math import gcd, lcm
from sympy import Matrix, Rational
from .quotient import odd_data, require



def projective():
    n,d,m=27,12,6
    H=d+m+1
    aa,yy=odd_data(n,H+2)
    c=[2**(a-j) for j,a in enumerate(aa)]
    C=Matrix([[c[k-i] for i in range(d+1)] for k in range(d+1,H)])
    V=Matrix([[2**i*3**(d-i) for i in range(d+1)]])
    E=Matrix([[2**(i+aa[d+1-i])*yy[d+1-i] for i in range(d+1)]])
    U=E-3*n*V
    whole=C.col_join(U).col_join(V)
    require(whole.rank()==m+2,'full projective evaluation rank')
    examples=[]
    for prec in (20,40,80):
        vp=2**prec//(3*n+1)
        if vp%2==0:
            vp-=1
        up=2**prec-3*n*vp
        require(up>=vp>0 and gcd(up,vp)==1,'positive primitive target')
        rhs=Matrix([0]*m+[up,vp])
        sol,params=whole.gauss_jordan_solve(rhs)
        sol=sol.subs({x:0 for x in params})
        den=lcm(*[int(x.q) for x in sol])
        q=[int(x*den) for x in sol]
        require(whole*Matrix(q)==den*rhs,'exact cancellation and output')
        pu,pv=int((U*Matrix(q))[0]),int((V*Matrix(q))[0])
        content=gcd(pu,pv)
        require((pu//content,pv//content)==(up,vp),'all numerical content removed')
        W=sum(abs(x)*F(2,3)**j for j,x in enumerate(q))
        examples.append(dict(precision=prec,U=str(up),V=str(vp),
                             quality=str(F(2**prec,up)),content=str(content),
                             weighted_norm=str(W),q=list(map(str,q))))
    return examples
