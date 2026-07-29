"""2.1  Depth-2 base census: pricing the next rung of the unit-interval
certificate with measurement instead of speculation.

Theorem G covers words with ONE low deviation level (base T(1+q^t), t in [2,26]).
The next rung covers words with TWO low levels t < t', base b = T(1 + q^t +
2 q^{t'}).  The rung works at (t,t') iff dist(b, Z) exceeds the tail budget the
remaining 89 high levels can be forced under.

This script measures, in the same certified 1200-bit arithmetic:
  - liveness: which (t,t') can carry a live candidate at all;
  - dist(b, Z) for every live pair up to the cut;
  - the minimum over all pairs, and the counts below 1/100 and below 1e-6;
  - the staircase cost of the worst pair (how far out the high levels must sit).
Exits 0 always: this is a census, and its output IS the result.
"""

from fractions import Fraction

K = 205632218873398596256
A = 325919355854421968365
PB = 1200
SCALE = 1 << PB
q = Fraction(2, 3)
CUT = 400                      # low/high cut on deviation levels


def ceildiv(a, b):
    return -((-a) // b)


def atanh_inv_bounds(n, M):
    lo = hi = 0
    for k in range(M):
        d = (2 * k + 1) * n ** (2 * k + 1)
        lo += SCALE // d
        hi += ceildiv(SCALE, d)
    dt = (2 * M + 1) * n ** (2 * M + 1)
    hi += ceildiv(SCALE * n * n, (n * n - 1) * dt) + 1
    return lo, hi


a3lo, a3hi = atanh_inv_bounds(3, 500)
a5lo, a5hi = atanh_inv_bounds(5, 500)
ln2lo, ln2hi = 2 * a3lo, 2 * a3hi
ln3lo, ln3hi = ln2lo + 2 * a5lo, ln2hi + 2 * a5hi
ulo, uhi = A * ln2lo - K * ln3hi, A * ln2hi - K * ln3lo


def expm1_bounds(lo, hi, nterms=8):
    def ser(v, rnd):
        tot, pw, fact = 0, v, 1
        for k in range(1, nterms + 1):
            fact *= k
            tot += rnd(pw, fact)
            pw = rnd(pw * v, SCALE)
        return tot
    return ser(lo, lambda a, b: a // b), ser(hi, ceildiv) + 1


elo, ehi = expm1_bounds(ulo, uhi)
Tlo = SCALE * SCALE // ehi
Thi = ceildiv(SCALE * SCALE, elo)
fT = Tlo >> PB
assert fT == (Thi >> PB) == 11235001691093021257301
print(f"certified floor(T) = {fT}; interval width = {Thi - Tlo} ulp of 2^-{PB}")

# liveness for a two-low-level word: q^t + 2 q^{t'} > 2^58/T, worst case t'=t+1
LIVE = Fraction(2 ** 58, fT + 1)
tmax = max(t for t in range(2, 200) if q ** t * Fraction(7, 3) > LIVE)
print(f"liveness cut on the first low level: t <= {tmax}   "
      f"(q^t * 7/3 > 2^58/T)")

rows = []
for t in range(2, tmax + 1):
    for tp in range(t + 1, CUT + 1):
        # b = T (1 + q^t + 2 q^{t'}) exactly, as a certified scaled interval
        num = 3 ** tp + 2 ** t * 3 ** (tp - t) + 2 ** (tp + 1)
        den = 3 ** tp                                  # 1 + q^t + 2q^{t'}
        blo = Tlo * num // den
        bhi = ceildiv(Thi * num, den)
        n = blo >> PB
        if (bhi >> PB) != n:            # base straddles an integer: undecided
            rows.append((t, tp, None, None))
            continue
        # exact distance to the nearest integer, as certified rationals
        dlo = Fraction(blo - (n << PB), SCALE)          # >= frac lower bound
        dhi = Fraction(bhi - (n << PB), SCALE)
        rows.append((t, tp, dlo, dhi))

decided = [r for r in rows if r[2] is not None]
straddle = [r for r in rows if r[2] is None]
print(f"live pairs (t,t'): {len(rows)}   decided: {len(decided)}   "
      f"straddling an integer: {len(straddle)}")


def dist(r):
    return min(r[2], 1 - r[3])


worst = min(decided, key=dist)
print(f"worst decided pair: (t,t') = ({worst[0]},{worst[1]})   "
      f"dist to Z in [{float(dist(worst)):.3e}, ...]")
for thr, label in ((Fraction(1, 100), "1/100"), (Fraction(1, 10 ** 6), "1e-6"),
                   (Fraction(1, 10 ** 12), "1e-12")):
    bad = [r for r in decided if dist(r) < thr]
    print(f"pairs with dist(b,Z) < {label}: {len(bad)}"
          + (f"   e.g. {[(r[0], r[1]) for r in bad[:6]]}" if bad else ""))

# staircase cost: for a pair with distance d, the 89 high levels must satisfy
# sum_{m>=3} 2^{m-1} q^{s_m} < d / T.  Sufficient: each term < d/(89 T), i.e.
# s_m >= P_m(d).  Report the worst pair's P_3 and P_91.
def threshold(coeff_exp, d):
    """least P with 89 * 2^coeff_exp * 2^P * (floor(T)+1) < d.numerator/d.denominator * 3^P"""
    P = 1
    while not (89 * 2 ** coeff_exp * 2 ** P * (fT + 1) * d.denominator
               < d.numerator * 3 ** P):
        P += 1
    return P


d = dist(worst)
print(f"worst-pair staircase: P_3 = {threshold(2, d)}, "
      f"P_91 = {threshold(90, d)}   (cut used: {CUT})")
d_typ = Fraction(1, 100)
print(f"1/100-margin staircase: P_3 = {threshold(2, d_typ)}, "
      f"P_91 = {threshold(90, d_typ)}")

# the fence: b is a rational with denominator Delta, so dist(b,Z) is a multiple
# of 1/Delta and the truncation error is also a multiple of 1/Delta -- the
# certificate is an arithmetic comparison, never a free lunch.
print()
print("STRUCTURAL NOTE (exact): b = S(w_low)/Delta and x = S(w)/Delta, so")
print("  dist(b,Z) and x - b are both positive multiples of 1/Delta;")
print("  x - b >= 1/Delta always. The certificate is exactly the demand")
print("  |S(w_low) mod Delta| > S(w) - S(w_low), i.e. the truncated carry sum's")
print("  residue must clear the truncation error. Depth-d coverage therefore")
print("  needs one certified residue per admissible low pattern.")
lowpat = {}
from math import comb
for dd in range(1, 8):
    lowpat[dd] = comb(CUT, dd)
print(f"  admissible low patterns below the cut, by depth d: "
      f"{ {k: f'{v:.3e}' for k, v in lowpat.items()} }")
print("  -> the census cost is C(cut, d); depth 1 = 25 bases (done),")
print("     depth 2 = the count above (done here), depth 3 ~ 1e7 (feasible),")
print("     and the route dies of pattern count long before covering all words.")
