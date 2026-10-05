"""Grader spot-check for L329 as of 2026-09-18. Third route where possible."""
import sys, random
from fractions import Fraction as F
from itertools import product
bad = []
def chk(n, ok, d=""):
    print(f"  [{'ok' if ok else 'FAIL'}] {n}" + (f" -- {d}" if d and not ok else ""))
    if not ok: bad.append(n)
b = lambda j: (2**(j+2)-2)//3
c = lambda j: F(2**(j+2)-1, 3)
emin = lambda L: (L-1) + (L-1)//2
def lstar(j):
    L = 1
    while emin(L) < j+1: L += 1
    return L
# --- W via 3x3 transfer matrix (third route) ---
def matmul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
# states: 0 = ends in 1, 1 = ends in exactly one 2, 2 = ends in 22. row->col allowed
M = [[0,1,0],[1,0,1],[1,0,0]]  # from state r, append: 1->(only from 2-states), 2->...
# Simpler: compute W(m) by walking vectors
def W_tm(limit):
    out=[1,2]
    vec=[1,1,0]  # length-1 words: "1","2"
    for m in range(2, limit+1):
        vec=[vec[1]+vec[2], vec[0], vec[1]]
        out.append(sum(vec))
    return out
W = W_tm(1500)
def W_brute(m): return sum(1 for w in product("12",repeat=m) if "11" not in "".join(w) and "222" not in "".join(w))
chk("W transfer-matrix == brute, m<=14", all(W[m]==W_brute(m) for m in range(15)))
chk("W(0..7)", W[:8]==[1,2,3,4,5,7,9,12])
chk("W recurrence m=4..600", all(W[m]==W[m-2]+W[m-3] for m in range(4,601)))
chk("3^m W(m) <= 2*4^m, m<=600", all(3**m*W[m] <= 2*4**m for m in range(601)))
# --- (b) bracket: for every admissible word, E in [m+floor(m/2), m+ceil(2m/3)] and tight ---
for m in range(0, 13):
    Es=[sum(int(ch) for ch in "".join(w)) for w in product("12",repeat=m) if "11" not in "".join(w) and "222" not in "".join(w)]
    lo, hi = m + m//2, m + -(-2*m//3)
    if not (min(Es)==lo and max(Es)==hi): chk(f"E bracket exact m={m}", False, f"{min(Es)},{max(Es)} vs {lo},{hi}")
