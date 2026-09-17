"""Census: what is left at r >= 2 seams.

L372 clause (ii) names the boundary "the two-defect corner/STRADDLE 4-term
S-unit family".  This run makes "straddle" quantitative.

The two-shift cover generalizes verbatim to r moved seams: the collapse has r+1
monomials, one global shift t in {0,1} is applied, the common 2- and 3-content is
removed, each term must be < M/(r+1), and nonvanishing needs a W2 (exactly one
2-exponent zero) or W3 (exactly one 3-exponent zero) witness.  The T-shift wants
every seam LARGE (s >= q' + Q + C), the H-shift wants every seam SMALL
(s <= q - Q - C).  So:

  * all seams inside the common window  ->  covered;
  * seams on both sides of it (a STRADDLE) ->  no single shift serves them;
  * and with r+1 >= 3 terms the W2/W3 witness can fail outright.

Census: at r = 2 with unit defects, how big is each class?
"""
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import combinations, product
getcontext().prec = 120
y = Decimal(3).ln() / Decimal(2).ln(); CF = []
for _ in range(14):
    a = int(y); CF.append(a); y = 1/(y-a)
CONV, pm, qm, pn, qn = [(CF[0],1)], 1, 0, CF[0], 1
for a in CF[1:]:
    pm, qm, pn, qn = pn, qn, a*pn+pm, a*qn+qm
    CONV.append((pn,qn))
def log3(n):
    return Fraction(int((Decimal(n).ln()/Decimal(3).ln()).scaleb(40)),10**40)+Fraction(1,10**12)
def sw(j):
    s={0:(1,),1:(2,)}
    for k in range(2,j+1): s[k]=s[k-1]*CF[k]+s[k-2]
    return list(s[j])
def rho_div(D,w):
    k,E,t=len(w),[0],0
    for e in w: t+=e; E.append(t)
    c=max(0,-min(E[:k]))
    return sum(3**(k-1-i)<<(E[i]+c) for i in range(k))%D==0

for j in (5, 6, 7):
    p,q = CONV[j]; pp,qp = CONV[j-1]; qn_ = CONV[j+1][1]
    D=(1<<p)-3**q; M=abs(D); D1=(1<<pp)-3**qp; Q=log3(qn_)
    w=sw(j); E=[0]
    for e in w: E.append(E[-1]+e)
    lo = qp + Q + 5          # T wants every seam >= lo
    hi = q - Q - 5           # H wants every seam <= hi
    cls = {"in_window":0, "all_small":0, "all_large":0, "straddle":0}
    closed = {"in_window":0, "all_small":0, "all_large":0, "straddle":0}
    nowit = 0
    hits = 0
    checked_direct = 0
    for s1, s2 in combinations(range(1, q+1), 2):
        for d1, d2 in product((1,-1), repeat=2):
            small = [s for s in (s1,s2) if s < lo]
            large = [s for s in (s1,s2) if s > hi]
            k = ("straddle" if (small and large) else
                 "in_window" if (not small and not large) else
                 "all_small" if small else "all_large")
            cls[k]+=1
            # generalized cover: 3 monomials, one shift
            mono=[( (-1)**j, 1, p+pp-2, 0)]
            for s,d in ((s1,d1),(s2,d2)):
                V = E[s] - (1 if d<0 else 0)
                mono.append((d*(1 if D1>0 else -1), abs(D1), V, q-1-s))
            fired=False
            for t in (0,1):
                A=[mono[0][2]] + [mono[i][2]+t*p for i in (1,2)]
                G=[mono[0][3]] + [mono[i][3]-t*q for i in (1,2)]
                lam,nu=min(A),min(G)
                e=[x-lam for x in A]; f=[x-nu for x in G]
                terms=[mono[i][1]*(1<<e[i])*3**f[i] for i in range(3)]
                val=sum(mono[i][0]*terms[i] for i in range(3))
                ez=[i for i in range(3) if e[i]==0]; fz=[i for i in range(3) if f[i]==0]
                wit=(val%2!=0) if len(ez)==1 else ((val%3!=0) if len(fz)==1 else False)
                if all(3*x < M for x in terms) and wit:
                    assert 0 < abs(val) < M and val % D != 0
                    fired=True; break
            if fired: closed[k]+=1
            else: nowit+=1
            if (s1+s2+d1) % 97 == 0:      # bounded direct cross-check sample
                z=list(w)
                for s,d in ((s1,d1),(s2,d2)):
                    raw = 0 if s==q else s
                    z[(raw-1)%q]+=d; z[raw]-=d
                checked_direct+=1
                h = rho_div(D,z); hits += h
                assert not (h and fired), (j,s1,s2,d1,d2)
    tot=sum(cls.values())
    print(f"j={j} q={q} window=[{float(lo):.1f},{float(hi):.1f}] r=2 configs={tot}")
    for k in cls:
        print(f"    {k:<10} {cls[k]:>8}  closed {closed[k]:>8} "
              f"({100*closed[k]/cls[k] if cls[k] else 0:.1f}%)")
    print(f"    residual (no certificate) = {nowit}  "
          f"direct-sampled {checked_direct} words, hits {hits}")
