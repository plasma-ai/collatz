"""Exact finite arithmetic checks for the inverse transport construction."""

from fractions import Fraction
from util.common import require, shortcut, valuation


def forward_oracle(h,root,qmax):
    """All smaller positive sources and their entire permitted odd budget."""
    for p in range(1,h):
        n=p
        q=0
        d=0
        while q<=qmax:
            if n==root:
                return (p,q,d)
            if n%2:
                q+=1
            else:
                d+=1
            n=shortcut(n)
    return None

def native_cycle_energies():
    cases=[('minus_5',[(2,1)]),('minus_17_41',[(4,1),(3,5)]),
           ('five_13',[(4,1)]),('five_17_27',[(2,13),(1,41)])]
    out=[]
    for name,cycle in cases:
        mass=Fraction(1,2**cycle[0][0]*cycle[0][1]**2)
        for N in (12,24):
            occ=[Fraction(0) for _ in cycle]
            for t in range(N):
                occ[t%len(cycle)]+=mass
            energy=sum(w*w for w in occ)
            require(energy==N*N*mass*mass/len(cycle),'quadratic cycle energy')
            out.append({'control':name,'N':N,'energy':str(energy)})
    # Native quotient replay, retaining the exceptional absorber.
    for x,y in [((2,1),(2,1)),((4,1),(3,5)),((3,5),(4,1))]:
        n=3**x[0]*x[1]+1
        n>>=valuation(n,2)
        z=n-1
        k=valuation(z,2)
        z>>=k
        s=valuation(z,3)
        require((k+s,z//3**s)==y,'native minus cycle')
    for x,y in [((4,1),(4,1)),((2,13),(1,41)),((1,41),(2,13))]:
        n=(5**x[0]*x[1]-1)//3
        n>>=valuation(n,2)
        z=3*n+1
        k=valuation(z,2)
        z>>=k
        s=valuation(z,5)
        require((k+s,z//5**s)==y,'native five cycle')
    for N in (12,24):
        mass=Fraction(1,7)
        require(sum(mass*mass for _ in range(N))==N*mass*mass,'ray energy')
    return out
