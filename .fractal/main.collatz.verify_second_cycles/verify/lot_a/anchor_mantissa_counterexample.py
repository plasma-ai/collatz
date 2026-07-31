#!/usr/bin/env python3
"""Exact refutation certificate for ALET Lemma 2's mantissa consequence.

The input is the valid one-hop anchor word ``d=(1,2), g=(1), N=1``.  The leg
fails (nonzero) if any certificate equality is lost, if the canonical endpoint
``a^a_1`` becomes odd, or if canonical seed 9 really has depth 2 at the claimed
second anchor.  Those are precisely the inputs/facts that would destroy the
counterexample.  It exits zero only after checking both:

1. canonical seed 9 realizes the stated finite parity prefix and the displayed
   endpoint identity but has actual depth 3 (so ``a^a_1=2`` is not an odd
   anchor mantissa and the stated tape time is not the block exit); and
2. the tuple is genuinely realizable as an anchor word, by the same cylinder's
   next representative ``m_0=13`` (integer seed 25), whose second anchor has
   exact depth 2 and odd mantissa 5.

All arithmetic is exact integer arithmetic; no author or first-verifier module
is imported.
"""

from __future__ import annotations


def shortcut(value: int) -> int:
    return (3 * value + 1) // 2 if value & 1 else value // 2


def orbit(seed: int, steps: int) -> list[int]:
    values = [seed]
    for _ in range(steps):
        values.append(shortcut(values[-1]))
    return values


def valuation_two(value: int) -> int:
    if value <= 0:
        raise AssertionError("valuation input must be positive")
    exponent = 0
    while value % 2 == 0:
        value //= 2
        exponent += 1
    return exponent


def require(name: str, condition: bool, detail: str) -> None:
    if not condition:
        print(f"COUNTEREXAMPLE_FAIL {name} :: {detail}")
        raise AssertionError(name)
    print(f"PASS {name} :: {detail}")


def main() -> int:
    depths = (1, 2)
    gaps = (1,)
    stage = 1
    conductor = 3 ** depths[0]
    modulus = 1 << (gaps[0] + depths[1])
    carry = (1 << gaps[0]) - 1
    canonical_m0 = (-carry * pow(conductor, -1, modulus)) % modulus
    canonical_m1 = (conductor * canonical_m0 + carry) // modulus
    canonical_seed = (1 << depths[0]) * canonical_m0 - 1
    canonical_orbit = orbit(canonical_seed, 5)

    require(
        "canonical_anchor_coordinates",
        (conductor, modulus, carry, canonical_m0, canonical_m1)
        == (3, 8, 1, 5, 2),
        f"P={conductor} Q={modulus} C={carry} rbar={canonical_m0} aa={canonical_m1}",
    )
    require(
        "canonical_parity_prefix",
        [value & 1 for value in canonical_orbit[:4]] == [1, 0, 1, 1],
        f"seed={canonical_seed} orbit={canonical_orbit} prefix=1011",
    )
    require(
        "displayed_endpoint_identity_survives",
        canonical_orbit[4] + 1 == 3 ** depths[1] * canonical_m1 == 18,
        f"x_4+1={canonical_orbit[4] + 1}=3^2*{canonical_m1}",
    )
    require(
        "mantissa_consequence_is_false",
        canonical_m1 % 2 == 0
        and valuation_two(canonical_orbit[2] + 1) == 3
        and canonical_orbit[4] % 2 == 1,
        "aa=2 is even; at time 2 depth is 3, and time 4 remains odd",
    )

    exact_m0 = canonical_m0 + modulus
    exact_seed = (1 << depths[0]) * exact_m0 - 1
    exact_orbit = orbit(exact_seed, 5)
    exact_m1 = (exact_orbit[2] + 1) // (1 << depths[1])
    require(
        "anchor_word_is_genuinely_realizable",
        exact_seed == 25
        and valuation_two(3 ** depths[0] * exact_m0 - 1) == gaps[0]
        and valuation_two(exact_orbit[2] + 1) == depths[1]
        and exact_m1 == 5
        and exact_m1 % 2 == 1,
        f"m0={exact_m0} seed={exact_seed} orbit={exact_orbit} m1={exact_m1}",
    )
    print(
        "LOT_A_REFUTATION_CERTIFICATE_PASS "
        "d=(1,2) g=(1) N=1 canonical_seed=9 aa=2 actual_depth=3 "
        "exact_anchor_seed=25 exact_mantissa=5"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssertionError:
        raise SystemExit(1)

