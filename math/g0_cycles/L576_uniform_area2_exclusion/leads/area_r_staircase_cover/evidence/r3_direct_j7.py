"""2.4 CONVERGE — direct exhaustive r=3 hit scan at j=7 (a Cond_3 level).

Pure definition-first check: no cover, no certificate.  If the generalized
staircase claim is right, this must return zero hits.
"""
import itertools
from decimal import Decimal, getcontext
getcontext().prec = 200
x = Decimal(3).ln()/Decimal(2).ln()
CF=[]
for _ in range(12):
    a=int(x); CF.append(a); x=1/(x-a)
Q=[1,1]; P=[1,2]
for k in range(2,12):
    Q.append(CF[k]*Q[k-1]+Q[k-2]); P.append(CF[k]*P[k-1]+P[k-2])
j=7; q,p=Q[j],P[j]
w={0:[1],1:[2]}
for k in range(2,j+1): w[k]=w[k-1]*CF[k]+w[k-2]
letters=w[j]
hs=[0]
for e in letters: hs.append(hs[-1]+e)
D=abs(2**p-3**q)
pow3=[pow(3,q-1-m,D) for m in range(q)]
pow2=[pow(2,hs[m],D) for m in range(q)]
inv2=pow(2,-1,D)
rho0=sum(pow3[m]*pow2[m] for m in range(q))%D
# per-seam increments, both signs, precomputed
inc={}
for s in range(1,q):
    inc[(s,1)]=pow3[s]*pow2[s]%D
    inc[(s,-1)]=(-pow3[s]*pow2[s]*inv2)%D
hits=[]; total=0
rng=range(1,q)
for s1,s2,s3 in itertools.combinations(rng,3):
    a1p=inc[(s1,1)]; a1m=inc[(s1,-1)]
    b2p=inc[(s2,1)]; b2m=inc[(s2,-1)]
    c3p=inc[(s3,1)]; c3m=inc[(s3,-1)]
    for x1 in (a1p,a1m):
        for x2 in (b2p,b2m):
            base=(rho0+x1+x2)%D
            for x3 in (c3p,c3m):
                total+=1
                if (base+x3)%D==0:
                    hits.append((s1,s2,s3))
print("2.4")
print(f"j={j} q={q} interior-seam triples x 8 signs: configs={total} HITS={len(hits)}")
print("hits:",hits[:10])
print("VERDICT: zero hits confirms the generalized area-3 exclusion at j=7 directly."
      if not hits else "VERDICT: HITS FOUND -- the area-3 claim is FALSE at j=7.")
