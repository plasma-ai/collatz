#!/usr/bin/env python3
"""Exact-arithmetic evidence for the odd_frame_periodic_relaxation lead (tier 0).

The lead carries, as received from private correspondence with another
research group (2026), an explicit tower of odd covering frames
L_u = 3^u Q12^2 and the exact rationals attached to it (the per-prime label
masses, the two product unions of the F1/F2 partition, the tower-family fiber
demand and its payment margin), the frame functional d0(L) = 1 - R*(L0) at
its two received frames, and the arena trio.  This script re-derives the
ARITHMETIC LAYER of that correspondence and nothing else -- it does not
reconstruct the covering-system semantics (label legality, the single-use
discipline, the capacity functional R*, the fiber-demand derivation, the
descent identity's s_p and Pi):

1. Q12 = 5*7*11*13*17*19*23*29*31*37*41*43 = 2180460221945005 is the product
   of exactly the primes between 5 and 43; F1 = {5, 17, 19, 29, 43} and
   F2 = {7, 11, 13, 23, 31, 37, 41} partition them; every L_u is odd.
2. The per-prime label identity 1/(q-1) + 1/(q-1)^2 = q/(q-1)^2 at every
   owned prime and at every integer 2 <= q <= 200.
3. The F2 product union 1 - prod_{q in F2} (1 - q/(q-1)^2) equals the
   recorded 18399161165360471/42568187904000000, computed as a running product of the seven complements and checked against the recorded value.
4. The F1 product union equals 793471671529/1835352981504 (derived here; the
   correspondence gives no exact value) and the F2 union is the smaller.
5. The F2 payment margin union_F2 - d0 against the received tower-family
   demand d0 = 10319523074926259863084211/24058793327597715456000000 equals
   the recorded 79360168045282584896333/24058793327597715456000000 and is
   positive; the F1 margin is positive too.
6. Shape note: d0 times prod_{q | Q12} (q-1)^2 is an integer.
7. The arena frame 3^2*5^2*7^2*11*13*17*19 = 509233725; its parent
   5^2*7^2*11*13*17*19 = 56581525 divides it with quotient 3^2.
8. The arena denominator 6635520 = 8*prod(q-1) over {5,7,11,13,17,19}; the
   trio d0 = 4731863/6635520, 1/17280, 339149/3317760 is in lowest terms as
   written and lies on the lattice (1/6635520)Z.
9. The poor-over-rich ordering: the arena demand exceeds the tower-family
   demand, exactly.
10. None of the named elementary relations (either slack added or subtracted,
    both slacks, halving, doubling, complement) carries one recorded demand
    to the other.
11. Negative controls over the label subsets of Q12: F2 is the only subset
    whose product union is the recorded F2 value, and no subset's union,
    complement of union, or bare complement product -- under the received
    two-level masses or single-level masses 1/(q-1) -- equals the received
    d0.  The default run sweeps all 4096 subsets; --quick sweeps the 792
    seven-element subsets.

Every verdict uses integers or ``Fraction``; no floating point and no
decimal display anywhere.  Deterministic; the full run takes well under a
second.  Exit 0 means the stated rationals are internally consistent, not
that the received construction's semantics were verified.
"""

from fractions import Fraction
from itertools import combinations
from math import prod
import sys

from tools import Checker, evidence_parser


# the twelve owned primes and the received partition
Q12_PRIMES = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
F1 = (5, 17, 19, 29, 43)
F2 = (7, 11, 13, 23, 31, 37, 41)

# received exact rationals (tower family L_u = 3^u Q12^2, parent Q12^2)
RECORDED_UNION_F2 = Fraction(18399161165360471, 42568187904000000)
RECORDED_D0_TOWER = Fraction(
    10319523074926259863084211, 24058793327597715456000000
)
RECORDED_MARGIN_F2 = Fraction(
    79360168045282584896333, 24058793327597715456000000
)
# derived here, not received: the F1 union in lowest terms
DERIVED_UNION_F1 = Fraction(793471671529, 1835352981504)

