#!/usr/bin/env python3
"""Evidence for L27 (schema v1 impossibility).

What this checks
----------------
1. (D1) dichotomy, exhaustive: for every odd n below the bound,
   t(n) >= 2 iff n = 3 mod 4 iff v(n) = 1, and t(n) = 1 iff
   n = 1 mod 4 iff v(n) >= 2.
2. (D2) exact drop, exhaustive: for every odd n below the bound with
   t(n) = m >= 2, v(n) = 1 and t(Syr(n)) = m - 1 EXACTLY.
3. (D3) chains, symbolic: from the class residue -1 mod 2^d (d up to
   the depth bound) the determined window valuations are all ones,
   the L-block endpoint class is -1 mod 2^{d-L}; and rho_L computed
   by the (B1)/(B2) recursion equals 3^L - 2^L for L up to 60.
4. Part (i), pointwise increase: on witnesses n = 2^m - 1 + 2^{m+1}u,
   for rational alphas including alpha < 1 and alpha > 1, gauges
   including all-ones bribes, Phi(Syr^L(n)) > Phi(n) by
   cross-multiplied integer powers, with the two gauge factors
   verified exactly equal (scope leg: shallow members included --
   the alpha-adapted obligation fails at EVERY sampled member).
5. Part (ii), forced negativity: for tau <= 4, adversarial gauges
   (bribe 10^6 at the all-ones residue, spread gauges), margin
   q = 999/1000, the class containing the deepest all-ones integer
   has K = q * g_start * 2^L - 3^L * g_end < 0 for EVERY window
   length, with g_start = g_end.
6. Part (ii), evading-certificate search: adaptive partition
   refinement from the trivial partition (failing classes split one
   bit deeper, attacker picks the best window per class), bribed and
   spread gauges, q = 999/1000: the all-ones lineage (2^d - 1, d)
   survives every round with K < 0 and canceled gauge; no round
   certifies every class. Mutation half: the same machinery
   certifies the good class 1 mod 8 (window length 1, q = 4/5,
   flat gauge) with K > 0 -- the searcher can return positives.
7. Degenerate depth: the lone depth-1 class (1, 1) has zero
   determined blocks, so (C2) fails directly.
8. Mirror refutation: for the 3n-1 Syracuse cycle (5, 7), the gauge
   theta^{v2(n-1)} demands theta > 7/5 at one cycle step and
   theta < 7/5 at the other -- no theta serves both. Mutation half:
   each constraint alone admits a theta, so both are load-bearing.
9. Search redirect: for theta = 2 > 3/(2q) with q = 9/10, every
   sampled v = 1 block above the exact threshold contracts
   Phi(n) = n * theta^{t(n)} by a factor < q (exact rationals); and
   a v >= 2 block landing on a large-t target (recharge) is
   exhibited, so the open front is real.

Exact integer/rational arithmetic only. Deterministic. Exit 0 iff
all checks pass.

Runtime: ~3.6 s full (bounds 2^20 exhaustive, refinement to depth
17), ~0.1 s --quick (2^14, depth 10).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, syr_step, v2

BRIBE = 10**6
MARGIN = Fraction(999, 1000)


def trailing_ones(n):
    """Number of trailing 1-bits of a positive integer."""
    t = 0
    while n & 1:
        n >>= 1
        t += 1
    return t


def determined_window(r, d):
    """Greedy (B1) window from the class (r mod 2^d).

    Returns the list of determined block valuations: while the
    current residue depth exceeds the block valuation, the valuation
    is class-determined and the window extends.
    """
    valuations = []
    while True:
        v = v2(3 * r + 1)
        if v >= d:
            return valuations
        valuations.append(v)
        r = ((3 * r + 1) >> v) % (2 ** (d - v))
        d -= v


def window_affine(valuations):
    """(B2) affine data (rho, s) for determined valuations."""
    rho, s = 0, 0
    for v in valuations:
        rho = 3 * rho + 2**s
        s += v
    return rho, s


def gauge_value(gauge, tau, r):
    """Gauge factor of the odd residue r at depth tau."""
    return gauge[r % 2**tau] if tau else Fraction(1)


def coefficient(q, gauge, tau, r, d, valuations, length):
    """(C4) leading coefficient K for the window prefix of length."""
    prefix = valuations[:length]
    _, s = window_affine(prefix)
    end = r
    depth = d
    for v in prefix:
        end = ((3 * end + 1) >> v) % (2 ** (depth - v))
        depth -= v
    g_start = gauge_value(gauge, tau, r)
    g_end = gauge_value(gauge, tau, end)
    return q * g_start * 2**s - 3**length * g_end, g_start, g_end


def best_coefficient(q, gauge, tau, r, d):
    """Attacker's best (C2)-(C4) obligation over all determined lengths.

    Returns (K, g_start, g_end) for the length maximizing K subject to
    (C2) s <= d - 1 and (C3) d >= tau, d - s >= tau; None when no
    length is admissible.
    """
    if d < tau:
        return None
    valuations = determined_window(r, d)
    best = None
    for length in range(1, len(valuations) + 1):
        _, s = window_affine(valuations[:length])
        if s > d - 1 or d - s < tau:
            continue
        k = coefficient(q, gauge, tau, r, d, valuations, length)
        if best is None or k[0] > best[0]:
            best = k
    return best


def adversarial_gauges(tau):
    """Deterministic gauge table family at depth tau: flat, all-ones
    bribe, and spread."""
    residues = [r for r in range(2**tau) if r % 2]
    ones = (2**tau - 1) % 2**tau
    flat = {r: Fraction(1) for r in residues}
    bribe = {r: Fraction(BRIBE) if r == ones else Fraction(1) for r in residues}
    spread = {r: Fraction(3 + 2 * i, 7) for i, r in enumerate(residues)}
    spread[ones] = Fraction(BRIBE)
    return [flat, bribe, spread]


arguments = evidence_parser('Verify L27 (schema v1 impossibility).').parse_args()
checker = Checker()

EXHAUSTIVE = 2**14 if arguments.quick else 2**20
DEPTH = 10 if arguments.quick else 17

# leg 1: (D1) dichotomy, exhaustive
ok = True
for n in range(1, EXHAUSTIVE, 2):
    t, v = trailing_ones(n), v2(3 * n + 1)
    if (t >= 2) != (n % 4 == 3) or (n % 4 == 3) != (v == 1):
        ok = False
        break
    if (t == 1) != (n % 4 == 1) or (n % 4 == 1) != (v >= 2):
        ok = False
        break
checker.check(f'(D1) dichotomy exhaustive, odd n < {EXHAUSTIVE}', ok)

# leg 2: (D2) exact drop, exhaustive
ok = True
for n in range(3, EXHAUSTIVE, 4):  # n = 3 mod 4 iff t(n) >= 2
    m = trailing_ones(n)
    successor, v = syr_step(n)
    if v != 1 or trailing_ones(successor) != m - 1:
        ok = False
        break
checker.check(f'(D2) exact drop exhaustive, odd n < {EXHAUSTIVE}', ok)

# leg 3: (D3) chains, symbolic
ok = True
for d in range(2, 15):
    r = 2**d - 1
    valuations = determined_window(r, d)
    if valuations != [1] * (d - 1):
        ok = False
        break
    end, depth = r, d
    for i, v in enumerate(valuations, start=1):
        end = ((3 * end + 1) >> v) % (2 ** (depth - v))
        depth -= v
        if end != 2**depth - 1:  # endpoint class -1 mod 2^{d-L}
            ok = False
            break
checker.check('(D3) all-ones windows forced, endpoint -1 mod 2^{d-L}, d <= 14', ok)
checker.check(
    '(D3) rho_L = 3^L - 2^L symbolic, L <= 60',
    all(window_affine([1] * length) == (3**length - 2**length, length) for length in range(1, 61)),
)

# leg 4: part (i) pointwise increase + scope leg (every member, every alpha)
ALPHAS = [Fraction(1, 3), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2)]
ok = True
for tau in (0, 1, 2, 4):
    for gauge in adversarial_gauges(tau):
        for length in (1, 2, 5):
            for m in (length + max(tau, 1), length + max(tau, 1) + 3):
                for u in (0, 1, 7):  # shallow members included (u = 0)
                    n = 2**m - 1 + 2 ** (m + 1) * u
                    end = n
                    for _ in range(length):
                        end, v = syr_step(end)
                        if v != 1:
                            ok = False
                    g_n = gauge_value(gauge, tau, n)
                    g_end = gauge_value(gauge, tau, end)
                    if g_n != g_end:
                        ok = False
                    for alpha in ALPHAS:
                        p, r_ = alpha.numerator, alpha.denominator
                        # Phi(end) > Phi(n) iff end^p g_end^r > n^p g_n^r
                        if end**p * g_end.numerator**r_ * g_n.denominator**r_ <= (
                            n**p * g_n.numerator**r_ * g_end.denominator**r_
                        ):
                            ok = False
checker.check('(i) Phi increase on witnesses, 5 alphas, gauges canceled, shallow members', ok)

# leg 5: part (ii) forced negativity on adversarial gauges
ok = True
for tau in (0, 1, 2, 4):
    for gauge in adversarial_gauges(tau):
        for d in (max(tau, 1) + 2, max(tau, 1) + 6):
            r = 2**d - 1  # the residue forced on the max-depth class
            valuations = determined_window(r, d)
            admissible = 0
            for length in range(1, len(valuations) + 1):
                _, s = window_affine(valuations[:length])
                if s > d - 1 or d - s < tau:  # (C2)/(C3) admissibility
                    continue
                admissible += 1
                k, g_start, g_end = coefficient(MARGIN, gauge, tau, r, d, valuations, length)
                if g_start != g_end or k >= 0:
                    ok = False
            if not admissible:
                ok = False
checker.check('(ii) K < 0 with g_start = g_end, all admissible lengths, adversarial gauges', ok)

# leg 6: evading-certificate search by adaptive refinement + mutation half
survived, certified_all = True, False
for tau in (0, 2, 4):
    for gauge in adversarial_gauges(tau):
        classes = [(1, 1)]
        for _ in range(DEPTH):
            failing = []
            for r, d in classes:
                best = best_coefficient(MARGIN, gauge, tau, r, d)
                if best is None or best[0] <= 0:
                    failing.append((r, d))
            if not failing:
                certified_all = True
            lineage = [(r, d) for r, d in failing if r == 2**d - 1]
            if not lineage:
                survived = False
            for r, d in lineage:
                best = best_coefficient(MARGIN, gauge, tau, r, d)
                if best is not None and (best[0] >= 0 or best[1] != best[2]):
                    survived = False
            classes = [(r, d + 1) for r, d in failing] + [
                (r + 2**d, d + 1) for r, d in failing
            ]
checker.check(
    f'(ii) refinement to depth {DEPTH}: all-ones lineage survives, K < 0, gauge canceled',
    survived and not certified_all,
)
good = best_coefficient(Fraction(4, 5), {}, 0, 1, 3)
checker.check('mutation: searcher certifies the good class (1 mod 8), K > 0', good is not None and good[0] > 0)

# leg 7: degenerate depth -- (C2) fails at the lone depth-1 class
checker.check('(C2) fails at depth 1: class (1, 1) has zero determined blocks', determined_window(1, 1) == [])

# leg 8: mirror refutation around the 3n-1 cycle (5, 7) + mutation half
constraints = []  # theta-constraints "value_ratio * theta^(t_out - t_in) < 1 required"
cycle = [5, 7]
for i, n in enumerate(cycle):
    successor, _ = syr_step(n, m=3, b=-1)
    t_in, t_out = v2(n - 1), v2(successor - 1)
    ratio = Fraction(successor, n)
    constraints.append((ratio, t_out - t_in))
# decrease at both steps needs ratio * theta^delta < 1 for each step
lower, upper = Fraction(0), None
ok = True
for ratio, delta in constraints:
    if delta == -1:
        lower = max(lower, ratio)  # ratio / theta < 1  ->  theta > ratio
    elif delta == 1:
        bound = 1 / ratio  # ratio * theta < 1  ->  theta < 1 / ratio
        upper = bound if upper is None else min(upper, bound)
    else:
        ok = False
checker.check(
    'mirror: cycle (5, 7) demands theta > 7/5 and theta < 7/5 -- empty',
    ok and lower == Fraction(7, 5) and upper is not None and upper == Fraction(7, 5) and lower >= upper,
)
checker.check('mutation: each mirror constraint alone is satisfiable', lower > 0 and upper is not None and upper > 0)

# leg 9: search redirect -- theta-gauge prices v = 1 blocks; recharge is real
theta, q = Fraction(2), Fraction(9, 10)
ok = theta > 3 / (2 * q)
# threshold: 1 + 1/(3n) < 2 q theta / 3, i.e. n > 1 / (3 (2 q theta / 3 - 1))
threshold = 1 / (3 * (2 * q * theta / 3 - 1))
for n in [3, 7, 11, 2**10 - 1, 2**16 - 1]:
    if n <= threshold:
        continue
    successor, v = syr_step(n)
    if v != 1:
        continue
    factor = Fraction(successor, n) * theta ** (trailing_ones(successor) - trailing_ones(n))
    if factor >= q:
        ok = False
checker.check('redirect: v = 1 blocks contract Phi = n * theta^t below margin q', ok)
recharge = False
n = 1
while n < 2**12:
    successor, v = syr_step(n)
    if v >= 2 and trailing_ones(successor) >= 4:
        recharge = True
        break
    n += 2
checker.check('redirect: a v >= 2 block recharges t >= 4 (open front is real)', recharge)

sys.exit(checker.finish())
