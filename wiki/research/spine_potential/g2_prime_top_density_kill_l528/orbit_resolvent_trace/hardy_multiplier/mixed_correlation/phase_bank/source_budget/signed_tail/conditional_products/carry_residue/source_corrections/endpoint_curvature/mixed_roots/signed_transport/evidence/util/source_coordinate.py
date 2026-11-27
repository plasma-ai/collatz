"""Exact first test of retaining the source coordinate in a cyclic Schur factor.

All complete literal fixtures and controls retain the original head.  This is
a finite identity check, not a Haar integral or a cumulative bound.
"""
import sympy as S


def need(ok, label):
    if not ok:
        raise ValueError(label)


def step(x, a, c):
    return x // 2 if x % 2 == 0 else (a*x+c)//2


def symbol(xs, m=4):
    u = s = S.I
    C = S.zeros(m)
    for j in range(m-1):
        C[j+1,j] = 1
    C[0,m-1] = u
    powers = [C**j for j in range(4*m)]
    F = S.zeros(m)
    for j,x in enumerate(xs):
        F += s**(j % 4) * powers[x % (4*m)]
    D = sum((s**(j % 4) for j in range(len(xs))), S.Integer(0))
    B = S.simplify(S.eye(m) + F.H*F + S.conjugate(D)*D*S.eye(m))
    return C, F, D, B


def collect():
    rows=[]
    for label,n,N,a,c in [
        ('source1',1,12,3,1), ('source4',4,12,3,1), ('source19',19,10,3,1),
        ('source27cut4',27,4,3,1), ('source27cut6',27,6,3,1),
        ('source37',37,15,3,1), ('source10075',10075,54,3,1),
        ('GE_complete',61570880603,42,3,1),
        ('three_complete',106603,24,3,1),
        ('eleven_complete',924287004271,44,3,1),
        ('signed_cycle',5,12,3,-1), ('native_five',7,42,5,1),
    ]:
        xs=[n]
        for _ in range(N):
            xs.append(step(xs[-1],a,c))
        records=[]
        C,F0,D0,B0=symbol(xs[:-1])
        _,Fs,Ds,Bs=symbol(xs[1:])
        _,Fn,Dn,Bn=symbol(xs)
        need(S.simplify(Fn-C**(n%16)-S.I*Fs)==S.zeros(4), 'complete native source head')
        need(S.simplify(Dn-1-S.I*Ds)==0, 'complete D head')
        Q=2*S.eye(4) + S.I*(C**((-n)%16)*Fs+Ds*S.eye(4))
        Q=Q+(Q-2*S.eye(4)).H
        need(S.simplify(Bn-Bs-Q)==S.zeros(4), 'complete changing density')
        for name,B in [('old',B0),('shift',Bs),('new',Bn)]:
            need(S.simplify(B*C-C*B)==S.zeros(4), 'cyclic commutation')
            inv=B.inv()
            need(all(inv[j,j]==inv[0,0] for j in range(4)), 'inverse diagonal uniform')
            pinned=1/inv[n%4,n%4]
            minor=B.minor_submatrix(n%4,n%4)
            need(S.simplify(B.det()-minor.det()*pinned)==0, 'full pinned Schur identity')
            records.append(dict(window=name, determinant=str(B.det()),
                                pinned_schur=str(pinned), retained_complement=str(minor.det())))
        rows.append(dict(label=label,source=n,length=N,records=records))
    C=S.zeros(4)
    for j in range(4):
        C[(j+1)%4,j]=1
    P=(S.eye(4)+C**2)/2
    generic=[]
    for k in (1,2,10,100):
        R=1+4*k*k
        F=k*(S.eye(4)+C**2)
        B=S.eye(4)+F.H*F
        H=1/B.inv()[0,0]
        need(H==S.Rational(2*R,R+1) and H<2, 'bounded harmonic Schur factor')
        need(B.det()==R**2, 'unbounded complete determinant')
        generic.append(dict(k=k,R=R,pinned_schur=str(H),determinant=int(B.det())))
    out=dict(original_fixtures=rows,generic_positive_countermodel=generic)
    return out
