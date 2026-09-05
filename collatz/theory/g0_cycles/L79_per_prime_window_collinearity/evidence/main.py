#!/usr/bin/env python3
"""Machine evidence for L79 (per-prime window collinearity).

What this checks
----------------
The window W_B' = {(n, k) : 0 < n ln 2 - k ln 3 < k/(3B')} is
enumerated EXACTLY at toy floors B' using certified rational artanh
sandwiches for ln 2 and ln 3 (self-refining until every candidate
pair classifies definitely; no floats touch any decision).

  (c)   Certificates: 842/1215 > 693/1000 (3-term artanh partial
        sum, so 3 ln 2 > 2079/1000), the 4-term sum
        53056/76545 > 693/1000, 694^2 * 2079 > 1000^3, and the
        sandwich consistency 693/1000 < ln 2 < 694/1000.
  (i)   Determinant bound on EVERY pair of enumerated window pairs:
        2079 * B' * |n1 k2 - n2 k1| < 1000 * k1 * k2.
  (ii)  Global collinearity below K0(B') = floor(sqrt(2.079 B')):
        all window pairs with k <= K0 are collinear; exact radii at
        the published floors: 1000 K0^2 <= 2079 B < 1000 (K0+1)^2
        for (B, K0) = (2^68, 24771202935), (2^71, 70063542295).
  (iii) For every prime p < P, p not dividing 6, with >= 2 window
        hits: if 1000 K^2 <= 2079 B' |H_p| the hits are collinear
        (verified: no counterexample exists); every COLLINEAR hit
        set carries the exact apparition progression -- e | g for
        each hit level g, and every level g <= K/khat with e | g is
        a hit (both directions), with e = ord_p(2^nhat 3^-khat) and
        the count <= floor(K/(e khat)).
  (iv)  Every straddling prime (>= 2 hits in distinct directions)
        satisfies (a) 1000 K^2 > 2079 B' |H_p|, |H_p| <= |det| and
        2079 B' |det| < 1000 k1 k2 for every independent hit pair;
        (b) an explicit box witness: nonzero (a, b) in L_p with
        max(|a|, |b|) <= floor(sqrt(|H_p|)) yielding N divisible by
        p with 0 < N < 6^max(|a|, |b|), so p < 6^sqrt(|H_p|).

Teeth (the checks can fail on wrong constants):
  A. At least one straddling prime exists at some floor (clause
     (iv) is not vacuous).
  B. Some independent window pair exists (collinearity above K0 is
     not free: the K0 threshold does real work).
  C. The near-threshold ratio max 2079 B' |det| / (1000 k1 k2) over
     all enumerated pairs exceeds 9/10 at some floor (the constant
     2079/1000 has little slack; reported per floor).

Exit 0 = all checks green.  Deterministic; stdlib only.

Runtime: --quick (B' = 1000, K = 2000, p < 1000) ~1 s; full
(default; B' in {500, 1000, 10000, 20000, 100000}, K scaled per
floor, p < 3000) ~3 s.
"""

import argparse
import math
import sys
from fractions import Fraction

CHECKS = {"cert": 0, "det": 0, "global": 0, "perprime": 0, "straddle": 0}
TEETH = {"A": 0, "B": 0, "C": 0}


def fail(msg):
    print(f"FAIL: {msg}")
    sys.exit(1)


# --- certified rational sandwiches for ln 2 and ln 3 ---------------
# ln((1+x)/(1-x)) = 2 * sum_{j>=0} x^(2j+1)/(2j+1); positive terms,
# so partial sums are strict lower bounds; the tail after m terms is
# bounded by x^(2m+1)/(2m+1) * 2/(1 - x^2) (geometric majorant).
# ln 2 = 2 artanh(1/3); ln 3 = ln 2 + 2 artanh(1/5).

def artanh_sandwich(inv_x, terms):
    """Return (lo, hi) rationals with lo < 2*artanh(1/inv_x) < hi."""
    x = Fraction(1, inv_x)
    s = Fraction(0)
    for j in range(terms):
        s += x ** (2 * j + 1) / (2 * j + 1)
    lo = 2 * s
    tail = 2 * x ** (2 * terms + 1) / ((2 * terms + 1) * (1 - x * x))
    return lo, lo + tail


