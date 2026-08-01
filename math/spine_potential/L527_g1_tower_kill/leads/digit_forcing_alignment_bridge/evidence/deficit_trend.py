"""The deficit and lacunary-gap trends on w*, far beyond the 9-block instance.

Both functionals are pure combinatorics on the word (they need `O_n` and the
zero positions only, never `R_n` or `C_n`), so the tower can be walked to block
20 -- word length 83,883,691 -- without any big-integer orbit arithmetic.

  delta_hat(t, L) = floor(O_t log2 3) - t - L        (the deficit, lower form)
  gap_J           = z_(J+1) - floor(log2 3^k_J)      (the lacunary lane's gap)

THEOREM N1(d) predicts gap_J = -delta_hat(t_i, L_i) exactly at the zero pair
spanning anchor i.  Run: python3 deficit_trend.py [nblocks]
"""

import sys
from decimal import Decimal, getcontext

getcontext().prec = 120
LOG2_3 = Decimal(3).ln() / Decimal(2).ln()   # correctly rounded to 120 digits
MARGIN = Decimal(10) ** -60


def flog(k):
    """floor(k log2 3), certified exact.

    The Decimal route is exact unless frac(k log2 3) falls within MARGIN of an
    integer (impossible for k << 10^60 by the precision budget, but checked,
    never assumed); inside the margin the answer is recomputed from the exact
    power. A 64-bit fixed-point constant previously used here was wrong in its
    fifth significant digit (first wrong floor at k = 790: 1251 for the exact
    1252); the enclosure-with-fallback route replaces it.
    """
    x = LOG2_3 * k
    f = int(x)
    frac = x - f
    if frac < MARGIN or frac > 1 - MARGIN:
        return (3 ** k).bit_length() - 1
    return f


def window_runs(L, kappa):
    """W(L, kappa) as (bit, length) runs, per the corpus rule."""
    u, Ds = 3 * L, []
    while u > kappa:
        D = (u - 3) // 5
        Ds.append(D)
        u = u - 2 * D - 2
    runs = [(0, 1)]
    for D in reversed(Ds):
        runs += [(1, D), (0, 1)]
    return runs


def walk(nblocks):
    p = ones = 0
    zeros, blocks = [], []
    for i in range(1, nblocks + 1):
        L, kap = 2 ** (i + 4), 25 * (i + 1)
        n_i = p
        for (b, ln) in window_runs(L, kap):
            if b == 0:
                zeros.append((p, ones))
                p += ln
            else:
                p += ln
                ones += ln
        t = p
        p += L
        ones += L
        blocks.append({"i": i, "n": n_i, "t": t, "L": L, "N": p})
    return zeros, blocks, p, ones


NB = int(sys.argv[1]) if len(sys.argv) > 1 else 20
zeros, blocks, N, ones = walk(NB)
print("blocks=%d  N=%d  zeros=%d  one_density=%.8f" % (NB, N, len(zeros), ones / N))
print()
print("  i          t           L   delta_hat   delta_hat/L      t/L     O_t/t")
for b in blocks:
    t, L = b["t"], b["L"]
    Ot = t - sum(1 for (zp, _o) in zeros if zp < t)
    dh = flog(Ot) - t - L
    print("%3d %11d %11d %11d %13.5f %8.5f  %.6f" % (b["i"], t, L, dh, dh / L, t / L, Ot / t))

gaps = [(zeros[a][0], zeros[a + 1][0] - flog(zeros[a][1])) for a in range(len(zeros) - 1)]
print()
print("per-block max/min of gap_J  (a product-formula contradiction needs")
print("sup_J gap_J = +infinity):")
for b in blocks:
    v = [g for (zp, g) in gaps if b["n"] <= zp < b["N"]]
    if v:
        Ot = b["t"] - sum(1 for (zp, _o) in zeros if zp < b["t"])
        dh = flog(Ot) - b["t"] - b["L"]
        print("  block %2d: zeros=%2d  max=%13d  min=%13d   -delta_hat=%13d  %s"
              % (b["i"], len(v), max(v), min(v), -dh,
                 "MATCH" if max(v) == -dh else "(edge: successor zero outside range)"))
print()
print("global sup over %d gaps = %d, at zero position %d"
      % (len(gaps), max(g for _z, g in gaps), max(gaps, key=lambda x: x[1])[0]))
