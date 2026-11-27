"""Exact record-own-slack feedback and comparison with the unaged tail.

Here the cap is not constant: C_z=4/3+(1-g_z^6)*A_z.
The exact paid recurrence is W_z=1+max(0,g_z^6*A_z-4/3).
Its unaged comparison uses the full affine records and a product of the
actual final odd-step carry factors.  No residue average is used.
"""
from fractions import Fraction as F
from .clipped_records import forest, require



def certificate():
    N=8192
    edges=forest(N)
    incoming=[F(0) for _ in range(N+1)]
    W=[F(1) for _ in range(N+1)]
    Ug=[F(int(z>8)) for z in range(N+1)]
    U=[F(int(z>8)) for z in range(N+1)]
    Ug_in=[F(0) for _ in range(N+1)]
    a_min=F(9,4)*F(21,22)**6
    d=F(4,3)/a_min
    alpha=1-d
    require(0<alpha<1, 'positive comparison coefficient beyond endpoint 8')
    resets=[]
    samples=[]
    for z in range(1,N+1):
        g6=F(2*z-1,2*z)**6 if z%3==2 else F(1)
        A=incoming[z]
        W[z]=1+max(F(0),g6*A-F(4,3))
        Ug[z]+=g6*Ug_in[z]
        removed=A-(W[z]-1)
        require(removed <= F(4,3)+(1-g6)*A, 'full charged-own-slack payment')
        require(W[z] >= alpha*Ug[z]+d, 'unaged carry-weighted tail comparison')
        if z%3==2 and g6*A<=F(4,3):
            resets.append(z)
        if z in (2,5,8,11,41,71,395,4616):
            samples.append({'z':z,'W':str(W[z]),'W_over_z2':float(W[z]/(z*z)),
                            'Ug_tail':str(Ug[z]),'U_tail':str(U[z])})
        if edges[z] and edges[z][0]<=N:
            v,o,m,b=edges[z]
            factor=F(3**(2*o),1<<(2*m))
            incoming[v]+=factor*W[z]
            Ug_in[v]+=factor*Ug[z]
            U[v]+=factor*U[z]
    # The product of record-final g factors dominates the full positive-carry
    # product y*h/z on each actual first-record path.  This is the exact
    # finite ingredient; L6000 supplies the uniform positive lower bound.
    M=1024
    marked={z:{} for z in range(1,M+1)}
    terms=0
    for z in range(1,M+1):
        marked[z][z]=(F(1),F(1))
        for y,(h,product_g) in marked[z].items():
            require(product_g >= F(y,z)*h, 'subset of actual carry factors')
            terms+=1
        if edges[z] and edges[z][0]<=M:
            v,o,m,b=edges[z]
            factor=F(3**o,1<<m)
            last_g=F(2*v-1,2*v)
            for y,(h,product_g) in marked[z].items():
                require(y not in marked[v], 'one original record source')
                marked[v][y]=(factor*h,product_g*last_g)
    out={'N':N,'a_min':str(a_min),'alpha':str(alpha),'alpha_decimal':float(alpha),
         'reset_endpoints':resets,'source_carry_checks':terms,'samples':samples}
    return out
