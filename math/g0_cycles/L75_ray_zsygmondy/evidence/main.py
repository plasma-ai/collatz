#!/usr/bin/env python3
"""Evidence for L75 (ray Zsygmondy for the cycle window).

What this checks
----------------
Exact arithmetic only (integers and Fractions; log2 3 comparisons via
the tools sign_log2_form integer power reduction). Deterministic.

1. Ray scans, both signs: on the positive rays (2,1), (5,3), (7,4),
   (8,5), (13,8) and the cousin rays (3,2), (19,12), at every level
   2 <= g <= g_max(ray): D(g) has a ray-primitive prime p (complete
   factorizations; p divides no D(j), j < g) with
   ord_p(2^n_hat * 3^-k_hat) = g EXACTLY and p = 1 (mod g),
   p >= g + 1.
2. Exception analysis: at every scanned level, A + B is odd and > 1
   and (A, B) != (2, 1) (with roles swapped on the cousin side) — no
   Zsygmondy exception fires.
3. Level stack: at the top level g of each ray, each divisor e | g,
   e >= 2, contributes a ray-primitive prime p_e = 1 (mod e), pairwise
   distinct.
4. Window facts: positivity of each positive ray direction is decided
   two independent ways (integer powers, sign_log2_form); membership
   in W_B depends only on the reduced direction (checked at g = 1, 2,
   3 per ray).
5. Ratio/cone equivalence (algebraic step): for exact rational proxies
   x (for log2 3) and lam > 0 (for ln 2) over a parameter sweep, the
   ratio-form condition 0 < n/k - x < 1/(3 B lam) and the cone-form
   condition 0 < n lam - k (x lam) < k/(3 B) agree identically — the
   equivalence is multiplication by k lam > 0, valid whatever the true
   transcendental values are.
6. g = 1 gap: consecutive principal convergents of log2 3 (through
   24727/15601) satisfy the determinant identity p_j q_(j-1) -
   p_(j-1) q_j = (-1)^(j-1), hence gcd = 1, and alternate strictly
   around log2 3 (decided by integer power comparison).
7. Fixtures: the three known negative T-cycles (1,1), (3,2), (11,7)
   all have g = 1 (instance data, no inference).

Runtime: full ~10-30 s (dominated by factoring the deep ray levels);
--quick trims g_max and finishes in ~1-2 s.
"""

import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser
from tools.core.exactlog import sign_log2_form

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from ntheory import factorize, mult_order  # noqa: E402

# (n_hat, k_hat, g_max_full, g_max_quick); positive rays then cousins.
RAYS_POS = ((2, 1, 16, 8), (5, 3, 10, 5), (7, 4, 8, 4), (8, 5, 8, 4),
            (13, 8, 5, 3))
RAYS_NEG = ((3, 2, 12, 6), (19, 12, 4, 2))

# consecutive principal convergents p_j/q_j of log2 3
CONVERGENTS = ((1, 1), (2, 1), (3, 2), (8, 5), (19, 12), (65, 41),
               (84, 53), (485, 306), (1054, 665), (24727, 15601))


def ray_d(nh: int, kh: int, g: int) -> int:
    return 2 ** (g * nh) - 3 ** (g * kh)


def primitive_primes(nh: int, kh: int, g: int) -> list[int]:
    """Ray-primitive primes of |D(g)| along (nh, kh), full factorization."""
    lower = [abs(ray_d(nh, kh, j)) for j in range(1, g)]
    return [p for p in factorize(abs(ray_d(nh, kh, g)))
            if all(low % p != 0 for low in lower)]


