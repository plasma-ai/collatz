"""Author derivation: the FIRING WINDOW theorem.

Filed firing condition (positional_height_complexity_fence:120,127):
    Phi(N) := M * H*_w(N) + 1,  nondecreasing, x_N + 1 <= Phi(N);
    the transfer fires at K  <=>  2^K + 2 > Phi(p_w(K)).

THEOREM (firing window).  Let w be aperiodic with p_w(K) >= 2^(hK), let the
envelope satisfy Phi(n) >= 2^(gamma n), and put h_1 := H*_w(2) > 0.  Then every
firing index K satisfies

      log2(M*h_1 - 1)  <  K  <  K_0(gamma, h),

and the window is nonempty only if  M < (2^(K_0) + 1)/h_1.

Lower edge: firing needs 2^K + 2 > M*H*_w(p_w(K)) + 1, i.e. 2^K + 1 > M*H*_w(p_w(K)).
  H*_w nondecreasing and p_w(K) >= K+1 >= 2 (Morse-Hedlund, aperiodic) give
  H*_w(p_w(K)) >= H*_w(2) = h_1, so 2^K + 1 > M*h_1.
Upper edge: the corrected CAP law (verified separately) plus the RATE CEILING.

Consequence: the mechanism can only ever kill realizers of BOUNDED scale M,
with the bound explicit in (gamma,h).  Discharging the residual therefore needs
an ABSOLUTE scale/height bound on the realizer -- which is exactly why the
corpus names "consume absolute burst/H2 positions" as the alternative route.
"""
from fractions import Fraction as F
fails=[]
def ck(n,c,d=''):
    print(("PASS " if c else "FAIL ")+n+(f": {d}" if d else ""))
    if not c: fails.append(n)

# --- Morse-Hedlund: aperiodic => p_w(K) >= K+1.  Verify on real aperiodic words.
def comp(w,K): return len({w[i:i+K] for i in range(len(w)-K+1)})
# Sturmian slope alpha = (sqrt(5)-1)/2, generated EXACTLY: for integer k >= 0,
# floor(k*alpha) = (isqrt(5*k*k) - k)//2 (k*sqrt(5) is irrational for k >= 1,
# so the inner floor commutes with the halving) -- no float decides the word.
from math import isqrt
def _fl(k): return (isqrt(5*k*k)-k)//2
sturm=''.join('1' if _fl(i+1)-_fl(i) else '0' for i in range(4000))
ok=all(comp(sturm,K)>=K+1 for K in range(1,40))
ck("Morse-Hedlund p_w(K) >= K+1 on an aperiodic (Sturmian) word, K<=39", ok,
   f"p_w(1..6)={[comp(sturm,K) for K in range(1,7)]}")
# and a periodic word must violate it eventually (control of the control)
per='10110110110'*400
ck("periodic control: p_w(K) >= K+1 FAILS for large K (so the hypothesis bites)",
   not all(comp(per,K)>=K+1 for K in range(1,40)),
   f"p_per(11..14)={[comp(per,K) for K in range(11,15)]}")

# --- exact K_0 from the proof rule (as verified in C1)
def K0(g,h):
    a,b=h.numerator,h.denominator
    K=1
    while K<=2*10**5:
        if g**b*F(2)**(a*K) > F(K+1)**b and F(2)**a >= F(K+2,K+1)**b: return K
        K+=1
    return None

# --- the window, exactly, over admissible rates (gamma <= lambda=log2(3/2), h <= 1)
print("\n  firing window over admissible rates; h_1 = H*_w(2) taken = 1 (the")
print("  most permissive normalization -- larger h_1 only shrinks the window):")
h1 = F(1)
rows=[]
for g in [F(1,2),F(1,4),F(1,16)]:
    for h in [F(1),F(1,2),F(1,8),F(1,32)]:
        k0=K0(g,h)
        if k0 is None:
            fails.append(f"K_0 missing at {g},{h}"); continue
        Mmax=(F(2)**k0+1)/h1            # window nonempty only if M < this
        rows.append((g,h,k0,Mmax))
        print(f"    gamma={str(g):>5} h={str(h):>4}  K_0={k0:>4}   window = (log2(M*h_1-1), {k0})"
              f"   nonempty only if M < 2^{k0}+1")
        # exactness check: at M*h_1 = 2^k0+1 the window is empty -- no K in
        # [1, k0) has 2^K + 1 > 2^k0 + 1 -- while at M*h_1 = 2^(k0-1) the
        # index K = k0-1 clears the lower edge, all exact integers
        if any(2**K + 1 > 2**k0 + 1 for K in range(1, k0)): fails.append("edge algebra")
        if not any(2**K + 1 > 2**(k0 - 1) for K in range(1, k0)): fails.append("edge sharpness")
ck("\n  edge algebra: at M*h_1 = 2^{K_0}+1 the two edges cross, window EMPTY",
   "edge algebra" not in fails,
   "checked exactly per pair: no K in [1, K_0) has 2^K + 1 > 2^{K_0} + 1")
ck("  edge sharpness: at M*h_1 = 2^{K_0-1} the window is inhabited by K = K_0-1",
   "edge sharpness" not in fails,
   "checked exactly per pair: 2^{K_0-1} + 1 > 2^{K_0-1}")

# --- so: for every admissible (gamma,h) the mechanism's reach in M is FINITE and explicit
ck("mechanism reach in M is finite and explicit for every admissible rate pair",
   all(r[2] is not None for r in rows), f"K_0 found for all {len(rows)} pairs")

# --- and the rate ceiling forbids the degenerate rescue K_0 = 1
ck("rate ceiling (verified separately): K_0 >= 3, so the window's upper edge is >= 3",
   min(r[2] for r in rows) >= 3, f"min K_0 over table = {min(r[2] for r in rows)}")

print("\nFIRING_WINDOW " + ("PASS" if not fails else "FAIL "+"; ".join(fails[:4])))
raise SystemExit(1 if fails else 0)
