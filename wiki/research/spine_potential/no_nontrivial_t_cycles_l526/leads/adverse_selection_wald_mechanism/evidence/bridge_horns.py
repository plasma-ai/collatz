"""Both horns of the (v,B)-census multiplicativity question, and the certified
enclosure at the census route's own wall h = 72.

Tier 0 (author-recorded). Sign-neutral class bookkeeping: this file counts
parity classes and asserts NO cycle-exclusion statement of any kind.

Companion to `main.py` in this directory. `main.py` certifies the rate theorem
lim h^-1 log2 N_h = H_2(log_3 2) and the corrected band. This file certifies
four things `main.py` does not:

  H1  SUPERmultiplicativity of M_n = N_{n+2} is false, with the smallest exact
      integer witness M_2 = 3 < 4 = M_1^2 -- and the reason: M_1 = 2, so a
      supermultiplicative M would force rate >= 1 bit/letter, contradicting the
      all-depth ceiling N_h <= (h+1) mu^h whose exponent is 0.9499555... < 1.
  H2  SUBmultiplicativity is false (M_8 = 31 > 25 = M_4^2), re-derived here.
      Together with H1: no multiplicative law of EITHER sign holds, so Fekete's
      lemma is unavailable in both directions. (The remaining uniform-constant
      variant N_{a+b} <= C*N_a*N_b is priced separately in uniform_c.py, at
      computational-evidence strength only.)
  H3  The stretched-exponential finite-size shape N_h ~ C mu^h 2^{-0.87 sqrt h}
      is refuted by the certified one-step enclosures at h = 60 and h = 120.
  H4  The certified enclosure at h = 72, the horizon the census route names as
      its wall: 475079066376554891 <= N_72 <= 476122401436096733.

Every deciding comparison is an exact integer or Fraction comparison. The only
analytic inputs are enclosed by exact rational intervals with explicit outward
rounding: an atanh log series with a geometric tail bound, and the elementary
inequality e^-x <= 1/(1+x) for x >= 0.

Usage:
    python bridge_horns.py                 # full
    python bridge_horns.py --quick         # skips the h=72 grid leg
    python bridge_horns.py --planted-control   # must exit nonzero
"""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction
from math import isqrt

# ---------------------------------------------------------------- L619 constants
T0 = 11235001691093021257301
C = 5998557454460927500061          # (D+1)
BETA = Fraction(C, T0)              # exact budget threshold

FAILURES: list[str] = []


def check(label: str, condition: bool, detail: str = "") -> None:
    suffix = f": {detail}" if detail else ""
    if condition:
        print(f"[PASS] {label}{suffix}", flush=True)
    else:
        print(f"[FAIL] {label}{suffix}", flush=True)
        FAILURES.append(label)


# --------------------------------------------------------- exact survivor census
def exact_counts(max_h: int) -> dict[int, int]:
    """N_h for 2 <= h <= max_h: production words (forced prefix 11) surviving
    the descent cut 2^k <= 3^{f_k} and the budget cut b_k*T0 <= C*3^{f_k}."""
    layer = {(2, 0): 1}
    counts = {2: 1}
    pow3 = [3 ** i for i in range(max_h + 3)]
    for k in range(2, max_h):
        nxt: dict[tuple[int, int], int] = {}
        lim = 1 << (k + 1)
        for (f, b), n in layer.items():
            f2, b2 = f + 1, 3 * b            # odd letter
            if lim <= pow3[f2] and b2 * T0 <= C * pow3[f2]:
                nxt[(f2, b2)] = nxt.get((f2, b2), 0) + n
            b2 = b + (1 << k)                # even letter
            if lim <= pow3[f] and b2 * T0 <= C * pow3[f]:
                nxt[(f, b2)] = nxt.get((f, b2), 0) + n
        layer = nxt
        counts[k + 1] = sum(layer.values())
    return counts


# ------------------------------------------------- exact rational log / entropy
DEN = 10 ** 40          # working denominator for outward coarsening


