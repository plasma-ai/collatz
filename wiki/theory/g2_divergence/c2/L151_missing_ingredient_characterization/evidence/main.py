#!/usr/bin/env python3
"""Evidence for L151 (missing-ingredient characterization).

What this checks (the proved package's machine-checkable content,
re-derived from own orbit machinery)
----------------------------------------------------------------
1. Chain identity: prod 3u/(3u + eps) == 3^L u_0 / (2^A u_L) exactly,
   on assorted chains both signs, closed and open (_proof.md sec 3).
2. Both-signs pin lemma computations: T_{+1}(1) = 1 with doubling
   count 2 and root relation 3/4; T_{-1}(1) = 1 with doubling count 1
   and root relation 3/2 (_proof.md sec 2).
3. The -1 non-root closed relations, re-derived (not hardcoded): the
   orbit of 5 closes on support {5,7} with deposit 9/8 = 3^2/2^3 at
   (L,A) = (2,3); the orbit of 17 closes on a 7-element support with
   deposit 2187/2048 = 3^7/2^11 at (7,11) (_proof.md sec 4).
4. Box-scoped cycle census (independent; honest scope: supports with
   min element <= BOX and period <= CAP, found by starting at the
   min): eps = +1 yields exactly {1}; eps = -1 yields exactly {1},
   {5,7}, and the 17-cycle (_proof.md sec 5's in-box half).
5. Closed => pure-lattice with no u-ratio; open chains deposit
   exactly u_0/u_L times the lattice point and are off-lattice for
   the sampled non-3-power ratios (the identity's two faces).
6. The corrected dichotomy (_proof.md sec 3): 3-power tails deposit
   on-lattice WITHOUT closing on both signs (+1: 3 -> 5 -> 1 gives
   27/32; -1: 3 -> 1 gives 9/8, COLLIDING with the {5,7} value);
   exhaustive fertile-start box: on-lattice iff closed; T_eps images
   are never divisible by 3.

The hypothesis itself (statement part I) and MI-1 (part III) are not
machine-checkable here and nothing below touches them; the flank
theorems (L57, L132, L152, L133) carry their own evidence estates.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick: census box 10^4, period cap 10^3),
~15 s (default = full: census box 10^5, period cap 10^4).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser


def v2(n: Any) -> Any:
    """Exact 2-adic valuation of a positive integer."""
    a = 0
    while n % 2 == 0:
        n //= 2
        a += 1
    return a


def v3(n: Any) -> Any:
    """Exact 3-adic valuation of a positive integer."""
    a = 0
    while n % 3 == 0:
        n //= 3
        a += 1
    return a


def is_lattice_point(q: Any) -> Any:
    """Exact membership of the positive rational q in 2^Z 3^Z."""
    for n in (q.numerator, q.denominator):
        for p in (2, 3):
            while n % p == 0:
                n //= p
        if n != 1:
            return False
    return True


def step(u: Any, eps: Any) -> Any:
    """One accelerated odd step: odd u -> (odd u', doubling count a), with the defining relation 3u + eps = 2^a u' asserted exactly."""
    if not (u % 2 == 1 and u > 0):
        raise AssertionError('check failed: u % 2 == 1 and u > 0')
    m = 3 * u + eps
    a = v2(m)
    up = m >> a
    if not (up % 2 == 1 and m == (2**a) * up):
        raise AssertionError('check failed: up % 2 == 1 and m == (2 ** a) * up')
    return up, a


def chain(u0: Any, eps: Any, length: Any) -> Any:
    """The orbit chain u_0 ..

    u_L (L = length) and per-step doubling counts.
    """
    us, counts = [u0], []
    for _ in range(length):
        up, a = step(us[-1], eps)
        us.append(up)
        counts.append(a)
    return us, counts


def deposit(us: Any, eps: Any) -> Any:
    """prod_{i<L} 3u_i/(3u_i + eps), exact."""
    p = Fraction(1)
    for u in us[:-1]:
        p *= Fraction(3 * u, 3 * u + eps)
    return p


def telescoped(us: Any, counts: Any) -> Any:
    """3^L u_0 / (2^A u_L), exact."""
    return Fraction(3 ** len(counts) * us[0], 2 ** sum(counts) * us[-1])


def cycle_support(u0: Any, eps: Any, cap: Any) -> Any:
    """Iterate T_eps from u0 up to cap steps; on the first revisit return the cycle's element set, else None.

    Exact.
    """
    seen = {u0: 0}
    us = [u0]
    for i in range(1, cap + 1):
        up, _ = step(us[-1], eps)
        if up in seen:
            return frozenset(us[seen[up] :])
        seen[up] = i
        us.append(up)
    return None


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify the machine-checkable content of L151 (missing-'
        'ingredient characterization): the chain identity, the '
        'both-signs pin computations, the -1 closed relations, an '
        'independent box census, and the corrected on-lattice '
        'dichotomy with its 3-power-tail counterexamples.'
    ).parse_args()
    checker = Checker()
    box, cap = (10**4, 10**3) if arguments.quick else (10**5, 10**4)

    # 1. Chain identity on assorted chains, both signs.
    identity_ok = True
    for eps in (+1, -1):
        for u0 in (1, 5, 7, 17, 27, 97, 2**20 + 1, 3**12 + 2):
            for length in (1, 3, 11, 40):
                us, counts = chain(u0, eps, length)
                if deposit(us, eps) != telescoped(us, counts):
                    identity_ok = False
    checker.check(
        'chain identity: prod 3u/(3u+eps) == 3^L u0/(2^A uL) exactly '
        'on 64 chains (8 starts x 4 lengths x both signs)',
        identity_ok,
    )

    # 2. Both-signs pin lemma computations.
    up, a = step(1, +1)
    checker.check(
        'pin lemma at +1: T_{+1}(1) = 1 with doubling count 2, root '
        'relation 3/4 = 3^1/2^2',
        up == 1 and a == 2 and deposit([1, 1], +1) == Fraction(3, 4),
    )
    up, a = step(1, -1)
    checker.check(
        'pin lemma at -1: T_{-1}(1) = 1 with doubling count 1, root '
        'relation 3/2 = 3^1/2^1 (the pin exists on BOTH signs)',
        up == 1 and a == 1 and deposit([1, 1], -1) == Fraction(3, 2),
    )

    # 3. The -1 non-root closed relations, from own orbit machinery.
    checker.check(
        '-1 orbit of 5 closes on support {5,7}',
        cycle_support(5, -1, 100) == frozenset({5, 7}),
    )
    us, counts = chain(5, -1, 2)
    checker.check(
        '{5,7} relation: closed at (L,A) = (2,3), deposit 9/8 = 3^2/2^3 exactly',
        us[-1] == 5 and sum(counts) == 3 and deposit(us, -1) == Fraction(9, 8),
    )
    support17 = cycle_support(17, -1, 1000)
    checker.check(
        '-1 orbit of 17 closes on a 7-element support with minimum 17',
        support17 is not None and len(support17) == 7 and min(support17) == 17,
    )
    us, counts = chain(17, -1, 7)
    checker.check(
        '17-cycle relation: closed at (L,A) = (7,11), deposit '
        '2187/2048 = 3^7/2^11 exactly',
        us[-1] == 17 and sum(counts) == 11 and deposit(us, -1) == Fraction(2187, 2048),
    )

    # 4. Independent box census. Scope: any cycle with min element
    # <= box and period <= cap is found by starting at its min (the
    # orbit from the min IS the cycle); exhaustiveness beyond the box
    # is not claimed.
    for eps, expected_mins in ((+1, [1]), (-1, [1, 5, 17])):
        supports = set()
        for u0 in range(1, box + 1, 2):
            s = cycle_support(u0, eps, cap)
            if s is not None and min(s) == u0:
                supports.add(s)
        checker.check(
            f'census eps={eps:+d} (min <= 10^{len(str(box)) - 1}, '
            f'period <= {cap}): cycle-support minima are exactly '
            f'{expected_mins}',
            sorted(min(s) for s in supports) == expected_mins,
        )

    # 5. Closed => pure lattice point (no u-ratio); open chains carry
    # exactly the u0/uL ratio and the samples are off-lattice.
    for eps, start, length in ((-1, 5, 2), (-1, 17, 7), (+1, 1, 1), (-1, 1, 1)):
        us, counts = chain(start, eps, length)
        checker.check(
            f'closed chain at {start} (eps={eps:+d}): deposit is the '
            f'pure lattice point 3^{length}/2^{sum(counts)}',
            us[-1] == us[0]
            and deposit(us, eps) == Fraction(3**length, 2 ** sum(counts)),
        )
    for eps, start, length in ((+1, 7, 4), (-1, 27, 9), (+1, 97, 13)):
        us, counts = chain(start, eps, length)
        d = deposit(us, eps)
        checker.check(
            f'open chain u0={start} eps={eps:+d} L={length}: deposit '
            f'== (u0/uL) x lattice point, and off-lattice here',
            us[-1] != us[0]
            and d / Fraction(3**length, 2 ** sum(counts)) == Fraction(us[0], us[-1])
            and not is_lattice_point(d),
        )

    # 6. The corrected dichotomy: tails, fertile-start box, sterile
    # images.
    us, counts = chain(3, +1, 2)
    checker.check(
        '+1 tail 3 -> 5 -> 1: deposit 27/32 = 3^3/2^5 ON-lattice, '
        'chain NOT closed, and u0 = 3^{v3(u0)} uL',
        us == [3, 5, 1]
        and deposit(us, +1) == Fraction(27, 32)
        and is_lattice_point(Fraction(27, 32))
        and us[-1] != us[0]
        and us[0] == 3 ** v3(us[0]) * us[-1],
    )
    us, counts = chain(3, -1, 1)
    checker.check(
        '-1 tail 3 -> 1: deposit 9/8 ON-lattice, not closed, value '
        'COLLIDES with the {5,7} closed relation (asymmetry forms '
        'must read closed-chain structure, never deposited values)',
        us == [3, 1]
        and deposit(us, -1) == Fraction(9, 8)
        and us[-1] != us[0]
        and us[0] == 3 ** v3(us[0]) * us[-1],
    )
    for eps in (+1, -1):
        dichotomy_ok = True
        for u0 in range(1, 100, 2):
            if u0 % 3 == 0:
                continue
            us = chain(u0, eps, 20)[0]
            for length in range(1, 21):
                prefix = us[: length + 1]
                if is_lattice_point(deposit(prefix, eps)) != (prefix[-1] == prefix[0]):
                    dichotomy_ok = False
        checker.check(
            f'fertile-start box eps={eps:+d} (3-coprime u0 < 100, '
            f'L <= 20): deposit on-lattice IFF the chain closes',
            dichotomy_ok,
        )
    for eps in (+1, -1):
        checker.check(
            f'sterile images eps={eps:+d}: T_eps values are never '
            f'divisible by 3 (endpoints of L >= 1 chains are '
            f"3-coprime -- the dichotomy's reduction step)",
            all(
                u % 3 != 0 for u0 in range(1, 200, 2) for u in chain(u0, eps, 15)[0][1:]
            ),
        )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