# received arena instance and its trio (all arena quantities)
ARENA_L = 509233725
ARENA_PARENT_PRIMES = (5, 7, 11, 13, 17, 19)
ARENA_DENOMINATOR = 6635520
ARENA_TRIO = (
    ("d0", 4731863, 6635520),
    ("financing slack", 1, 17280),
    ("waste slack", 339149, 3317760),
)
ARENA_D0 = Fraction(*ARENA_TRIO[0][1:])
ARENA_FINANCING_SLACK = Fraction(*ARENA_TRIO[1][1:])
ARENA_WASTE_SLACK = Fraction(*ARENA_TRIO[2][1:])


def is_prime(n: int) -> bool:
    """Return whether ``n`` is prime by trial division (small inputs)."""
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def label_mass(q: int) -> Fraction:
    """Return the two-level label mass q/(q-1)^2 at the owned prime q."""
    return Fraction(q, (q - 1) ** 2)


def complement_product(primes, mass) -> Fraction:
    """Return prod(1 - mass(q)) over the given primes, exactly."""
    return prod((1 - mass(q) for q in primes), start=Fraction(1))


def product_union(primes) -> Fraction:
    """Return 1 - prod(1 - q/(q-1)^2) over the given primes."""
    return 1 - complement_product(primes, label_mass)