def coarsen(iv: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    """Round an interval OUTWARD onto denominator DEN.  Outward rounding can
    only widen the enclosure, so every certified comparison stays exact while
    the denominators stay bounded."""
    lo, hi = iv
    return (Fraction(lo.numerator * DEN // lo.denominator, DEN),
            Fraction(-((-hi.numerator) * DEN // hi.denominator), DEN))


def ln_interval(x: Fraction, terms: int = 60) -> tuple[Fraction, Fraction]:
    """Exact enclosure of ln(x), x > 0, from ln x = 2*atanh((x-1)/(x+1)) with
    the explicit geometric tail bound 2|y|^(2m+1)/((2m+1)(1-y^2))."""
    y = (x - 1) / (x + 1)
    s = Fraction(0)
    for j in range(terms):
        s += y ** (2 * j + 1) / (2 * j + 1)
        s = Fraction(s.numerator * DEN // s.denominator, DEN)   # round DOWN
    s *= 2
    tail = 2 * abs(y) ** (2 * terms + 1) / ((2 * terms + 1) * (1 - y * y))
    # s was rounded down `terms` times, each by < 1/DEN, so add that slack back
    slack = Fraction(2 * terms, DEN)
    return coarsen((s - tail - slack, s + tail + slack))


def mul_iv(a, b):
    prods = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return coarsen((min(prods), max(prods)))


def div_iv(a, b):
    quots = [a[0] / b[0], a[0] / b[1], a[1] / b[0], a[1] / b[1]]
    return coarsen((min(quots), max(quots)))


def mu_interval() -> tuple[Fraction, Fraction]:
    """Exact rational enclosure of mu = 2^{H_2(log_3 2)}."""
    l2 = ln_interval(Fraction(2))
    l3 = ln_interval(Fraction(3))
    p = div_iv(l2, l3)                                   # log_3 2
    lp = (ln_interval(p[0])[0], ln_interval(p[1])[1])     # ln p  (negative)
    q = (1 - p[1], 1 - p[0])
    lq = (ln_interval(q[0])[0], ln_interval(q[1])[1])
    num = (-mul_iv(p, lp)[1] - mul_iv(q, lq)[1],
           -mul_iv(p, lp)[0] - mul_iv(q, lq)[0])
    h2 = div_iv(num, l2)                                 # H_2(log_3 2)
    # mu = 2^{h2} = exp(h2 * ln2); enclose with a positive-term series plus a
    # geometric tail, outward rounded.
    lo = exp_lower(mul_iv(h2, l2)[0])
    hi = exp_upper(mul_iv(h2, l2)[1])
    return (lo, hi)


def exp_lower(x: Fraction, terms: int = 60) -> Fraction:
    """Lower bound for exp(x), x > 0: truncated positive-term series, each term
    rounded DOWN onto DEN (dropping positive mass only lowers the bound)."""
    s, term = Fraction(0), Fraction(1)
    for j in range(terms):
        s += term
        s = Fraction(s.numerator * DEN // s.denominator, DEN)
        term *= x / (j + 1)
        term = Fraction(term.numerator * DEN // term.denominator, DEN)
    return s


def exp_upper(x: Fraction, terms: int = 60) -> Fraction:
    """Upper bound for exp(x), 0 < x < 1: series plus geometric tail, every
    coarsening rounded UP onto DEN."""
    def up(v: Fraction) -> Fraction:
        return Fraction(-((-v.numerator) * DEN // v.denominator), DEN)

    s, term = Fraction(0), Fraction(1)
    for j in range(terms):
        s = up(s + term)
        term = up(term * x / (j + 1))
    # remaining terms are bounded by term * 1/(1 - x/(terms+1))
    return up(s + term / (1 - x / (terms + 1)))


# --------------------------------------------------------- directed budget grid
def grid_counts(R: int, max_h: int, direction: str,
                want: tuple[int, ...]) -> dict[int, int]:
    """Directed budget-grid DP.  State (f, q); q counts units of beta/R.
    delta_{k,f} = R*T0*2^k/(C*3^f).  'ceil' over-charges, so its count is a
    LOWER bound on N_h; 'floor' under-charges, so its count is an UPPER bound.
    The descent cut stays exact in both."""
    layer = {(2, 0): 1}
    out = {2: 1}
    pow3 = [3 ** i for i in range(max_h + 2)]
    for k in range(2, max_h):
        nxt: dict[tuple[int, int], int] = {}
        lim = 1 << (k + 1)
        for (f, q), cnt in layer.items():
            f2 = f + 1
            if lim <= pow3[f2]:
                nxt[(f2, q)] = nxt.get((f2, q), 0) + cnt
            if lim <= pow3[f]:
                num = R * T0 * (1 << k)
                den = C * pow3[f]
                inc = -(-num // den) if direction == "ceil" else num // den
                q2 = q + inc
                if q2 <= R:
                    nxt[(f, q2)] = nxt.get((f, q2), 0) + cnt
        layer = nxt
        out[k + 1] = sum(layer.values())
    return {h: out[h] for h in want}


# ------------------------------------------------------------------------ legs
def horn_legs(anchor_m2: int, max_pair: int) -> tuple[Fraction, Fraction]:
    """H1 and H2: both multiplicativity horns, on exact integers.  Returns the
    certified mu interval, which the H3 leg consumes."""
    # always reach depth 25 so the K1 anchor check runs in every scope
    N = exact_counts(max(max_pair + 3, 26))
    M = {n: N[n + 2] for n in range(1, max_pair + 1)}

    check("K1 exact production anchor: N_25=111623", N[25] == 111623,
          f"got {N[25]}")
    check("M_1 = 2 (both depth-3 production words survive)", M[1] == 2,
          f"got {M[1]}")
    check("H1 SUPERmultiplicativity witness: M_2 < M_1^2",
          M[2] == anchor_m2 and M[2] < M[1] ** 2,
          f"M_2={M[2]}, M_1^2={M[1]**2}")
    check("H2 SUBmultiplicativity witness: M_8 > M_4^2",
          M[8] == 31 and M[4] == 5 and M[8] > M[4] ** 2,
          f"M_8={M[8]}, M_4^2={M[4]**2}")

    over = [(a, b) for a in range(1, max_pair) for b in range(a, max_pair)
            if a + b <= max_pair and M[a + b] < M[a] * M[b]]
    under = [(a, b) for a in range(1, max_pair) for b in range(a, max_pair)
             if a + b <= max_pair and M[a + b] > M[a] * M[b]]
    check("H1+H2 both horns violated over the scanned range",
          len(over) > 0 and len(under) > 0,
          f"{len(over)} supermultiplicative and {len(under)} "
          f"submultiplicative violations for a+b <= {max_pair}")
    check("H2's smallest-depth submultiplicative violation is (4,4)",
          min(under, key=lambda ab: (sum(ab), ab)) == (4, 4),
          f"got {min(under, key=lambda ab: (sum(ab), ab))}")
    check("H1's smallest-depth supermultiplicative violation is (1,1)",
          min(over, key=lambda ab: (sum(ab), ab)) == (1, 1),
          f"got {min(over, key=lambda ab: (sum(ab), ab))}")

    mu_lo, mu_hi = mu_interval()
    check("mu band re-certified independently of main.py",
          Fraction(9659065, 5000000) < mu_lo <= mu_hi < Fraction(9659066, 5000000),
          f"mu in [{float(mu_lo):.10f}, {float(mu_hi):.10f}]")

    # H1's structural leg: supermultiplicativity would force M_n >= 2^n, i.e.
    # rate >= 1 bit/letter.  Exhibit an n where 2^n already breaks the ceiling
    # (n+3)*mu^{n+2}.  Use the small-denominator band endpoint just certified
    # above as the upper bound on mu, and power it incrementally.
    band_hi = Fraction(9659066, 5000000)
    n_break, power = 0, band_hi ** 3      # so the first *= lands on band_hi^4
    for n in range(2, 4000):
        power *= band_hi                  # power == band_hi ** (n + 2)
        if 2 ** n > (n + 3) * power:
            n_break = n
            break
    check("H1 structural leg: 2^n exceeds the all-depth ceiling (n+3)mu^(n+2)",
          n_break > 0 and 2 ** n_break > (n_break + 3) * band_hi ** (n_break + 2),
          f"first such n = {n_break}; so M_n >= 2^n = M_1^n is impossible")
    return mu_lo, mu_hi


def h5_leg(deep_l: dict[int, int], deep_u: dict[int, int],
           mu_hi: Fraction) -> None:
    """H3: refute N_h ~ C mu^h 2^{-c sqrt h} with c = 87/100 against the
    certified one-step enclosures.  Exact: the predicted ratio is
    mu * 2^{-c*d} with d = sqrt h - sqrt(h-1) >= 1/(2*ceil_sqrt(h)), and
    2^{-c*d} = e^{-c*d*ln2} <= 1/(1 + c*d_lo*ln2_lo) by e^-x <= 1/(1+x)."""
    c_h5 = Fraction(87, 100)
    ln2_lo = Fraction(693147, 1000000)          # ln 2 = 0.6931471805...
    for h in (60, 120):
        d_lo = Fraction(1, 2 * (isqrt(h) + 1))  # <= sqrt h - sqrt(h-1)
        x_lo = c_h5 * d_lo * ln2_lo
        pred_hi = mu_hi / (1 + x_lo)            # upper bound on H5's ratio
        cert_lo = Fraction(deep_l[h], deep_u[h - 1])
        check(f"H3 H5 shape refuted at h={h}", pred_hi < cert_lo,
              f"H5 <= {float(pred_hi):.7f} < certified lower endpoint "
              f"{float(cert_lo):.7f}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true",
                    help="skip the h=72 grid leg")
    ap.add_argument("--planted-control", action="store_true",
                    help="mutate the M_2 witness; must exit nonzero")
    args = ap.parse_args()

    print("Both horns of the (v,B)-census multiplicativity question")
    print(f"scope={'quick' if args.quick else 'full'}")
    print(f"python={sys.version.split()[0]}")

    anchor_m2 = 4 if args.planted_control else 3
    if args.planted_control:
        print("[CONTROL] M_2 witness mutated 3 -> 4; a green run here is a bug")

    max_pair = 17 if args.quick else 27
    mu_hi = horn_legs(anchor_m2, max_pair)[1]

    # deep certified enclosures: R = 16384, one-step ratios at h = 60 and 120
    deep_r = 16384
    deep_want = (59, 60, 119, 120)
    deep_l = grid_counts(deep_r, 121, "ceil", deep_want)
    deep_u = grid_counts(deep_r, 121, "floor", deep_want)
    for h in (60, 120):
        print(f"[GRID] R={deep_r} h={h} L={deep_l[h]} U={deep_u[h]}")
    h5_leg(deep_l, deep_u, mu_hi)

    if args.quick:
        print("[QUICK] the h=72 wall enclosure is intentionally not run",
              flush=True)
    else:
        want = (70, 71, 72)
        wl = grid_counts(deep_r, 73, "ceil", want)
        wu = grid_counts(deep_r, 73, "floor", want)
        for h in want:
            print(f"[WALL] R={deep_r} h={h} L={wl[h]} U={wu[h]}")
        check("H4 certified enclosure at the route's wall h=72",
              wl[72] == 475079066376554891 and wu[72] == 476122401436096733,
              f"{wl[72]} <= N_72 <= {wu[72]}")
        check("H4 one-step ratio at h=72 exceeds 1.88",
              100 * wl[72] > 188 * wu[71],
              f"N_72/N_71 >= {wl[72]}/{wu[71]}")

    # sandwich sanity: the directed grid must bracket the exact count
    exact = exact_counts(26)
    sl = grid_counts(deep_r, 26, "ceil", tuple(range(2, 26)))
    su = grid_counts(deep_r, 26, "floor", tuple(range(2, 26)))
    check("directed grid brackets the exact census at every h <= 25",
          all(sl[h] <= exact[h] <= su[h] for h in range(2, 26)))

    if FAILURES:
        print(f"[FAIL] {len(FAILURES)} check(s) failed: {FAILURES}")
        raise SystemExit(1)
    print("[PASS] all requested checks completed")


if __name__ == "__main__":
    main()