chk("E bracket exact (both ends attained) for m<=12", True)
# --- (a) exact complement, both parities ---
chk("ceil((2^{j+2}-1)/3) == b_j+1, j=0..2000", all(-(-(2**(j+2)-1)//3)==b(j)+1 for j in range(2001)))
# --- Lemma T: algebraic injectivity step + forward set size (N<=16) ---
def T(x): return (3*x+1)//2 if x&1 else x//2
def pv(x,N):
    out=[]
    for _ in range(N): out.append(x&1); x=T(x)
    return tuple(out)
ok=True
for N in range(1,17):
    ok &= len({pv(x,N) for x in range(2**N)}) == 2**N
chk("Lemma T: 2^N distinct parity vectors on Z/2^N, N<=16", ok)
ok=True
for N in range(1,12):
    for x in range(2**(N+1)):
        for xp in range(2**(N+1)):
            if (x&1)==(xp&1) and (T(x)-T(xp))%(2**N)==0 and (x-xp)%(2**(N+1))!=0: ok=False
chk("Lemma T step: same parity & T(x)==T(x') mod 2^N => x==x' mod 2^{N+1}, N<=11", ok)
# --- (c) run-count law + cross-orbit pinning on a different orbit family ---
def runs(seed):
    x=seed; out=[]; j=x.bit_length()-1; entry=x; word=[]
    seen=set()
    while x!=1:
        if x in seen: raise RuntimeError
        seen.add(x)
        y=3*x+1; low=y & -y; v=low.bit_length()-1; x=y//low
        jj=x.bit_length()-1
        if jj==j: word.append(v)
        else: out.append((j,entry,tuple(word))); j=jj; entry=x; word=[]
    out.append((j,entry,tuple(word)))
    return out
rng=random.Random(20260918)
seeds=[2**k+1 for k in range(3,64,2)]+[rng.randrange(2**40,2**64)|1 for _ in range(400)]+[2**k-1 for k in range(3,40,2)]
law_ok=True; pin_ok=True; classes={}
for s in seeds:
    byj={}
    for j,e,w in runs(s):
        if j<2: continue
        byj.setdefault(j,[]).append((e,w))
        for m in range(1,len(w)+1):
            classes.setdefault((j,w[:m]),set()).add(e)
    for j,lst in byj.items():
        top=max(len(w)+1 for _,w in lst)
        for L in range(2,top+1):
            R=sum(1 for _,w in lst if len(w)+1>=L)
            if R > W[L-1]*max(1,2**(j+1-emin(L))): law_ok=False
for (j,w),es in classes.items():
    E=sum(w)
    if len({e%2**E for e in es})!=1: pin_ok=False
chk(f"(c) run-count law on {len(seeds)} seeds (2^k+1, 2^k-1, random 40..64-bit)", law_ok)
chk(f"cross-orbit pinning: {sum(1 for v in classes.values() if len(v)>1)} multi-entry (j,prefix) classes agree mod 2^E", pin_ok)
# --- (d) constants ---
d2=lambda L0: F(32*(L0+1)**2)*F(2,9)**(L0-1)
chk("delta(10)<8/100, delta(15)<1/400, delta(20)<1/10000 (squared exact)", d2(10)<F(8,100)**2 and d2(15)<F(1,400)**2 and d2(20)<F(1,10000)**2)
chk("delta(10)=1408/3^9, delta(20)=86016/3^19", d2(10)==F(1408,3**9)**2 and d2(20)==F(86016,3**19)**2)
ok=True
for j in range(2,300):
    for L in range(2,lstar(j)):
        m=L-1; lhs=W[m]*2**(j+1-emin(L))
        ok &= lhs**2 * 9**m <= 2**(2*j+5+m)
chk("(d) W(L-1)2^{j+1-E_min} <= 2^{j+5/2}(sqrt2/3)^{L-1}, all L<L*(j), j<300", ok)
# --- (e) chain ---
chk("2^79<3^50", 2**79<3**50)
ok=True
for j in range(2,2001):
    m=lstar(j)-1
    ok &= emin(m+1)>=j+1 and emin(m)<j+1 and 3*m<=2*(j+1)+6 and W[m]**25 < 6**25*2**(7*(j+1))
chk("L*(j) minimal, L*(j)-1<=(2/3)(j+1)+2, W(L*-1)^25<6^25 2^{7(j+1)}, j<=2000", ok)
# --- Finding 1: (f) witness and repair ---
f1=lambda x:(3*x+1)/2; f2=lambda x:(3*x+1)/4
chk("j=2: (b_2,c_2)=(4,5) maps under (3x+1)/4 to (13/4,4), below 2^2", b(2)==4 and c(2)==5 and f2(F(4))==F(13,4) and f2(F(5))==4)
chk("(b_j,c_j) nondegenerate and f2 image <= 2^j, j=2..60", all(b(j)<c(j) and f2(c(j))==2**j for j in range(2,61)))
chk("corrected split: f1[2^j,c_j)->[.,2^{j+1}), f2[c_j,2^{j+1})->[2^j,.) inside block, j=2..300",
    all(2**j<=f1(F(2**j)) and f1(c(j))==2**(j+1) and f2(c(j))==2**j and f2(F(2**(j+1)))<2**(j+1) for j in range(2,301)))
# corrected greedy induction with the OPPOSITE choice rule (prefer high side), tracking the start interval
def greedy_high(j,M):
    lo,hi=F(2**j),F(2**(j+1)); cj=c(j)
    p,r=F(1),F(0); A,B=lo,hi; word=[]
    for _ in range(M):
        cl,ch=p*A+r,p*B+r
        hi_iv=(max(cl,cj),ch); lo_iv=(cl,min(ch,cj))
        if hi_iv[0]<hi_iv[1]: nl,nh=hi_iv; v=2
        elif lo_iv[0]<lo_iv[1]: nl,nh=lo_iv; v=1
        else: return None
        A,B=(nl-r)/p,(nh-r)/p
        if v==1: p,r=p*F(3,2),r*F(3,2)+F(1,2)
        else: p,r=p*F(3,4),r*F(3,4)+F(1,4)
        word.append(v)
    return word,(A,B)
ok=True
for j in range(2,11):
    res=greedy_high(j,200)
    if res is None: ok=False; continue
    w,(A,B)=res; x=(A+B)/2; lo,hi=F(2**j),F(2**(j+1))
    good = lo<x<hi
    for v in w:
        x = f1(x) if v==1 else f2(x)
        good &= lo<x<hi
    s="".join(map(str,w)); ok &= good and "11" not in s and "222" not in s
chk("corrected (f) induction (high-side-preferred rule) to 200 letters, exact realizer, no 11/222, j=2..10", ok)
# literal proof (b_j split), high-side-preferred: does it break?
def greedy_b(j,M):
    lo,hi=F(2**j),F(2**(j+1)); bj=F(b(j)); I=(lo,hi)
    for k in range(M):
        cl,ch=I; hi_iv=(max(cl,bj),ch); lo_iv=(cl,min(ch,bj))
        if hi_iv[0]<hi_iv[1]: img=(f2(hi_iv[0]),f2(hi_iv[1]))
        elif lo_iv[0]<lo_iv[1]: img=(f1(lo_iv[0]),f1(lo_iv[1]))
        else: return k
        if not (lo<=img[0] and img[1]<=hi): return k
        I=img
    return M
print("      literal b_j split, high-side-preferred: letters before leaving block:", {j:greedy_b(j,300) for j in range(2,10)})
# j=2,3 have no internal letters
chk("j=2,3: no odd x in B_j has an in-block Syracuse image", all(not (2**j <= (3*x+1)//((3*x+1)&-(3*x+1)) < 2**(j+1)) for j in (2,3) for x in range(2**j+1,2**(j+1),2)))
print("ALL OK" if not bad else f"FAILURES: {bad}")
sys.exit(1 if bad else 0)