class LogOracle:
    """Self-refining certified rational bounds on ln 2 and ln 3."""

    def __init__(self, terms=25):
        self.terms = terms
        self._refresh()

    def _refresh(self):
        self.ln2_lo, self.ln2_hi = artanh_sandwich(3, self.terms)
        l32_lo, l32_hi = artanh_sandwich(5, self.terms)
        self.ln3_lo = self.ln2_lo + l32_lo
        self.ln3_hi = self.ln2_hi + l32_hi

    def refine(self):
        self.terms *= 2
        self._refresh()

    def in_window(self, n, k, B):
        """Certified decision: is 0 < n ln2 - k ln3 < k/(3B)?
        Returns True/False, refining until definite."""
        bound = Fraction(k, 3 * B)
        while True:
            d_lo = n * self.ln2_lo - k * self.ln3_hi
            d_hi = n * self.ln2_hi - k * self.ln3_lo
            if d_lo > 0 and d_hi < bound:
                return True
            if d_hi <= 0 or d_lo >= bound:
                return False
            self.refine()


def enumerate_window(oracle, B, K):
    """All (n, k) in W_B with 1 <= k <= K, exactly."""
    pts = []
    lg = math.log(3) / math.log(2)  # float only to seed candidates
    for k in range(1, K + 1):
        n0 = int(k * lg)
        for n in (n0 - 1, n0, n0 + 1, n0 + 2):
            if n >= 1 and oracle.in_window(n, k, B):
                pts.append((n, k))
    return pts


# --- number theory helpers -----------------------------------------

def primes_below(N):
    sieve = bytearray([1]) * N
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(N ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(N) if sieve[i]]


def factorize(m):
    fs = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            fs[d] = fs.get(d, 0) + 1
            m //= d
        d += 1
    if m > 1:
        fs[m] = fs.get(m, 0) + 1
    return fs


