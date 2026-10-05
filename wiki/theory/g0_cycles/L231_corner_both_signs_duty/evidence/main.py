#!/usr/bin/env python3
"""Evidence for L231 (composite C2: both-signs block duty at the corner).

What this checks
----------------
The proof consumes pinned continued-fraction facts ONLY (no floor,
ceiling, ladder, or width input); this leg certifies exactly those
facts:

1. The convergent chain itself: constructing the W92 context certifies
   that (p_42, q_42), (p_43, q_43), (p_44, q_44) are consecutive
   convergents of delta = log2(3) (exact unimodularity and certified
   error signs; construction raises on any failure).
2. The squeeze chain, certified as enclosure separations:
   eps_42 = |q_42 delta - p_42| = 4.78315665e-21
   > 1/(q_42 + q_43) = 2.99785e-21
   > eps_43 = ceil(q_43 delta) - q_43 delta = 1.28410754e-22.
   Hence any block with 0 < c - l delta <= eps_43 has ||l delta|| <
   eps_42, so by best approximation l >= q_43.
3. The consistency cross-check required by the standard convergent
   inequalities: 1/eps_43 = 7.7875e21 lies in
   (q_42 + q_43, q_43 + q_44), certified.
4. The all-lower contradiction's input: Lambda(q') = eps_43 ln 2 is
   certified strictly positive, and eps_43 agrees with Lambda(q')/ln 2
   (same seven-digit print).
5. The exact integer contradiction threshold: q_43 = q' (the corner
   cell's odd-step count, pinned against an independent 21-digit
   literal), so two or more blocks with every l_b >= q_43 force
   Sum l_b >= 2 q_43 > q' (exact integers).

Exact arithmetic only (integers and Fractions; the interval endpoints
are outward-rounded dyadics).  Deterministic.  Order predicates raise
on straddle rather than guess.  Exit 0 iff all checks pass.

Runtime: ~0.2 s at the default BITS = 500 (--quick is accepted for
harness uniformity and changes nothing; pass --bits 700 for the
stability rerun, ~0.4 s: every check must hold at both precisions).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

sys.path.insert(0, f'{__file__.rsplit("/", 1)[0]}/util')

from w92_core import (
    IV,
    P42,
    P43,
    P44,
    Q42,
    Q43,
    Q44,
    W92,
    matches_print,
)


def main():
    parser = evidence_parser(
        'Verify L231: the pinned CF facts behind the both-signs block '
        'duty at the corner cell (q\', p\') -- the squeeze chain, the '
        'consistency window, and Lambda(q\') > 0.'
    )
    parser.add_argument(
        '--bits',
        type=int,
        default=500,
        help='working precision in fractional bits (stability rerun: 700)',
    )
    arguments = parser.parse_args()
    bits = arguments.bits
    checker = Checker()

    # 1. constructing the context certifies the convergent chain
    context = W92(bits=bits)
    checker.check(
        'certified convergent chain reproduces the pinned constants '
        '(p_42, q_42), (p_43, q_43), (p_44, q_44)',
        context.convergents[42] == (P42, Q42)
        and context.convergents[43] == (P43, Q43)
        and context.convergents[44] == (P44, Q44),
    )

    # 2. the squeeze chain
    eps_42 = -context.s_j(42)
    eps_43 = context.eps(Q43)
    boundary = Fraction(1, Q42 + Q43)
    checker.check(
        'eps_42 reproduces 4.78315665e-21',
        matches_print(eps_42, '4.78315665e-21'),
    )
    checker.check(
        '1/(q_42 + q_43) reproduces 2.99785e-21',
        matches_print(IV.exact(boundary, bits), '2.99785e-21'),
    )
    checker.check(
        'eps_43 reproduces 1.28410754e-22',
        matches_print(eps_43, '1.28410754e-22'),
    )
    checker.check(
        'eps_42 > 1/(q_42 + q_43) (certified)',
        eps_42.gt(boundary),
    )
    checker.check(
        '1/(q_42 + q_43) > eps_43 (certified)',
        eps_43.lt(boundary),
    )

    # 3. the consistency cross-check
    recip_eps_43 = eps_43.recip()
    checker.check(
        '1/eps_43 reproduces 7.7875e21',
        matches_print(recip_eps_43, '7.7875e21'),
    )
    checker.check(
        '1/eps_43 in (q_42 + q_43, q_43 + q_44) (certified)',
        recip_eps_43.gt(Q42 + Q43) and recip_eps_43.lt(Q43 + Q44),
    )

    # 4. the all-lower contradiction's input
    lam = context.lam(Q43)
    checker.check(
        "Lambda(q') certified strictly positive",
        lam.gt(0),
    )
    checker.check(
        "Lambda(q')/ln 2 agrees with eps_43 (same print)",
        matches_print(lam / context.ln2, '1.28410754e-22'),
    )

    # 5. the exact integer contradiction threshold; q' is pinned by an
    # independent literal (not w92_core's Q43), so q_43 = q' is a real
    # identity check rather than a tautology
    q_prime = 205632218873398596256
    checker.check(
        "q_43 equals the corner odd budget q' (independent literal pin)",
        Q43 == q_prime,
    )
    checker.check(
        "two blocks of l_b >= q_43 overflow the odd budget: 2 q_43 > q'",
        2 * Q43 > q_prime,
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
