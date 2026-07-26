#!/usr/bin/env python3
"""Evidence for L76 (ray p-adic rigidity of D(g) = 2^(g nh) - 3^(g kh)).

What this checks
----------------
On seven rays — positive side (2, 1), (5, 3), (7, 4), (8, 5), (13, 8) and
cousin side (3, 2), (19, 12), with per-ray level caps g <= 16/10/8/8/5
and 12/4 (full; quick halves each cap, minimum 3) — factor every |D(g)|
completely (exact arithmetic) and verify, for every prime p seen on the
ray with rank of apparition e = min{j : p | D(j)}:

1. (i)   apparition set: p | D(g) iff e | g, at every level g of the
         ray; and e = ord_p(2^nh 3^(-kh)) computed independently from
         the factorization of p - 1.
2. (ii)  LTE valuation: v_p(D(g)) = v_p(D(e)) + v_p(g/e) at every
         divisible level.
3. per-level bound: v_p(D(g)) <= v_p(D(e)) + log_p(g), integer form
         p^(v_p(D(g)) - v_p(D(e))) <= g.
4. summed-lift identity: over m <= M = floor(g_max/e), the total
         valuation equals M * v_p(D(e)) + (M - s_p(M))/(p - 1) with
         s_p the base-p digit sum (Legendre's formula) — the linear,
         corrected form of the summed mass statement.

Failures are counted per part and reported as one named check per part
(a failing check names the first offending (ray, p, g)).

Exact arithmetic only (integers throughout). Deterministic.
Runtime: well under a second in both modes (--quick and full ~0.1 s).
"""

import sys
from pathlib import Path

from tools import Checker, evidence_parser, vp

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from ntheory import factorize, mult_order  # noqa: E402

# rays: (nh, kh, level cap); direction reduced (gcd = 1), both signs
RAYS = [(2, 1, 16), (5, 3, 10), (7, 4, 8), (8, 5, 8), (13, 8, 5),
        (3, 2, 12), (19, 12, 4)]


def digit_sum(m: int, p: int) -> int:
    """Base-p digit sum of m >= 0."""
    s = 0
    while m:
        s += m % p
        m //= p
    return s


def main() -> int:
    arguments = evidence_parser(
        'Verify L76: apparition sets, LTE valuations, the per-level '
        'mass bound, and the exact summed-lift identity on seven rays.',
    ).parse_args()
    checker = Checker()

    parts = ('apparition', 'order', 'lte', 'per_level', 'summed')
    fails: dict[str, tuple | None] = dict.fromkeys(parts)
    counts: dict[str, int] = dict.fromkeys(parts, 0)

    def record(part: str, ok: bool, where: tuple) -> None:
        counts[part] += 1
        if not ok and fails[part] is None:
            fails[part] = where

    for nh, kh, cap in RAYS:
        gmax = cap if not arguments.quick else max(3, cap // 2)
        ray = (nh, kh)
        levels = {g: 2**(g * nh) - 3**(g * kh) for g in range(1, gmax + 1)}
        ranks: dict[int, int] = {}
        for g in range(1, gmax + 1):
            if abs(levels[g]) == 1:
                continue
            for p in factorize(abs(levels[g])):
                ranks.setdefault(p, g)
        for p, e in ranks.items():
            # (i) rank equals the order of r = 2^nh 3^(-kh) mod p
            r = pow(2, nh, p) * pow(pow(3, kh, p), p - 2, p) % p
            record('order', mult_order(r, p, factorize(p - 1)) == e,
                   (ray, p, e))
            for g in range(1, gmax + 1):
                if abs(levels[g]) == 1:
                    continue
                divides = levels[g] % p == 0
                record('apparition', divides == (g % e == 0), (ray, p, g))
                if divides:
                    v_g = vp(levels[g], p)
                    v_e = vp(levels[e], p)
                    record('lte', v_g == v_e + vp(g // e, p), (ray, p, g))
                    record('per_level', p**(v_g - v_e) <= g, (ray, p, g))
            # summed-lift identity over the checked range
            M = gmax // e
            total = sum(vp(levels[e * m], p) for m in range(1, M + 1))
            expected = M * vp(levels[e], p) + (M - digit_sum(M, p)) // (p - 1)
            record('summed', total == expected, (ray, p, M))

    names = {
        'apparition': '(i) apparition set is exactly eZ on every ray',
        'order': '(i) rank of apparition = ord_p(2^nh 3^-kh)',
        'lte': '(ii) v_p(D(g)) = v_p(D(e)) + v_p(g/e) at every level',
        'per_level': 'per-level bound p^(v_p(D(g)) - v_p(D(e))) <= g',
        'summed': 'summed lift = M v_p(D(e)) + (M - s_p(M))/(p - 1)',
    }
    for part, name in names.items():
        checker.check(
            f'{name} [{counts[part]} instances]',
            fails[part] is None,
            f'first failure at (ray, p, g/e/M) = {fails[part]}',
        )

    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
