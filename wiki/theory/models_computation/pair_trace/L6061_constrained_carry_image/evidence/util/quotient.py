"""Retain exact coefficient cancellations in the one-point quotient."""
from fractions import Fraction as F
from math import gcd, lcm
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form



def require(ok, why):
    if not ok:
        raise ValueError(why)


def odd_data(n, count):
    a, y, x, t = [], [], n, 0
    while len(a)<count:
        if x&1:
            a.append(t)
            y.append(x)
        x = (3*x+1)//2 if x&1 else x//2
        t+=1
    return a,y


def quotient(d,r,m,s):
    aa,yy=odd_data(27,d+m+3)
    c=[2**(a-i) for i,a in enumerate(aa)]
    C=Matrix([[c[k-i] for i in range(r+1)] for k in range(d+1,d+m+1)])
    D=Matrix.zeros(r+1,r)
    for i in range(r):
        D[i,i]=-2
        D[i+1,i]=3
    kap=Matrix([[2**i*3**(r-i) for i in range(r+1)]])
    qstar=Matrix.zeros(r+1,1)
    qstar[0]=pow(3**r,-1,2**r)
    qstar[r]=(1-3**r*qstar[0])//2**r
    E=Matrix([[2**(i+aa[d+1-i])*yy[d+1-i] for i in range(r+1)]])
    require(kap*qstar==Matrix([1]) and kap*D==Matrix.zeros(1,r),'unimodular kappa splitting')
    require(abs(qstar.row_join(D).det())==1,'integer splitting, no lost vectors')
    # All q with kappa=k are q=k*qstar+D*p. Exact coefficient
    # cancellation plus 2^s|E(q) means B*(p,z)=-k*b.
    rows=C.col_join(E)
    B=(rows*D).row_join(Matrix([0]*m+[-2**s]))
    b=rows*qstar
    H=hermite_normal_form(B)
    require(H.rows==H.cols and H.det()!=0,'full row rank in tested instance')
    coords=H.inv()*b
    order=lcm(*[int(x.q) for x in coords])
    require(all(x.q==1 for x in order*coords),'exact coset order')
    # In this lattice, kappa is a multiple of the displayed order;
    # H is the column-lattice basis, so denominator lcm is necessary.
    return dict(d=d,r=r,cancellations=m,precision=s,kappa_ideal=order,
                cokernel_order=abs(int(H.det())),coordinates=list(map(str,coords)))


def unbounded_odd_ideal():
    examples=[]
    for K in (16,32,64,128):
        n=2**K-1
        nu=2+(K.bit_length()-1)
        factor=2**nu
        y=2*3**(K-1)-1
        endpoint=(3**K-1)//factor
        require(endpoint>=n, 'the whole odd run and final halvings precede descent')
        kap=3-2*factor
        require(abs(kap)==8*K-3,'unbounded odd conductor price')
        E=2**(K-1)*(kap*y+1)
        V=3**(K-2)*kap
        U=E-3*n*V
        content=gcd(U,V)
        require(gcd(content,abs(kap))==1,'primitive content cannot remove the odd ideal')
        require(gcd(E,abs(kap))==1,'exact odd coprimality')
        # Allowing the full support repairs the narrow ideal. For one
        # cancellation the exact optimum at q0=1 is Q=1-4K X^(K-1).
        d=K-1
        tail=F(4*K*2**d,3**d)
        require(tail<1,'full-support dominance repair')
        Ufull=3**K-2**(K-1)*(4*K+2)
        Vfull=3**(K-1)-4*K*2**(K-1)
        gfull=gcd(Ufull,Vfull)
        Efull=Ufull+3*n*Vfull
        prec=(Efull&-Efull).bit_length()-1
        require(prec==K+nu+1,'additional cancellation retained')
        require((4*K-1)%gfull==0,'full primitive odd content bounded')
        require(Ufull>Vfull>0 and Ufull>=F(3**K,2),'positive full evaluations')
        quality=F(2**prec*gfull,Ufull)
        upper=F(16*K*(4*K-1)*2**K,3**K)
        require(quality<=upper,'full-content quality still decays')
        examples.append(dict(K=K,source=str(n),even_gap=nu,endpoint=str(endpoint),
                             kappa_ideal=abs(kap),content=str(content),
                             repaired_tail=str(tail),repaired_content=gfull,
                             exact_precision=prec,repaired_quality=str(quality)))
    return examples