def mult_order(a, p):
    """ord_p(a) via the divisor-refinement of p - 1."""
    o = p - 1
    for q in factorize(p - 1):
        while o % q == 0 and pow(a, o // q, p) == 1:
            o //= q
    return o


def box_witness(p, s):
    """Nonzero (a, b), max(|a|,|b|) <= s, 2^a 3^b == 1 mod p, plus the
    relation integer N (positive, divisible by p, < 6^max)."""
    inv2 = pow(2, p - 2, p)
    inv3 = pow(3, p - 2, p)
    for a in range(-s, s + 1):
        pa = pow(2, a, p) if a >= 0 else pow(inv2, -a, p)
        for b in range(-s, s + 1):
            if a == 0 and b == 0:
                continue
            pb = pow(3, b, p) if b >= 0 else pow(inv3, -b, p)
            if pa * pb % p == 1:
                aa, bb = abs(a), abs(b)
                if a * b <= 0:
                    N = abs(2 ** aa - 3 ** bb)
                else:
                    N = 2 ** aa * 3 ** bb - 1
                if N > 0 and N % p == 0 and N < 6 ** max(aa, bb):
                    return (a, b, N)
    return None


# --- main checks ----------------------------------------------------

def check_certificates():
    if not (842 * 1000 > 693 * 1215):
        fail("3-term certificate")
    if not (53056 * 1000 > 693 * 76545):
        fail("4-term certificate")
    if not (694 ** 2 * 2079 > 1000 ** 3):
        fail("sqrt certificate")
    o = LogOracle()
    if not (Fraction(693, 1000) < o.ln2_lo and o.ln2_hi < Fraction(694, 1000)):
        fail("ln 2 sandwich vs 693/1000..694/1000")
    for B, K0 in ((2 ** 68, 24771202935), (2 ** 71, 70063542295)):
        if not (1000 * K0 ** 2 <= 2079 * B < 1000 * (K0 + 1) ** 2):
            fail(f"K0 radius at B = {B}")
    CHECKS["cert"] += 5


def run_floor(oracle, B, K, P, verbose):
    pts = enumerate_window(oracle, B, K)
    if not pts:
        fail(f"B'={B}: empty window enumeration")

    # (i) det bound on every pair; near-threshold ratio; teeth B/C.
    max_ratio = Fraction(0)
    indep = 0
    for i in range(len(pts)):
        n1, k1 = pts[i]
        for j in range(i + 1, len(pts)):
            n2, k2 = pts[j]
            det = n1 * k2 - n2 * k1
            lhs, rhs = 2079 * B * abs(det), 1000 * k1 * k2
            if lhs >= rhs:
                fail(f"B'={B}: det bound fails at {pts[i]}, {pts[j]}")
            CHECKS["det"] += 1
            if det != 0:
                indep += 1
            r = Fraction(lhs, rhs)
            if r > max_ratio:
                max_ratio = r
    if indep:
        TEETH["B"] += 1
    if max_ratio > Fraction(9, 10):
        TEETH["C"] += 1

    # (ii) global collinearity below K0(B').
    K0 = math.isqrt(2079 * B // 1000)
    below = [(n, k) for (n, k) in pts if k <= K0]
    for i in range(len(below)):
        for j in range(i + 1, len(below)):
            n1, k1 = below[i]
            n2, k2 = below[j]
            if n1 * k2 != n2 * k1:
                fail(f"B'={B}: independent pair below K0={K0}")
    CHECKS["global"] += 1

    # (iii)/(iv) per prime.
    straddlers = 0
    collinear_sets = 0
    for p in primes_below(P):
        if p in (2, 3):
            continue
        hits = [(n, k) for (n, k) in pts if pow(2, n, p) == pow(3, k, p)]
        if len(hits) < 2:
            continue
        o2, o3 = mult_order(2, p), mult_order(3, p)
        H = o2 * o3 // math.gcd(o2, o3)
        pairs = [(u, v) for i, u in enumerate(hits) for v in hits[i + 1:]]
        indep_pairs = [(u, v) for (u, v) in pairs
                       if u[0] * v[1] != v[0] * u[1]]
        if indep_pairs:
            # (iv) straddling prime.
            straddlers += 1
            if 1000 * K ** 2 <= 2079 * B * H:
                fail(f"B'={B}, p={p}: straddler above threshold")
            for (n1, k1), (n2, k2) in indep_pairs:
                det = abs(n1 * k2 - n2 * k1)
                if H > det:
                    fail(f"B'={B}, p={p}: |H_p| > |det|")
                if 2079 * B * det >= 1000 * k1 * k2:
                    fail(f"B'={B}, p={p}: (iv)(a) rational bound")
            s = math.isqrt(H)
            w = box_witness(p, s)
            if w is None:
                fail(f"B'={B}, p={p}: no box witness within s={s}")
            if p >= 6 ** math.isqrt(H) * 6:  # p < 6^sqrt(H) <= 6^(s+1)
                fail(f"B'={B}, p={p}: smallness bound")
            CHECKS["straddle"] += 1
        else:
            # (iii) collinear hit set: exact apparition progression.
            collinear_sets += 1
            n1, k1 = hits[0]
            g0 = math.gcd(n1, k1)
            nhat, khat = n1 // g0, k1 // g0
            phi = pow(2, nhat, p) * pow(pow(3, p - 2, p), khat, p) % p
            e = mult_order(phi, p)
            levels = set()
            for (n, k) in hits:
                g = math.gcd(n, k)
                if (n // g, k // g) != (nhat, khat):
                    fail(f"B'={B}, p={p}: hit off the primitive ray")
                if k % (g * 1) != 0 or n % g != 0:
                    fail(f"B'={B}, p={p}: bad level")
                if g % e != 0:
                    fail(f"B'={B}, p={p}: level {g} not in eZ (e={e})")
                levels.add(g)
            # completeness: every window point on the ray with e | g
            # in range is a hit
            ray_pts = [(n, k) for (n, k) in pts
                       if (n // math.gcd(n, k), k // math.gcd(n, k))
                       == (nhat, khat)]
            for (n, k) in ray_pts:
                g = math.gcd(n, k)
                is_hit = pow(2, n, p) == pow(3, k, p)
                if (g % e == 0) != is_hit:
                    fail(f"B'={B}, p={p}: apparition mismatch at g={g}")
            if len(levels) > K // (e * khat):
                fail(f"B'={B}, p={p}: count exceeds floor(K/(e khat))")
            CHECKS["perprime"] += 1
    if straddlers:
        TEETH["A"] += 1
    if verbose:
        print(f"  B'={B}: {len(pts)} window points, K0={K0}, "
              f"{collinear_sets} collinear hit sets, "
              f"{straddlers} straddling primes, "
              f"max det ratio = {float(max_ratio):.5f}")
    return len(pts)


def main():
    ap = argparse.ArgumentParser(
        description="Machine evidence for L79 (per-prime window collinearity).")
    ap.add_argument("--quick", action="store_true",
                    help="single toy floor; ~0.5 s (full ~3 s)")
    args = ap.parse_args()

    check_certificates()
    oracle = LogOracle()

    if args.quick:
        floors = [(1000, 2000, 1000)]
    else:
        floors = [(500, 1400, 3000), (1000, 2000, 3000),
                  (10000, 6000, 3000), (20000, 9000, 3000),
                  (100000, 20000, 3000)]

    total = 0
    for B, K, P in floors:
        total += run_floor(oracle, B, K, P, verbose=True)

    for t, v in TEETH.items():
        if not v:
            fail(f"teeth {t} never fired")
    print(f"OK: certificates {CHECKS['cert']}, "
          f"{CHECKS['det']} det-bound pairs, "
          f"{CHECKS['global']} global-collinearity floors, "
          f"{CHECKS['perprime']} collinear per-prime sets, "
          f"{CHECKS['straddle']} straddling primes verified, "
          f"{total} window points total; teeth {TEETH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
