#!/usr/bin/env python3
"""Grader spot-checks for L325 as of 2026-09-18 (independent of author and reviewer code)."""
from fractions import Fraction
from decimal import Decimal, getcontext
getcontext().prec = 50
fails = []
def chk(name, ok):
    print(("ok   " if ok else "FAIL ") + name)
    if not ok: fails.append(name)

def T(x): return (3*x+1)//2 if x % 2 else x//2
def odd_pts(x0, cap=10**6):
    pts=[x0]; vals=[]
    while pts[-1] != 1 and len(pts) < cap:
        m = 3*pts[-1]+1; v=0
        while m % 2 == 0: m//=2; v+=1
        pts.append(m); vals.append(v)
    return pts, vals

# (b) mod 3 on seeds neither program used: odd seeds in (3e5, 3e5+40000], and 3*10^k+3 seeds
ok=True
for x0 in range(300_001, 340_001, 2):
    pts, vals = odd_pts(x0, 50)
    for j in range(1, len(pts)):
        if pts[j] % 3 != (1 if vals[j-1] % 2 == 0 else 2): ok=False
chk("(b) x_j == (-1)^{v_{j-1}} mod 3, odd seeds 3e5..3.4e5, 50 points", ok)
ok=True
for x0 in [3, 9, 27, 3**7, 3**10+... if False else 3**10, 10**6+3, 999_999_999_999_999_999_999]:
    if x0 % 2 == 0: x0 += 1
    pts,_ = odd_pts(x0, 20000)
    div=[j for j,x in enumerate(pts) if x % 3 == 0]
    if div != ([0] if x0 % 3 == 0 else []): ok=False
chk("(b) only index 0 can be divisible by 3 on assorted seeds incl. 10^24-scale", ok)

# (c) constants: analytic sup of 3t/ln(1+t) on (0,1/3] is at t=1/3 (ratio increasing); 1/ln(4/3) < 18/5
r = 1/((Decimal(4)/Decimal(3)).ln())
chk(f"(c) 1/ln(4/3) = {r:.6f} < 18/5 = 3.6", r < Decimal("3.6"))
# monotonicity of t/ln(1+t) on a grid (so sup is at t=1/3, inf is the limit 1 at t->0)
prev = None; ok=True
for k in range(1, 2001):
    t = Decimal(k)/Decimal(6000)
    q = t/((1+t).ln())
    if prev is not None and q <= prev: ok=False
    prev = q
chk("(c) t/ln(1+t) increasing on (0,1/3] grid -> constants 3 (inf) and 18/5 (> sup) hold", ok)
# derivative identity for ln(1+t) >= t - t^2/2: f'(t) = 1/(1+t) - 1 + t = t^2/(1+t)
t = Fraction(3,7)
chk("(c) 1/(1+t) - 1 + t == t^2/(1+t) (rational identity check)", 1/(1+t) - 1 + t == t*t/(1+t))

# (I1),(I2) and 3 ln P_p <= S_p <= (18/5) ln P_p on seeds not used by author or reviewer
ok_i=True; ok_c=True
for seed in [31, 703, 10971, 2**25 - 1, 3**12 + 2]:
    pts, vals = odd_pts(seed)
    e=0; P=Fraction(1); S=Fraction(0); Rsum=Fraction(0); lnP=Decimal(0)
    for p in range(1, len(pts)):
        xj=pts[p-1]; e+=vals[p-1]; P *= 1+Fraction(1,3*xj); S += Fraction(1,xj)
        Rsum += Fraction(2**(e-vals[p-1]), 3**(p-1))
        lnP += (1 + Decimal(1)/Decimal(3*xj)).ln()
        y = Fraction(pts[p]*2**e, 3**p)
        if 2**e*pts[p] != 3**p*seed*P or y != seed*P or y != seed + Rsum/3: ok_i=False
        Sd = Decimal(S.numerator)/Decimal(S.denominator)
        if not (3*lnP <= Sd + Decimal("1e-30") and Sd <= Decimal(18)/5*lnP + Decimal("1e-30")): ok_c=False
chk("(I1)/(I2) exact on five fresh orbits", ok_i)
chk("(c) 3 ln P_p <= S_p <= (18/5) ln P_p on five fresh orbits (Decimal, 50 digits)", ok_c)

# (e) ledger, hand example and a random-ish sample with W negative and positive
chk("(e) hand: x=3, T(3)=5, N=1, O=1: 3*3*(10/9) == 5*2", Fraction(3)*3*Fraction(10,9) == 5*2)
ok_l=True; ok_t=True; ntame=0
for seed in [31, 703, 10971, 77671]:
    traj=[seed]
    while traj[-1]!=1: traj.append(T(traj[-1]))
    L=len(traj)
    for s0 in range(0, L-1, 7):
        Pw=Fraction(1); O=0
        for k in range(s0+1, L):
            x=traj[k-1]
            if x%2: Pw*=1+Fraction(1,3*x); O+=1
            N=k-s0
            if traj[k]*2**N != traj[s0]*3**O*Pw: ok_l=False
            for W in (-2,0,3):
                if 3**O <= 2**(N+W):
                    ntame+=1
                    if traj[k] > traj[s0]*Fraction(2)**W*Pw: ok_t=False
chk("(e) window ledger x_k 2^N = x_{s0} 3^O P_win, four fresh trajectories", ok_l)
chk(f"(e) tame => x_k <= x_{{s0}} 2^W P_win at {ntame} tame instances", ok_t)

# (c)(5) prefix bracket strict on finite prefixes (statement writes it for full sums; see Finding 1)
ok=True
for seed in [31, 703, 10971]:
    pts,_=odd_pts(seed); blocks={}; S=Fraction(0)
    for x in pts:
        j=x.bit_length()-1; blocks[j]=blocks.get(j,0)+1; S+=Fraction(1,x)
        lo=sum(Fraction(c,2**(jj+1)) for jj,c in blocks.items()); hi=sum(Fraction(c,2**jj) for jj,c in blocks.items())
        if not (lo < S <= hi): ok=False
chk("(c)(5) prefix bracket strict-left / non-strict-right on three fresh orbits", ok)

print("GRADER SPOT-CHECKS:", "ALL PASS" if not fails else f"FAILURES {fails}")
raise SystemExit(0 if not fails else 1)
