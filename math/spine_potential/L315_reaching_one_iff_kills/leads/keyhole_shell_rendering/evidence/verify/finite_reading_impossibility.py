#!/usr/bin/env python3
"""Adversarial finite-family witness generator for D5 (exact arithmetic)."""

from __future__ import annotations

from fractions import Fraction


FAMILIES = (
    ((4, 3),),
    ((4, 3), (5, 1), (5, 3)),
    ((3, 1), (4, 3), (5, 3), (8, 5)),
    ((4, 3), (5, 1), (8, 1), (19, 1), (5, 3), (8, 5), (19, 12)),
)


def word_seed1(n: int) -> tuple[int, ...]:
    return tuple((1, 0)[k % 2] for k in range(n))


def carry_ones(bits: tuple[int, ...]) -> tuple[int, int]:
    c = 0
    o = 0
    for k, b in enumerate(bits):
        c = (3 if b else 1) * c + b * (1 << k)
        o += b
    return c, o


def eventually_one_seed(prefix: tuple[int, ...]) -> Fraction:
    c, o = carry_ones(prefix)
    return Fraction(-((1 << len(prefix)) + c), 3**o)


def mod2(v: Fraction, a: int) -> int:
    m = 1 << a
    return (v.numerator * pow(v.denominator, -1, m)) % m


def full_reading(v: Fraction, a: int, k: int) -> tuple[int, int, int]:
    m = 1 << a
    d = abs(m - 3**k)
    r = mod2(v, a)
    xhat = (d * r) % m
    return r, xhat, xhat % d


def main() -> int:
    rows = []
    for family in FAMILIES:
        a = max(r[0] for r in family)
        prefix = word_seed1(a)
        u = Fraction(1)
        v = eventually_one_seed(prefix)
        assert mod2(v, a) == 1
        readings_u = tuple(full_reading(u, *r) for r in family)
        readings_v = tuple(full_reading(v, *r) for r in family)
        assert readings_u == readings_v
        # Direct periodic facts: u has period 10 (bounded G=1,2 and recurring
        # pd depth 1); v has an all-one tail (M=3/2 and top depth).
        predicate_split = {
            "u_seed1": {"H1": False, "DIV*": False},
            "v_eventually_one": {"H1": True, "DIV*": True},
        }
        rows.append({"family": family, "height_bound": a, "v": str(v),
                     "shared_residue": mod2(v, a),
                     "predicate_split": predicate_split})
    print("PASS arbitrary_finite_family_witnesses", rows)

    # Negative control: append a rung above the advertised bound.  The same
    # witness need not agree there; this is why A must bound the whole family.
    a = 8
    v = eventually_one_seed(word_seed1(a))
    # The two words also happen to share bit 8; their first differing bit is 9,
    # so height 10 (not merely height 9) is the concrete detecting input.
    assert full_reading(Fraction(1), 10, 1) != full_reading(v, 10, 1)
    print("NEGATIVE_CONTROL PASS rung_above_bound_detects_prefix_extension", (10, 1))
    print("PASS finite-reading impossibility harness")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
