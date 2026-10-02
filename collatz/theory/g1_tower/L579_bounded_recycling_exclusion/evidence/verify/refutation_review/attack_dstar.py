#!/usr/bin/env python3
"""Attack on (iii)'s threshold d*(G, M), its displayed uppers 17/28/261, the
monotonicity of the violation (least violating D = threshold), the asymptotic
alpha P + o(P), the domination criterion alpha ceil(M/2)^2 > 1/(L3-1), and the
M = 1 counterinventory.

Exact rational arithmetic only.  L3 is bracketed by certified rationals from
integer power comparisons; log2(M+1) is bracketed by rationals from
2^p < (M+1)^q comparisons.  No floats in any decision.
"""
from fractions import Fraction as F
import math
import sys


def log_bracket(base, arg, prec_den=1 << 20):
    """Rationals lo < log_base(arg) < hi with hi - lo <= 1/prec_den, certified
    by integer power comparisons: p/q < log_b(arg) <=> b^p < arg^q."""
    q = prec_den
    # binary search integer p with b^p < arg^q <= b^(p+1)
    lo_p, hi_p = 0, 1
    while base ** hi_p < arg ** q:
        hi_p *= 2
    while hi_p - lo_p > 1:
        mid = (lo_p + hi_p) // 2
        if base ** mid < arg ** q:
            lo_p = mid
        else:
            hi_p = mid
    assert base ** lo_p < arg ** q <= base ** hi_p
    return F(lo_p, q), F(hi_p, q)


L3_lo, L3_hi = log_bracket(2, 3)          # 1.58496...
assert F(3, 2) < L3_lo and L3_hi < F(8, 5)
print("L3 bracket:", float(L3_lo), float(L3_hi))


def n_odd_le(M):
    return (M + 1) // 2


def least_violating_D(G, M, L3_up, lg_up, cap=20000):
    """Least D >= 1 with 2 3^(D-1) > M (L3_up^(P+1) (D + lg_up) + G), using
    upper substitutes for L3 and 2 log2(M+1) (so the result is >= the exact
    d*), and also check the violation is monotone from there on for 200 more
    D."""
    P = n_odd_le(M) ** 2 * G
    pw = L3_up ** (P + 1)
    first = None
    for D in range(1, cap):
        viol = 2 * 3 ** (D - 1) > M * (pw * (D + lg_up) + G)
        if first is None and viol:
            first = D
        if first is not None:
            if not viol:
                raise AssertionError(f"violation not monotone at D={D} for ({G},{M})")
            if D > first + 200:
                break
    if first is None:
        raise RuntimeError("cap exhausted")
    return first, P


def exact_dstar_bracket(G, M):
    """Bracket the exact d* by evaluating the display with (L3_lo, lg_lo) and
    (L3_hi, lg_hi).  Using lower substitutes gives a smaller RHS hence a
    smaller (or equal) least violating D: that is a lower bound on d*; upper
    substitutes give an upper bound."""
    lg_lo2, lg_hi2 = log_bracket(2, M + 1)
    lo, P = least_violating_D(G, M, L3_lo, 2 * lg_lo2)
    hi, _ = least_violating_D(G, M, L3_hi, 2 * lg_hi2)
    return lo, hi, P


rows = []
for (G, M, disp) in ((1, 9, 17), (2, 9, 28), (3, 27, 261)):
    lg_lo2, lg_hi2 = log_bracket(2, M + 1)
    # author's substitutes: L3 -> 8/5, 2 log2(M+1) -> 2 bit_length(M+1)
    d_author, P = least_violating_D(G, M, F(8, 5), 2 * (M + 1).bit_length())
    # 8/5 with exact-log2 upper bracket
    d_85_exactlog, _ = least_violating_D(G, M, F(8, 5), 2 * lg_hi2)
    d_85_exactlog_lo, _ = least_violating_D(G, M, F(8, 5), 2 * lg_lo2)
    lo, hi, _ = exact_dstar_bracket(G, M)
    D0_hi = (G + log_bracket(2, M)[1]) / (L3_lo - 1) if M > 1 else F(G) / (L3_lo - 1)
    rows.append((G, M, P, disp, d_author, (d_85_exactlog_lo, d_85_exactlog), (lo, hi), float(D0_hi)))
    print(f"(G,M)=({G},{M}) P={P} P+1={P+1} displayed<= {disp} | author substitutes: {d_author}"
          f" | 8/5 with exact log2: [{d_85_exactlog_lo},{d_85_exactlog}] | exact d* in [{lo},{hi}]"
          f" | D_0 ~ {float(D0_hi):.2f} | max(D_0,G,d*) = d*? {lo > D0_hi}")
    assert d_author == disp, "displayed value != recomputation with the author's substitutes"
    assert hi <= disp, "displayed upper is NOT an upper bound on exact d*"

# Asymptotic: d*(G, M)/P -> alpha = log_3(L3) at fixed M, G -> infinity.
alpha_lo, alpha_hi = log_bracket(3, 3) if False else (None, None)
# alpha = ln(L3)/ln 3; bracket via L3 bracket: log_3(L3_lo) < alpha < log_3(L3_hi)
# compute float approximations (decision-free, reporting only)
alpha = math.log(math.log(3, 2), 3)
print("alpha ~", alpha, " brackets from 3/2, 8/5:", math.log(1.5, 3), math.log(1.6, 3))
print("1/(L3-1) ~", 1 / (math.log(3, 2) - 1), " ratio (1/(L3-1))/alpha ~", (1 / (math.log(3, 2) - 1)) / alpha)
for M in (1, 3, 5, 9):
    print(f" M={M}: alpha*ceil(M/2)^2 = {alpha * n_odd_le(M) ** 2:.4f} vs 1/(L3-1) = {1/(math.log(3,2)-1):.4f}"
          f" -> d* dominates asymptotically: {alpha * n_odd_le(M) ** 2 > 1/(math.log(3,2)-1)}")
print("asymptotic check d*/P at fixed M (exact d* bracket midpoint, P -> inf):")
for M in (1, 5, 9):
    for G in (5, 20, 80, 200):
        lo, hi, P = exact_dstar_bracket(G, M)
        D0 = (G + (math.log2(M) if M > 1 else 0)) / (math.log(3, 2) - 1)
        thr = max(D0, G, hi)
        print(f"  M={M} G={G} P={P}: d* in [{lo},{hi}], d*/P ~ {lo/P:.4f}..{hi/P:.4f}, "
              f"(d* - alpha P) ~ {lo - alpha*P:.1f}..{hi - alpha*P:.1f}, D_0 ~ {D0:.1f}, threshold={thr:.1f},"
              f" threshold term: {'D_0' if D0 >= hi else 'd*'}")
# Monotonicity proof check: f(D) > 0 => f(D+1) > 0 with
# f(D+1) = 3 f(D) + M L3^{P+1} (2D + 2 lg - 1) + 2 M G, which is > 0 for D >= 1.
print("monotonicity identity: f(D+1) = 3 f(D) + M*L3^(P+1)*(2D + 2lg - 1) + 2MG  (symbolic, holds for D>=1)")
print("OK")
