"""How far is the realized offset word from the rigid-rotation (Sturmian) coding,
as a function of height?  The ideal model's threshold is 2*M*(3/2)^(k-1); the
true one is 2*n_{k-1} = 2*(M*(3/2)^(k-1) - theta_{k-1}).  The discrepancy window
has width 2*theta < 2 while the length class grows like (3/2)^k, so the
disagreement density must decay geometrically.  Measured, not assumed.
"""
from decimal import Decimal, getcontext
import math
getcontext().prec = 60
LN_R = Decimal(str(math.log(1.5))); LN_2 = Decimal(str(math.log(2)))
LOG_R_2 = LN_2 / LN_R; THRESH = LOG_R_2 - 1

class B0:
    def __init__(self): self.b=[1]
    def ell(self,n):
        while self.b[-1]<=n: self.b.append(-((-3*self.b[-1])//2))
        lo,hi=0,len(self.b)-1
        while lo<hi:
            m=(lo+hi+1)//2
            if self.b[m]<=n: lo=m
            else: hi=m-1
        return lo+1
    def n(self,k):
        while len(self.b)<k: self.b.append(-((-3*self.b[-1])//2))
        return self.b[k-1]
B=B0()

def M(terms=300):
    n,m=1,Decimal(2)/Decimal(3)
    for k in range(1,terms):
        e=n%2; n=(3*n+e)//2; m+=Decimal(e)*(Decimal(2)/3)**(k+1)/2
    return m
Mv=M(); C=-(Mv.ln()/LN_R)

# len = floor(log_r n + C) : exceptions per height
exc=[]; tot=0
for k in range(4,45):
    lo,hi=B.n(k),B.n(k+1)-1
    bad=0; cnt=0
    for x in range(lo,min(hi,lo+40000)+1):
        cnt+=1
        if int((Decimal(x).ln()/LN_R)+C)!=k: bad+=1
    exc.append((k,bad,cnt)); tot+=bad
print(f"LEN_FORMULA_EXCEPTIONS total={tot} by_height={[(k,b) for k,b,_ in exc if b]}")

# offset criterion: true (2*n_{k-1}) vs ideal (2*M*(3/2)^{k-1})
rows=[]
for k in range(5,60):
    true_t=2*B.n(k-1)
    ideal=2*Mv*(Decimal(3)/2)**(k-1)
    lo,hi=B.n(k),B.n(k+1)-1
    width=abs(ideal-Decimal(true_t))
    clsz=hi-lo+1
    # integers in the class strictly between the two thresholds = disagreements
    a,b=sorted([Decimal(true_t),ideal])
    d=max(0, min(int(b-Decimal("1e-30")), hi) - max(int(a.__ceil__()), lo) + 1)
    rows.append((k,clsz,float(width),d))
print("HEIGHT  class_size  |true-ideal|  disagreeing_even_x")
for k,c,w,d in rows[:6]+rows[-6:]:
    print(f"{k:5d} {c:11d} {w:13.6f} {d:8d}")
print(f"DISAGREEMENT_SUM_over_k5..59={sum(d for _,_,_,d in rows)} "
      f"max_width={max(w for _,_,w,_ in rows):.6f} "
      f"last_10_disagreements={[d for _,_,_,d in rows[-10:]]}")
