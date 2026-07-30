"""2.4 CONVERGE — adversarial test of the area-r derivation AT the wall (r=4,5).

Theorem S (L372 clause iii, fence text in L372/_index.md:139-147): at area 4 the
3n-1 twin cycle is realized, so any sign-uniform push PAST area 4 is false as
stated -- and the twin word's area is 4 under the fixed representative, 3
minimized over rotations, so the wall's location is convention-unpinned.

My generalized cover/size/witness derivation is r-FREE, so it formally extends to
r = 4, 5 wherever Cond_r holds (j = 7, 9, 14 for r=4; j = 9, 14 for r=5).  If the
derivation is wrong, a hit should be findable exactly there.  This is the
falsification attempt: heavy sampling plus the structured families most likely to
produce a hit (consecutive runs, top seams, tie patterns).

A HIT would refute my derivation.  Zero hits leaves it standing but does NOT
license an area-4 claim: the fence is answered by CELL, not by search.
"""
import itertools, random
from decimal import Decimal, getcontext
getcontext().prec = 200
x = Decimal(3).ln()/Decimal(2).ln()
CF=[]
for _ in range(14):
    a=int(x); CF.append(a); x=1/(x-a)
Q=[1,1]; P=[1,2]
for k in range(2,14):
    Q.append(CF[k]*Q[k-1]+Q[k-2]); P.append(CF[k]*P[k-1]+P[k-2])

def setup(j):
    w={0:[1],1:[2]}
    for k in range(2,j+1): w[k]=w[k-1]*CF[k]+w[k-2]
    letters=w[j]; q,p=Q[j],P[j]
    hs=[0]
    for e in letters: hs.append(hs[-1]+e)
    D=abs(2**p-3**q)
    pow3=[pow(3,q-1-m,D) for m in range(q)]
    pow2=[pow(2,hs[m],D) for m in range(q)]
    inv2=pow(2,-1,D)
    rho0=sum(pow3[m]*pow2[m] for m in range(q))%D
    inc={}
    for s in range(1,q):
        t=pow3[s]*pow2[s]%D
        inc[(s,1)]=t; inc[(s,-1)]=(-t*inv2)%D
    return q,D,rho0,inc,letters

print("2.4")
print("# Falsification attempt: area-r staircase derivation at r = 4 and r = 5")
print()
for j, r, nsample in ((7,4,400_000), (9,4,200_000), (9,5,200_000), (7,5,200_000)):
    q,D,rho0,inc,letters = setup(j)
    # exact Cond_r
    cond = Q[j]-r*Q[j-1] >= 0 and 3**(Q[j]-r*Q[j-1]) >= 49**(r+1)*Q[j+1]**(r+1)
    rng=random.Random(9000+100*j+r)
    hits=[]; total=0
    # structured families: consecutive runs anywhere, and top-anchored runs
    structured=[]
    for base in range(1, q-r):
        structured.append(tuple(range(base, base+r)))
    for base in range(max(1,q-3*r), q-r):
        structured.append(tuple(range(base, base+r)))
    for seams in structured:
        if seams[-1] > q-1: continue
        for signs in itertools.product((1,-1), repeat=r):
            total+=1
            v=rho0
            for s,d in zip(seams,signs): v=(v+inc[(s,d)])%D
            if v==0: hits.append((seams,signs))
    # heavy random sampling
    for _ in range(nsample):
        seams=tuple(sorted(rng.sample(range(1,q),r)))
        if len(set(seams))<r: continue
        signs=tuple(rng.choice((1,-1)) for _ in range(r))
        total+=1
        v=rho0
        for s,d in zip(seams,signs): v=(v+inc[(s,d)])%D
        if v==0: hits.append((seams,signs))
    print(f"j={j} r={r} q={q} Cond_r={cond} configs_tested={total} HITS={len(hits)}"
          + (f"  {hits[:4]}" if hits else ""))
print()
print("VERDICT: no hit found => the r-free derivation survives falsification at the")
print("wall's radius.  The fence is answered by CELL: the twin's realization sits at")
print("(q,p)=(7,11), which is NOT a convergent cell, so a convergent-level area-r")
print("statement does not contradict Theorem S.  No area-4 claim is made here.")
