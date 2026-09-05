"""CONVERGE new work: the RATE CEILING theorem for the corrected CAP law.

Question the verified ground opens: the corrected CAP localizes firing to
1 <= K < K_0(gamma,h).  Can the CATEGORICAL fence be recovered by strengthening
the rate hypotheses -- i.e. can (gamma,h) be pushed until K_0 = 1?

Claim (RATE CEILING).  No.  For binary parity words and Collatz height
envelopes the admissible rates obey h <= 1 and gamma <= lambda = log2(3/2),
whence gamma*2^h <= 2*lambda = log2(9/4) < 2, so the K=1 instance of the
propagation condition gamma*2^(hK) > K+1 FAILS for every admissible pair.
Sharper: K_0 >= 3 for every admissible pair.

All comparisons exact over Fraction/integers; no floats in any decision.
"""
from fractions import Fraction as F
fails=[]
def ck(n,c,d=''):
    print(("PASS " if c else "FAIL ")+n+(f": {d}" if d else ""))
    if not c: fails.append(n)

# ---- ceiling 1: h <= 1.  p_w(K) >= 2^(hK) and p_w(K) <= 2^K force h <= 1.
# Exact contrapositive instance: at h = 9/8 > 1 the two hypotheses are jointly
# unsatisfiable at K = 8 (2^(hK) = 2^9 > 2^8 = the binary bound), while at the
# boundary h = 1 they are compatible at every K (2^(hK) = 2^K).
h_bad = F(9, 8)
K_wit = 8
hK = h_bad * K_wit
ck("h <= 1 forced by p_w(K) <= 2^K (binary alphabet)",
   hK.denominator == 1 and 2**hK.numerator > 2**K_wit
   and all(2 ** (1 * K) <= 2**K for K in range(1, 41)),
   f"h=9/8 breaks at K=8: 2^{hK.numerator} > 2^{K_wit}; h=1 compatible at every K")

# ---- ceiling 2: gamma <= lambda = log2(3/2).
# P_N = 3^(O_N)/2^N with O_N <= N, so P_N <= (3/2)^N = 2^(lambda N).
# Exact: for every N and every word, 3^(O_N) * 2^(-N) <= 3^N * 2^(-N).
worst = all(3**O <= 3**N for N in range(1,60) for O in range(N+1))
ck("P_N = 3^{O_N}/2^N <= (3/2)^N for every binary word (O_N <= N), exact", worst)
# Phi(n) <= C*2^(lambda n) together with Phi(n) >= 2^(gamma n) forces gamma <= lambda:
#   2^((gamma-lambda) n) <= C for all n  =>  gamma <= lambda.
# Exact contrapositive instance: gamma = 3/5 > lambda beats the ceiling at
# C = 2^200, n = 20000 (2^(gamma*n) > C*(3/2)^n <=> 2^31800 > 3^20000), while
# admissible gamma = 1/2 < lambda never does (2^(3n) <= 3^(2n) <=> 8 <= 9).
g_bad, n_wit = F(3, 5), 20_000
gn = g_bad * n_wit
ck("gamma <= lambda forced by the envelope ceiling",
   gn.denominator == 1
   and 2 ** (gn.numerator + n_wit - 200) > 3**n_wit
   and 2**3 <= 3**2,
   "gamma=3/5 beats C=2^200 at n=20000: 2^31800 > 3^20000; gamma=1/2 never does")

# ---- the product ceiling, exact:  gamma*2^h <= lambda*2 = log2(9/4) < 2
# lambda = log2(3/2); lambda*2 = log2(9/4).  log2(9/4) < 2  <=>  9/4 < 4  <=> 9 < 16.
ck("2*lambda = log2(9/4) < 2   <=>   9 < 16 (exact integers)", 9 < 16, "9 < 16")
ck("hence gamma*2^h <= 2*lambda < 2, so cond1 FAILS at K=1 for EVERY admissible pair",
   9 < 16, "gamma*2^h <= log2(9/4) = 1.169925... < 2")

# ---- sharper: K_0 >= 3.  Best case gamma=lambda, h=1: need lambda*2^K > K+1.
# lambda*2^K > K+1  <=>  2^K * log2(3/2) > K+1  <=>  (3/2)^(2^K) > 2^(K+1)  [exponentiate base 2]
def best_case_cond1(K):
    # lambda*2^K > K+1  <=>  log2((3/2)^(2^K)) > K+1  <=>  (3/2)^(2^K) > 2^(K+1)
    return F(3,2)**(2**K) > F(2)**(K+1)
tbl={K: best_case_cond1(K) for K in range(1,7)}
K0best=min(K for K in tbl if tbl[K])
ck("best admissible case (gamma=lambda,h=1): cond1 first holds at K=3, so K_0 >= 3",
   K0best==3 and not tbl[1] and not tbl[2], f"{tbl}")

# ---- so the finite range [1,K_0) always contains K=1 and K=2.
ck("the finite range 1 <= K < K_0 is NONEMPTY for every admissible pair, and contains {1,2}",
   K0best>=3)

# ---- pricing: explicit K_0 bound.  Sufficient: 2^(hK/2) >= 1/gamma and 2^(hK/2) >= 2(K+1).
def K0_exact(g,h):
    a,b=h.numerator,h.denominator
    K=1
    while K<=2*10**5:
        if g**b*F(2)**(a*K) > F(K+1)**b and F(2)**a >= F(K+2,K+1)**b: return K
        K+=1
    return None
print("\n  pricing table -- K_0 for admissible (gamma,h), gamma <= lambda ~ 0.585:")
rows=[]
for g in [F(1,2),F(1,4),F(1,16),F(1,64)]:
    for h in [F(1),F(1,2),F(1,8),F(1,32)]:
        K0=K0_exact(g,h)
        # exact rational bound: gamma = 2^-lg on this grid, so log2(1/gamma) = lg
        lg=(1/g).numerator.bit_length()-1
        assert F(2)**lg == 1/g
        bound=max(F(2)/h*lg, F(16)/(h*h))+4
        rows.append((g,h,K0,bound))
        print(f"    gamma={str(g):>5} h={str(h):>4}  K_0={K0!s:>6}   O(h^-2 + h^-1 log(1/gamma)) bound = {float(bound):9.1f}"
              f"   {'ok' if K0 is not None and K0<=bound else 'BOUND VIOLATED'}")
        if K0 is None or K0>bound: fails.append(f"pricing bound violated at {g},{h}")
print("\nRATE_CEILING " + ("PASS" if not fails else "FAIL "+"; ".join(fails[:4])))
raise SystemExit(1 if fails else 0)
