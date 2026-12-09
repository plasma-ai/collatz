#!/usr/bin/env python3
"""Machine evidence for L80 (ray primitive-part effectivity).

What this checks
----------------
All decisions are exact (integers and Fractions); no float
participates in any accepted comparison.

  (i)   Cyclotomic structure on toy rays of BOTH signs: the product
        identity D(g) = prod Phi_d(X, Y), the Mobius form of
        Phi_g(X, Y), and the prime classification of every Phi_g
        value up to the factoring cap (values above 5e15 skip
        classification; the run prints the classified count) --
        each prime is ray-primitive (e_p = g) or
        intrinsic (g = e_p p^j, v_p(Phi_g) = 1, p = P(g)); at most
        one intrinsic prime per g; Phi*_g >= Phi_g/P(g); and
        Phi*_g > 1 whenever min(X, Y) >= 3 (the classical g = 6
        exception at (X, Y) = (2, 1) is exercised and classified:
        its primitive part is exactly 1, so the P(g) division in
        the bound is sharp).
  (ii)  The enumeration phi(g) >= 2^(omega(g)-1) for g <= 2000 with
        equality exactly at g in {2, 6}, and the integer inequality
        Phi_g(X, Y) >= X^(phi-c) (X-Y)^c at every toy pair for
        2 <= g <= 24.
  (iii) Exact window constants with certificates: q0(B') and the
        first direction at toy floors (cross-checked by brute
        enumeration), and at the real floors B = 2^68 and 2^71:
        q0 = 72 057 431 991 and first direction
        (114 208 327 604, 72 057 431 991) at BOTH floors, second
        denominators q1(2^68) = 78 644 250 661 and
        q1(2^71) = 137 528 045 312 with their directions, margin
        certificates at every irrational endpoint (best-approximation
        exclusion via certified continued-fraction prefixes),
        window-membership sandwiches, q0 > K0 against L79's exact
        radii (with 1000 K0^2 <= 2079 B < 1000 (K0+1)^2 re-verified),
        2 q0 > q1 (exactly one window pair below q1), the certified
        beta0 interval on the first direction, and the
        theta(g) >= phi(g)/g - 2*10^(-10) table for 2 <= g <= 24.
  (iv)  Per-prime and summed coverage on toy windows: every hit
        direction has khat >= q0(B'); single-direction primes obey
        the apparition-progression count floor(K/(e khat)) with
        e | g at every hit level; the summed coverage bound holds.
  (v)   Sign scope: the cousin fixture pairs (1, 1), (3, 2), (11, 7)
        all have g = 1 (clause (ii) silent by scope) and sit on the
        negative side; mirror rays (X = 3^khat > Y = 2^nhat) run
        through (i)/(ii) unchanged.

Exit 0 = all checks green.  Deterministic; stdlib only.

Runtime: --quick ~0.3 s (toy floor 10^3 with brute cross-check,
V1 classification g <= 16, coverage at B' = 10^3 only); full
(default) ~1.5 s (adds toy floor 10^4 with brute cross-check to
4*10^4, V1 g <= 24, coverage at B' = 10^4 with K = 20000).  The
real-floor certificates of (iii) run in BOTH modes.
"""

from __future__ import annotations

import argparse
import itertools
import sys
from fractions import Fraction
from math import gcd
from typing import Any

CHECKS = {'pass': 0}


def check(label: Any, ok: Any, detail: Any = '') -> None:
    """Compute check."""
    if not ok:
        print(f'FAIL: {label} {detail}')
        sys.exit(1)
    CHECKS['pass'] += 1


# --- certified rational sandwiches for ln 2 and ln 3 ---------------
# ln((1+x)/(1-x)) = 2 sum_{j>=0} x^(2j+1)/(2j+1); positive terms, so
# partial sums are strict lower bounds and the tail after m terms is
# below x^(2m+1)/(2m+1) * 2/(1 - x^2) (geometric majorant).
# ln 2 = 2 artanh(1/3); ln 3 = ln 2 + 2 artanh(1/5).


def artanh_sandwich(inv_x: Any, terms: Any) -> Any:
    """Compute artanh sandwich."""
    x = Fraction(1, inv_x)
    s = Fraction(0)
    for j in range(terms):
        s += x ** (2 * j + 1) / (2 * j + 1)
    lo = 2 * s
    tail = 2 * x ** (2 * terms + 1) / ((2 * terms + 1) * (1 - x * x))
    return lo, lo + tail