def main() -> int:
    args = evidence_parser(
        "Re-derive the arithmetic layer of the odd-frame tower relaxation: "
        "the label identity, the two product unions, the payment margins, "
        "the frame functional's two recorded values, and the arena trio."
    ).parse_args()
    checker = Checker()

    # 1. the owned primes, the partition, and the odd frames
    q12 = prod(Q12_PRIMES)
    checker.check(
        "Q12 = 2180460221945005 is the product of exactly the primes from 5 to 43",
        q12 == 2180460221945005
        and tuple(n for n in range(5, 44) if is_prime(n)) == Q12_PRIMES,
        f"Q12 = {q12}",
    )
    checker.check(
        "F1 and F2 partition the twelve owned primes",
        sorted(F1 + F2) == list(Q12_PRIMES) and not set(F1) & set(F2),
    )
    checker.check(
        "every tower frame L_u = 3^u Q12^2 is odd (u = 1..6 witnessed)",
        all((3**u * q12**2) % 2 == 1 for u in range(1, 7)),
    )

    # 2. the label identity at every owned prime and across a range
    checker.check(
        "label identity 1/(q-1) + 1/(q-1)^2 = q/(q-1)^2 at all owned primes and 2 <= q <= 200",
        all(
            Fraction(1, q - 1) + Fraction(1, (q - 1) ** 2) == label_mass(q)
            for q in (*Q12_PRIMES, *range(2, 201))
        ),
    )

    # 3. the F2 union, computed as a running product of the seven complements and checked against the recorded value (the fully resolved witness row)
    complements_f2 = [1 - label_mass(q) for q in F2]
    running = Fraction(1)
    for c in complements_f2:
        running *= c
    union_f2 = 1 - running
    checker.check(
        "F2 product union equals 18399161165360471/42568187904000000 exactly",
        union_f2 == RECORDED_UNION_F2 and product_union(F2) == RECORDED_UNION_F2,
        f"computed {union_f2}",
    )
    print("F2 complements 1 - q/(q-1)^2:", ", ".join(str(c) for c in complements_f2))
    print("F2 union:", union_f2)

    # 4. the F1 union and the ordering
    union_f1 = product_union(F1)
    checker.check(
        "F1 product union equals 793471671529/1835352981504 exactly",
        union_f1 == DERIVED_UNION_F1,
        f"computed {union_f1}",
    )
    checker.check("F2 union is the smaller of the two unions", union_f2 < union_f1)
    print("F1 union:", union_f1)

    # 5. the payment margins against the received tower-family demand
    margin_f2 = union_f2 - RECORDED_D0_TOWER
    margin_f1 = union_f1 - RECORDED_D0_TOWER
    checker.check(
        "F2 margin equals 79360168045282584896333/24058793327597715456000000 exactly",
        margin_f2 == RECORDED_MARGIN_F2,
        f"computed {margin_f2}",
    )
    checker.check(
        "both payment margins are positive",
        margin_f2 > 0 and margin_f1 > 0,
    )
    print("F1 margin:", margin_f1)
    print("F2 margin:", margin_f2)

    # 6. shape note on the received demand's denominator
    label_lattice = prod((q - 1) ** 2 for q in Q12_PRIMES)
    checker.check(
        "d0 * prod_{q | Q12} (q-1)^2 is an integer (denominator shape note)",
        (RECORDED_D0_TOWER * label_lattice).denominator == 1,
    )

    # 7. the arena frame and its parent
    arena_parent = 5**2 * 7**2 * prod(ARENA_PARENT_PRIMES[2:])
    checker.check(
        "arena frame 3^2 5^2 7^2 11 13 17 19 = 509233725 with parent 56581525 dividing it, quotient 3^2",
        3**2 * arena_parent == ARENA_L
        and arena_parent == 56581525
        and ARENA_L % arena_parent == 0
        and ARENA_L // arena_parent == 3**2,
        f"L = {ARENA_L}, parent = {arena_parent}",
    )

    # 8. the arena denominator shape and the trio
    arena_shape = 8 * prod(q - 1 for q in ARENA_PARENT_PRIMES)
    checker.check(
        "arena denominator 6635520 = 8 prod(q-1) over {5,7,11,13,17,19}",
        arena_shape == ARENA_DENOMINATOR == ARENA_D0.denominator,
        f"8 prod(q-1) = {arena_shape}",
    )
    checker.check(
        "arena trio is in lowest terms as written and lies on the lattice (1/6635520)Z",
        all(
            Fraction(num, den).denominator == den and ARENA_DENOMINATOR % den == 0
            for _, num, den in ARENA_TRIO
        ),
    )

    # 9. the poor-over-rich ordering of the two recorded demands
    checker.check(
        "arena demand 4731863/6635520 exceeds the tower-family demand",
        ARENA_D0 > RECORDED_D0_TOWER,
    )

    # 10. no named elementary relation connects the two recorded demands
    shifts = (
        ARENA_FINANCING_SLACK,
        ARENA_WASTE_SLACK,
        ARENA_FINANCING_SLACK + ARENA_WASTE_SLACK,
    )
    images = set()
    for x in (RECORDED_D0_TOWER, ARENA_D0):
        images.update(x + s for s in shifts)
        images.update(x - s for s in shifts)
        images.update((x / 2, x * 2, 1 - x))
    checker.check(
        "no named elementary relation (slacks, halving, doubling, complement) connects the two demands",
        ARENA_D0 not in images and RECORDED_D0_TOWER not in images,
    )

    # 11. negative controls over the label subsets of Q12
    sizes = (7,) if args.quick else range(len(Q12_PRIMES) + 1)
    subsets = [s for r in sizes for s in combinations(Q12_PRIMES, r)]
    expected_count = 792 if args.quick else 4096
    checker.check(
        f"subset sweep covers exactly {expected_count} label subsets",
        len(subsets) == expected_count,
        f"swept {len(subsets)}",
    )
    union_hits = [s for s in subsets if product_union(s) == RECORDED_UNION_F2]
    checker.check(
        f"F2 is the only one of the {len(subsets)} swept label subsets whose product union is the recorded F2 value",
        union_hits == [F2],
        f"hits {union_hits}",
    )
    d0_hits = []
    for s in subsets:
        two_level = complement_product(s, label_mass)
        one_level = complement_product(s, lambda q: Fraction(1, q - 1))
        candidates = (two_level, 1 - two_level, one_level, 1 - one_level)
        if RECORDED_D0_TOWER in candidates:
            d0_hits.append(s)
    checker.check(
        "no label subset's union, complement, or bare complement product reproduces the received d0",
        not d0_hits,
        f"hits {d0_hits}",
    )

    print(
        f"arena trio: d0 = {ARENA_D0}, financing slack = {ARENA_FINANCING_SLACK}, "
        f"waste slack = {ARENA_WASTE_SLACK}"
    )
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