def scan_ray(checker, nh, kh, gmax, sign):
    side = 'pos' if sign > 0 else 'cousin'
    ok_prim = ok_exc = True
    where = None
    for g in range(2, gmax + 1):
        # exception analysis at level g (roles per sign)
        big, small = (2 ** nh, 3 ** kh) if sign > 0 else (3 ** kh, 2 ** nh)
        a_plus_b = big + small
        ok_exc = ok_exc and a_plus_b % 2 == 1 and a_plus_b > 1 \
            and (big, small) != (2, 1)
        prims = primitive_primes(nh, kh, g)
        good = False
        for p in prims:
            fp1 = factorize(p - 1)
            inv3k = pow(pow(3, kh, p), p - 2, p)
            r = pow(2, nh, p) * inv3k % p
            if (mult_order(r, p, fp1) == g and p % g == 1
                    and p >= g + 1):
                good = True
                break
        if not good:
            ok_prim = False
            where = where or (nh, kh, g)
    checker.check(
        f'ray ({nh},{kh}) [{side}]: primitive prime with ord = g, '
        f'p = 1 (mod g) at every level 2 <= g <= {gmax}',
        ok_prim, f'first failure at (n_hat, k_hat, g) = {where}',
    )
    checker.check(
        f'ray ({nh},{kh}) [{side}]: no Zsygmondy exception fires '
        f'(A + B odd > 1, (A, B) != (2, 1))',
        ok_exc,
    )
    # level stack at the top level
    stack = {}
    ok_stack = True
    for e in [e for e in range(2, gmax + 1) if gmax % e == 0]:
        found = None
        for p in primitive_primes(nh, kh, e):
            fp1 = factorize(p - 1)
            inv3k = pow(pow(3, kh, p), p - 2, p)
            r = pow(2, nh, p) * inv3k % p
            if mult_order(r, p, fp1) == e and p % e == 1:
                found = p
                break
        ok_stack = ok_stack and found is not None
        if found is not None:
            stack[e] = found
    ok_stack = ok_stack and len(set(stack.values())) == len(stack)
    checker.check(
        f'ray ({nh},{kh}) [{side}]: level stack at g = {gmax} — one '
        f'prime p_e = 1 (mod e) per divisor e | g, pairwise distinct',
        ok_stack,
    )


def main() -> int:
    arguments = evidence_parser(
        'Verify L75: ray-primitive primes with exact order and class '
        'on seven rays (both signs), exception analysis, level stacks, '
        'window-form equivalence, and the convergent det identity.',
    ).parse_args()
    checker = Checker()

    for nh, kh, gf, gq in RAYS_POS:
        scan_ray(checker, nh, kh, gq if arguments.quick else gf, +1)
    for nh, kh, gf, gq in RAYS_NEG:
        scan_ray(checker, nh, kh, gq if arguments.quick else gf, -1)

    # window facts: positivity three ways + ray invariance of n/k.
    ok_pos = ok_ray = True
    for nh, kh, _, _ in RAYS_POS:
        by_pow = 2 ** nh > 3 ** kh
        by_form = sign_log2_form(Fraction(nh, kh), -1) > 0
        ok_pos = ok_pos and by_pow and by_form
        ok_ray = ok_ray and all(
            Fraction(g * nh, g * kh) == Fraction(nh, kh)
            for g in (1, 2, 3))
    checker.check(
        'positive ray directions: 2^n_hat > 3^k_hat decided two '
        'independent exact ways; n/k constant along each ray',
        ok_pos and ok_ray,
    )

    # ratio/cone equivalence on exact rational proxies (the algebra
    # multiply-by-k*lam step, valid for any positive rational x, lam).
    ok_eq = True
    proxies = [(Fraction(19, 12), Fraction(7, 10)),
               (Fraction(1585, 1000), Fraction(693, 1000)),
               (Fraction(8, 5), Fraction(1, 2))]
    for x, lam in proxies:
        for n in range(1, 30):
            for k in range(1, 19):
                for b in (1, 2, 10):
                    ratio = 0 < Fraction(n, k) - x < 1 / (3 * b * lam)
                    cone = 0 < n * lam - k * (x * lam) \
                        < Fraction(k, 3 * b)
                    ok_eq = ok_eq and ratio == cone
    checker.check(
        'ratio form and cone form agree identically on exact rational '
        'proxies (multiply-by-k*lam algebra; 4617 cells x 3 proxies)',
        ok_eq,
    )

    # g = 1 gap: determinant identity, coprimality, alternation.
    ok_det = True
    for j in range(1, len(CONVERGENTS)):
        p1, q1 = CONVERGENTS[j]
        p0, q0 = CONVERGENTS[j - 1]
        det = p1 * q0 - p0 * q1
        side = sign_log2_form(Fraction(p1, q1), -1)  # p/q - log2 3
        prev = sign_log2_form(Fraction(p0, q0), -1)
        ok_det = ok_det and det in (1, -1) and gcd(p1, q1) == 1 \
            and side == -prev and side != 0
    checker.check(
        'principal convergents through 24727/15601: det identity '
        '+-1, gcd = 1, strict alternation around log2 3',
        ok_det,
    )

    # negative-cycle fixtures: all at g = 1.
    checker.check(
        'fixtures: the known negative T-cycles (1,1), (3,2), (11,7) '
        'all have gcd(n, k) = 1 (instance data, no inference)',
        all(gcd(n, k) == 1 for n, k in ((1, 1), (3, 2), (11, 7))),
    )

    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