def log_sandwiches(terms: Any) -> Any:
    """Compute log sandwiches."""
    l2, h2 = artanh_sandwich(3, terms)
    a5 = artanh_sandwich(5, terms)
    return (l2, h2), (l2 + a5[0], h2 + a5[1])


# --- elementary number theory, exact --------------------------------


def is_prime(n: Any) -> Any:
    """Return whether is prime holds."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _rho(n: Any) -> Any:
    # Pollard rho with deterministic parameter sweep; n composite, odd.
    if n % 2 == 0:
        return 2
    for c in range(1, 50):
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d
    raise AssertionError(f'rho failed on {n}')


def factorize(n: Any) -> Any:
    """Compute factorize."""
    fac = {}
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43):
        while n % p == 0:
            fac[p] = fac.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            fac[m] = fac.get(m, 0) + 1
            continue
        d = _rho(m)
        stack.extend([d, m // d])
    return fac


def euler_phi(g: Any) -> Any:
    """Compute euler phi."""
    phi = 1
    for p, a in factorize(g).items():
        phi *= (p - 1) * p ** (a - 1)
    return phi


def omega(g: Any) -> Any:
    """Compute omega."""
    return len(factorize(g))


def squarefree_divisors(g: Any) -> Any:
    """Compute squarefree divisors."""
    divs = [1]
    for p in factorize(g):
        divs += [d * p for d in divs]
    return divs


def mobius_of_squarefree(d: Any) -> Any:
    """Compute mobius of squarefree."""
    return -1 if len(factorize(d)) % 2 else 1


def apparition_rank(X: Any, Y: Any, p: Any) -> Any:
    """Compute apparition rank."""
    # least m >= 1 with p | X^m - Y^m; p odd, prime to XY
    yinv = pow(Y, -1, p)
    a = X * yinv % p
    m, cur = 1, a
    while cur != 1:
        cur = cur * a % p
        m += 1
    return m


def phi_g_value(X: Any, Y: Any, g: Any) -> Any:
    """Compute phi g value."""
    # Phi_g(X, Y) = prod_{d | rad(g)} D(g/d)^mu(d), exact integer
    num, den = 1, 1
    for d in squarefree_divisors(g):
        t = X ** (g // d) - Y ** (g // d)
        if mobius_of_squarefree(d) == 1:
            num *= t
        else:
            den *= t
    if not (num % den == 0):
        raise AssertionError('check failed: num % den == 0')
    return num // den


# --- V1: cyclotomic / primitive structure on toy rays ---------------

# Toy rays of both signs: window-form (X = 2^nhat > Y = 3^khat),
# mirror form (X = 3^khat > Y = 2^nhat), generic coprime pairs with
# XY even, and the classical exception pair (2, 1).
TOY_PAIRS = [
    (2, 1),
    (4, 3),
    (8, 3),
    (16, 9),
    (32, 27),
    (9, 2),
    (3, 2),
    (9, 8),
    (27, 16),
    (81, 64),
]
MIRROR_PAIRS = [(9, 8), (27, 16), (81, 64)]


def run_v1(gmax: Any) -> None:
    """Compute run v1."""
    print(f'V1: cyclotomic identity + classification (g <= {gmax})')
    exception_seen = False
    classified = 0
    for X, Y in TOY_PAIRS:
        if not (X > Y >= 1 and gcd(X, Y) == 1 and (X * Y) % 2 == 0):
            raise AssertionError(
                'check failed: X > Y >= 1 and gcd(X, Y) == 1 and (X * Y) % 2 == 0'
            )
        for g in range(2, gmax + 1):
            val = phi_g_value(X, Y, g)
            prod = 1
            for d in range(1, g + 1):
                if g % d == 0:
                    prod *= phi_g_value(X, Y, d)
            check(f'V1 product ({X},{Y}) g={g}', prod == X**g - Y**g)
            if val > 5 * 10**15:
                continue  # classification needs factoring val; the
                # identity above and V2's size inequality still run
            classified += 1
            P_g = max(factorize(g))
            intrinsic = []
            prim = 1
            for p, v in sorted(factorize(val).items()):
                check(
                    f'V1 odd/coprime ({X},{Y}) g={g} p={p}',
                    p % 2 == 1 and X % p != 0 and Y % p != 0,
                )
                e = apparition_rank(X, Y, p)
                if e == g:
                    prim *= p**v
                    continue
                h = g // e
                check(
                    f'V1 intrinsic-shape ({X},{Y}) g={g} p={p}',
                    g % e == 0
                    and h > 1
                    and all(q == p for q in factorize(h))
                    and v == 1
                    and p == P_g,
                    f'e={e} h={h} v={v} P(g)={P_g}',
                )
                intrinsic.append(p)
            check(f'V1 at-most-one ({X},{Y}) g={g}', len(intrinsic) <= 1)
            check(f'V1 prim>=Phi/P ({X},{Y}) g={g}', prim * P_g >= val)
            if min(X, Y) >= 3:
                check(f'V1 prim>1 ({X},{Y}) g={g}', prim > 1)
            elif (X, Y, g) == (2, 1, 6):
                check('V1 exception (2,1) g=6 prim==1', prim == 1)
                exception_seen = True
    check('V1 exception pair exercised', exception_seen)
    print(
        f'  {len(TOY_PAIRS)} pairs, {classified} (pair, g) instances '
        'fully classified; exception (2,1,6) sharp'
    )


# --- V2: size inequality, integer form -------------------------------


def run_v2() -> None:
    """Compute run v2."""
    print('V2: phi >= c enumeration + integer size inequality')
    eq = []
    for g in range(2, 2001):
        phi, c = euler_phi(g), 2 ** (omega(g) - 1)
        check(f'V2 phi>=c g={g}', phi >= c)
        if phi == c:
            eq.append(g)
    check('V2 equality set {2,6}', eq == [2, 6], f'eq={eq}')
    for X, Y in TOY_PAIRS:
        for g in range(2, 25):
            phi, c = euler_phi(g), 2 ** (omega(g) - 1)
            lhs = phi_g_value(X, Y, g)
            rhs = X ** (phi - c) * (X - Y) ** c
            check(f'V2 size ({X},{Y}) g={g}', lhs >= rhs)
    print('  equality set = {2, 6}; inequality green on all toy pairs')


# --- V3: exact window constants with certificates ---------------------
# I_B = (alpha, beta), alpha = log2 3, beta = alpha + 1/(3 B ln 2);
# all endpoint arithmetic on certified rational sandwiches.


class Sandbox:
    """Define Sandbox."""

    def __init__(self, B: Any, terms: Any = 80) -> None:
        """Initialize the instance."""
        self.B = B
        self.terms = terms
        self._refresh()

    def _refresh(self) -> None:
        (l2, h2), (l3, h3) = log_sandwiches(self.terms)
        self.l2, self.h2, self.l3, self.h3 = l2, h2, l3, h3
        self.alpha_lo, self.alpha_hi = l3 / h2, h3 / l2
        self.beta_lo = self.alpha_lo + Fraction(1, 3 * self.B) / h2
        self.beta_hi = self.alpha_hi + Fraction(1, 3 * self.B) / l2

    def widen(self) -> None:
        """Compute widen."""
        self.terms += 40
        self._refresh()

    def separated(self) -> Any:
        """Compute separated."""
        return self.alpha_hi < self.beta_lo


def cf_of_fraction(x: Any, limit: Any = 200) -> Any:
    """Compute cf of fraction."""
    out = []
    num, den = x.numerator, x.denominator
    while den and len(out) < limit:
        a, r = divmod(num, den)
        out.append(a)
        num, den = den, r
    return out


def common_cf_convergents(sb: Any, which: Any, min_qq: Any) -> Any:
    """Compute common cf convergents."""
    # Common CF prefix of the sandwich ends (last agreeing term
    # dropped as safety margin), extended until consecutive
    # convergent denominators q_j q_{j+1} exceed min_qq.
    while True:
        lo, hi = (
            (sb.alpha_lo, sb.alpha_hi) if which == 'alpha' else (sb.beta_lo, sb.beta_hi)
        )
        c1, c2 = cf_of_fraction(lo), cf_of_fraction(hi)
        pref = []
        for a, b in zip(c1, c2):
            if a != b:
                break
            pref.append(a)
        pref = pref[:-1]
        convs, prev, prev2 = [], (1, 0), (0, 1)
        for a in pref:
            cur = (a * prev[0] + prev2[0], a * prev[1] + prev2[1])
            convs.append(cur)
            prev2, prev = prev, cur
        if any(q1 * q2 > min_qq for (_, q1), (_, q2) in itertools.pairwise(convs)):
            return convs
        sb.widen()


def simplest_in_open(u: Any, v: Any) -> Any:
    """Compute simplest in open."""
    # least-denominator rational in the open interval (u, v), 0 < u < v
    if not (0 < u < v):
        raise AssertionError('check failed: 0 < u < v')
    a = u.numerator // u.denominator
    if v > a + 1:
        return Fraction(a + 1)
    fu, fv = u - a, v - a
    if fu == 0:
        m = fv.denominator // fv.numerator + 1
        return a + Fraction(1, m)
    return a + 1 / simplest_in_open(1 / fv, 1 / fu)


def endpoint_margin_certificate(sb: Any, which: Any, qstar: Any) -> Any:
    """Compute endpoint margin certificate."""
    # Certify no rational with denominator <= qstar lies within the
    # sandwich margin of the irrational endpoint: min over q <= qstar
    # of |q x - p| is attained at a convergent denominator
    # (best-approximation theorem); each convergent distance is
    # lower-bounded through the sandwich and compared with the margin
    # width qstar * W.
    for _ in range(8):
        convs = common_cf_convergents(sb, which, qstar * qstar)
        lo, hi = (
            (sb.alpha_lo, sb.alpha_hi) if which == 'alpha' else (sb.beta_lo, sb.beta_hi)
        )
        best = None
        for p, q in convs:
            if q > qstar:
                break
            lo_val, hi_val = q * lo - p, q * hi - p
            if lo_val > 0:
                dist = lo_val
            elif hi_val < 0:
                dist = -hi_val
            else:
                dist = Fraction(0)  # undecided sign: widen
            best = dist if best is None else min(best, dist)
        if best is not None and best > qstar * (hi - lo):
            return True
        sb.widen()
    return False


def window_membership(sb: Any, n: Any, k: Any) -> Any:
    """Compute window membership."""
    # returns +1 certified inside, -1 certified outside, 0 undecided
    d_lo = n * sb.l2 - k * sb.h3
    d_hi = n * sb.h2 - k * sb.l3
    if d_lo > 0 and d_hi < Fraction(k, 3 * sb.B):
        return 1
    if d_hi <= 0 or d_lo >= Fraction(k, 3 * sb.B):
        return -1
    return 0


def q0_certified(B: Any, brute_limit: Any = 0) -> Any:
    """Compute q0 certified."""
    sb = Sandbox(B)
    while not sb.separated():
        sb.widen()
    x = simplest_in_open(sb.alpha_hi, sb.beta_lo)
    nhat, khat = x.numerator, x.denominator
    while True:
        m = window_membership(sb, nhat, khat)
        if m == 1:
            break
        check(f'V3 candidate inside B={B}', m == 0)  # never certified out
        sb.widen()
    check(f'V3 alpha margin B={B}', endpoint_margin_certificate(sb, 'alpha', khat))
    check(f'V3 beta margin B={B}', endpoint_margin_certificate(sb, 'beta', khat))
    if brute_limit:
        bq = brute_q0(B, brute_limit, sb)
        check(
            f'V3 brute cross-check B={B}',
            bq == (nhat, khat),
            f'brute={bq} algo={(nhat, khat)}',
        )
    return (nhat, khat), sb


def brute_q0(B: Any, limit: Any, sb: Any) -> Any:
    """Compute brute q0."""
    for k in range(1, limit + 1):
        n = (k * sb.alpha_lo).__floor__()
        for cand in (n, n + 1, n + 2):
            m = window_membership(sb, cand, k)
            check(f'V3 brute decided B={B} k={k}', m != 0)
            if m == 1:
                return (cand, k)
    return None


def q1_certified(B: Any, x0: Any, sb: Any) -> Any:
    """Compute q1 certified."""
    # least denominator among rationals in I_B other than x0: the two
    # flanking open intervals have one exact rational endpoint each
    left = simplest_in_open(sb.alpha_hi, x0)
    right = simplest_in_open(x0, sb.beta_lo)
    check(
        f'V3 q1 alpha margin B={B}',
        endpoint_margin_certificate(sb, 'alpha', left.denominator),
    )
    check(
        f'V3 q1 beta margin B={B}',
        endpoint_margin_certificate(sb, 'beta', right.denominator),
    )
    x1 = left if left.denominator <= right.denominator else right
    return x1


def beta0_sandwich(nh: Any, kh: Any, sb: Any) -> Any:
    """Compute beta0 sandwich."""
    # exact rational bounds on beta0 = ln D(1)/ln X for the direction
    # (nh, kh): D(1) = 3^kh (e^delta - 1), delta = nh ln2 - kh ln3;
    # e^delta - 1 in (delta_lo, delta_hi (1 + delta_hi)) for
    # delta_hi < 1/2, then a dyadic bracket 2^-(a+1) <= . <= 2^-b
    # turns its log into ln2 multiples.
    d_lo = nh * sb.l2 - kh * sb.h3
    d_hi = nh * sb.h2 - kh * sb.l3
    if not (0 < d_lo <= d_hi < Fraction(1, 2)):
        raise AssertionError('check failed: 0 < d_lo <= d_hi < Fraction(1, 2)')
    em1_lo, em1_hi = d_lo, d_hi * (1 + d_hi)
    a = 0
    while Fraction(1, 2 ** (a + 1)) > em1_lo:
        a += 1
    b = 0
    while Fraction(1, 2 ** (b + 1)) >= em1_hi:
        b += 1
    num_lo = kh * sb.l3 - (a + 1) * sb.h2
    num_hi = kh * sb.h3 - b * sb.l2
    return num_lo / (nh * sb.h2), num_hi / (nh * sb.l2)


# Exact published constants (claim (iii) and L79's radii)
Q0_EXPECT = 72057431991
DIR0_EXPECT = (114208327604, 72057431991)
Q1_EXPECT = {2**68: 78644250661, 2**71: 137528045312}
DIR1_EXPECT = {2**68: (124648188195, 78644250661), 2**71: (217976794617, 137528045312)}
K0_EXPECT = {2**68: 24771202935, 2**71: 70063542295}


def run_v3(quick: bool) -> None:
    """Compute run v3."""
    print('V3: exact window constants q0/q1 with certificates')
    toys = [(10**3, 4000)] if quick else [(10**3, 4000), (10**4, 40000)]
    for B, brute in toys:
        (nh, kh), _ = q0_certified(B, brute_limit=brute)
        print(f"  toy B' = {B}: q0 = {kh}, direction ({nh}, {kh})")
    beta0 = None
    for B in (2**68, 2**71):
        tag = f'2^{B.bit_length() - 1}'
        (nh, kh), sb = q0_certified(B)
        check(f'V3 q0 B={tag}', (nh, kh) == DIR0_EXPECT, f'got {(nh, kh)}')
        check(f'V3 primitive B={tag}', gcd(nh, kh) == 1)
        K0 = K0_EXPECT[B]
        check(f'V3 K0 radius B={tag}', 1000 * K0**2 <= 2079 * B < 1000 * (K0 + 1) ** 2)
        check(f'V3 q0>K0 B={tag}', kh > K0)
        x1 = q1_certified(B, Fraction(nh, kh), sb)
        q1 = x1.denominator
        check(f'V3 q1 B={tag}', q1 == Q1_EXPECT[B], f'got {q1}')
        check(f'V3 dir1 B={tag}', (x1.numerator, q1) == DIR1_EXPECT[B])
        check(f'V3 2q0>q1 B={tag}', 2 * kh > q1)
        b0 = beta0_sandwich(nh, kh, sb)
        print(
            f'  B = {tag}: q0 = {kh}, q1 = {q1}, K0 = {K0}, '
            f'beta0 in [{float(b0[0]):.13f}, {float(b0[1]):.13f}]'
            ' (display; bounds exact)'
        )
        if beta0 is None:
            beta0 = (b0, sb)
    # certified beta0 interval + theta table on the first direction
    (b0_lo, b0_hi), sb = beta0
    check(
        'V3 beta0 interval',
        Fraction(999999999667, 10**12) <= b0_lo
        and b0_hi <= Fraction(999999999677, 10**12),
        f'[{float(b0_lo)}, {float(b0_hi)}]',
    )
    # ln P(g)/ln X <= (3 ln2 + ln3)/(nhat0 ln2) for g <= 24, exact
    nh0 = DIR0_EXPECT[0]
    lnP_ratio_hi = (3 * sb.h2 + sb.h3) / (nh0 * sb.l2)
    for g in range(2, 25):
        c = 2 ** (omega(g) - 1)
        # theta(g) >= phi/g - 2e-10  <=>
        # c (1 - beta0) + lnP/lnX <= 2e-10 * g, via certified bounds
        check(
            f'V3 theta g={g}', c * (1 - b0_lo) + lnP_ratio_hi <= Fraction(2, 10**10) * g
        )
    print('  theta(g) >= phi(g)/g - 2e-10 certified for 2 <= g <= 24')


# --- V4: coverage instances on toy windows ---------------------------


def enumerate_window(sb: Any, K: Any) -> Any:
    """Compute enumerate window."""
    pairs = []
    for k in range(1, K + 1):
        n = (k * sb.alpha_lo).__floor__()
        for cand in (n, n + 1, n + 2):
            m = window_membership(sb, cand, k)
            check(f'V4 decided k={k}', m != 0)
            if m == 1:
                pairs.append((cand, k))
    return pairs


def run_v4(quick: bool) -> None:
    """Compute run v4."""
    print('V4: per-prime hits + summed coverage on toy windows')
    floors = [(10**3, 3000)] if quick else [(10**3, 3000), (10**4, 20000)]
    y = 500
    primes = [p for p in range(5, y) if is_prime(p)]
    for B, K in floors:
        sb = Sandbox(B)
        while not sb.separated():
            sb.widen()
        pairs = enumerate_window(sb, K)
        q0 = min(k for _, k in pairs)
        dirs = {(n // gcd(n, k), k // gcd(n, k)) for n, k in pairs}
        covered = set()
        total = 0
        for p in primes:
            hits = [(n, k) for n, k in pairs if pow(2, n, p) == pow(3, k, p)]
            total += len(hits)
            covered.update(hits)
            if not hits:
                continue
            hit_dirs = {(n // gcd(n, k), k // gcd(n, k)) for n, k in hits}
            check(f'V4 khat>=q0 B={B} p={p}', all(kh >= q0 for _, kh in hit_dirs))
            if len(hit_dirs) == 1:
                nh, kh = next(iter(hit_dirs))
                e = apparition_rank(2**nh, 3**kh, p)
                check(
                    f'V4 count B={B} p={p}',
                    len(hits) <= K // (e * kh),
                    f'hits={len(hits)} bound={K // (e * kh)}',
                )
                check(
                    f'V4 apparition B={B} p={p}',
                    all((k // kh) % e == 0 for _, k in hits),
                )
        agg = len(primes) * (K // q0 + len(dirs))
        check(f'V4 summed coverage B={B}', len(covered) <= min(total, agg))
        print(
            f"  toy B' = {B}, K = {K}: {len(pairs)} pairs, "
            f'{len(dirs)} direction(s), q0 = {q0}; primes < {y} '
            f'cover {len(covered)}/{len(pairs)} '
            f'(incidences {total}, aggregate bound {agg})'
        )


# --- V5: sign scope ----------------------------------------------------


def run_v5() -> None:
    """Compute run v5."""
    print('V5: fixtures at g = 1 (statement silent) + mirror rays')
    for n, k in [(1, 1), (3, 2), (11, 7)]:
        check(f'V5 fixture ({n},{k}) g=1', gcd(n, k) == 1)
        check(f'V5 fixture ({n},{k}) negative side', 2**n < 3**k)

    def pure_power_of(base: Any, m: Any) -> Any:
        while m % base == 0:
            m //= base
        return m == 1

    for X, Y in MIRROR_PAIRS:
        check(f'V5 mirror ({X},{Y}) in V1/V2 sweep', (X, Y) in TOY_PAIRS)
        check(
            f'V5 mirror ({X},{Y}) is 3^khat > 2^nhat form',
            pure_power_of(3, X) and pure_power_of(2, Y) and X > Y,
        )
    print('  fixtures silent by scope; mirror rays swept in V1/V2')


def main() -> None:
    """Run the evidence verification suite."""
    ap = argparse.ArgumentParser()
    ap.add_argument('--quick', action='store_true')
    args = ap.parse_args()
    run_v1(16 if args.quick else 24)
    run_v2()
    run_v3(args.quick)
    run_v4(args.quick)
    run_v5()
    print(f'\n{CHECKS["pass"]} checks passed')
    print('ALL CHECKS PASSED')


if __name__ == '__main__':
    main()
