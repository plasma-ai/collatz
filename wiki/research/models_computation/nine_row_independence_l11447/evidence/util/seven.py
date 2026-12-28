"""Seven-row filter with less restrictive Galois averages. Requires six_cert.py."""
from math import gcd, lcm
from itertools import combinations_with_replacement as triples
from six_cert import envelope,costs,tri,B,TAIL,CAP
def chi(t):
    return 1 if t%8 in (1,7) else -1

def sieve(P):
    # For a phase of order N, extra rotations mix its divisor orders.
    # Compute totients for all orders, precompute divisors.
    limit=max(P)
    phi=[0]*(limit+1)
    ds={n:[] for n in P }
    for t in range(1,limit+1):
        phi[t]+=t
        for n in range(t+t,limit+1,t):
            phi[n]-=phi[t]
            if n in ds:ds[n].append(t)
        if t in ds:ds[t].append(t)
    def cost(n,m,sgn):
        if n%8:
            ts=[t for t in ds[n] if gcd(n//t,m)==1]
            den=sum(phi[t] for t in ts)
            num=sum(phi[t]*(CAP if t==1 else P[t][0] if t in P else TAIL) for t in ts)
            return (num+den-1)//den
        signs={sgn*chi(i) for i in range(1,min(8,n//(2*m))+1) if gcd(i,n)==1}
        if n//(2*m)>8:signs={-1,1}
        # Each reduced order t has phi(t)/2 eligible residues for that character.
        worst=0
        for sign in signs:
            num=den=0
            for t in ds[n]:
                r=n//t
                if gcd(r,m)!=1:continue
                assert t%8==0
                idx=1 if chi(r)==sign else 2
                num+=phi[t]*(P[t][idx] if t in P else TAIL)
                den+=phi[t]
            worst=max(worst,(num+den-1)//den)
        return worst
    def test(m,sgn):
        W={n:cost(n,m,sgn) for n in P if n>=2*m}
        H=max(max(W.values()),TAIL)
        if 36*H<B:return 'edge'
        if 12*(H+2*TAIL)>=B:return 'open'
        for i,j in triples([i for i in W if W[i]>TAIL],2):
            L=lcm(i,j)
            if 12*(W[i]+W[j]+TAIL)>=B:
                for t in range(2*m,L+1):
                    if L%t==0 and tri(i,j,t) and 12*(W[i]+W[j]+W.get(t,TAIL))>=B:return 'open'
            elif any(12*(W[i]+W[j]+W[t])>=B and tri(i,j,t) for t in W if W[t]>TAIL):
                return 'open'
        return 'triangle'
    for sign in (1,-1):
        d={k:[] for k in ('edge','triangle','open')}
        for m in range(4,181,8):d[test(m,sign)].append(m)
        print(sign,d)
if __name__=='__main__':
    C,P=costs(envelope())
    sieve(P)
