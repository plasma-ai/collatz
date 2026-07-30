#!/usr/bin/env python3
"""Independent exact-arithmetic attacks on the pinned PERTIF package.

Written from the pinned statement before reading its evidence code.  The
primary route generates the eventually-periodic word and advances the raw
cylinder carry modulo 2^M.  It is compared with a separately evaluated closed
rational formula.  Python integers and fractions.Fraction are the only
claim-bearing arithmetic.

The script also isolates the logical defect in the structured-weld consequence:
parts (1)--(3) prove eventual-periodicity => rationality, whereas the consequence
uses rationality => eventual-periodicity.  A two-valued logical model witnesses
that this converse does not follow.
"""

from __future__ import annotations

from fractions import Fraction


PIN = "89da162e0e860cd1f33198fa0d9eb0bb927b322a"
BITS = 512
MODULUS = 1 << BITS


def require(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)


def expect_failure(label: str, check) -> None:
    try:
        check()
    except AssertionError:
        print(f"PASS mutation rejected: {label}")
        return
    raise AssertionError(f"mutation was not rejected: {label}")


def mask_bits(mask: int, length: int) -> tuple[int, ...]:
    return tuple((mask >> i) & 1 for i in range(length))


def carry_and_ones(word: tuple[int, ...]) -> tuple[int, int]:
    carry = 0
    ones = 0
    for i, bit in enumerate(word):
        if bit:
            carry = 3 * carry + (1 << i)
            ones += 1
    return carry, ones


def eventually_periodic_bit(
    prefix: tuple[int, ...], period: tuple[int, ...], index: int
) -> int:
    if index < len(prefix):
        return prefix[index]
    return period[(index - len(prefix)) % len(period)]


def raw_residue(
    prefix: tuple[int, ...],
    period: tuple[int, ...],
    precision: int = BITS,
) -> int:
    """Advance the carry recurrence, reducing only modulo 2^precision."""
    modulus = 1 << precision
    carry = 0
    ones = 0
    for i in range(precision):
        bit = eventually_periodic_bit(prefix, period, i)
        if bit:
            carry = (3 * carry + (1 << i)) % modulus
            ones += 1
    return (-carry * pow(pow(3, ones, modulus), -1, modulus)) % modulus


def closed_formula(
    prefix: tuple[int, ...], period: tuple[int, ...]
) -> Fraction:
    c_l, o_l = carry_and_ones(prefix)
    c_p, k = carry_and_ones(period)
    p = len(period)
    conductor = 3**k - 2**p
    require(conductor > 0, "closed formula invoked only in DIV* regime")
    numerator = -((1 << len(prefix)) * c_p + conductor * c_l)
    denominator = conductor * 3**o_l
    return Fraction(numerator, denominator)


def rational_mod_2_power(value: Fraction, precision: int = BITS) -> int:
    modulus = 1 << precision
    require(value.denominator & 1 == 1, "2-adic denominator must be odd")
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def pure_period_div_star_values(
    period: tuple[int, ...], blocks: int
) -> list[Fraction]:
    """Return P_N(1+S_N)=(3^O_N+C_N)/2^N at block endpoints."""
    carry = 0
    ones = 0
    ans: list[Fraction] = []
    p = len(period)
    for i in range(blocks * p):
        bit = period[i % p]
        if bit:
            carry = 3 * carry + (1 << i)
            ones += 1
        if (i + 1) % p == 0:
            ans.append(Fraction(3**ones + carry, 1 << (i + 1)))
    return ans


def exhaustive_pure_periods() -> tuple[int, int]:
    """Check every period word through p=10 by two unrelated primitives."""
    checked = 0
    expanding = 0
    for p in range(1, 11):
        for mask in range(1 << p):
            period = mask_bits(mask, p)
            k = sum(period)
            expanding_here = 3**k > 2**p
            values = pure_period_div_star_values(period, 18)
            if expanding_here:
                expanding += 1
                value = closed_formula((), period)
                require(value < 0, "pure expanding formula is negative")
                require(raw_residue((), period, 256)
                        == rational_mod_2_power(value, 256),
                        "raw word route equals formula route")
                # At block endpoints A_{t+1}=q A_t+C_p/2^p, q>1.
                require(all(a < b for a, b in zip(values, values[1:])),
                        "expanding-side block endpoints strictly grow")
                residue = rational_mod_2_power(value, 256)
                require(residue >> 128 != 0,
                        "sample has a nonzero binary digit above bit 127")
            else:
                # Equality is impossible: odd 3^k cannot equal even 2^p.
                require(3**k < 2**p, "no equality boundary for p>=1")
                require(max(values) <= max(values[:4] + [Fraction(2**p, 1)]),
                        "contracting-side values remain bounded in sample")
            checked += 1
    print(
        f"PASS all {checked} pure period words through p=10 "
        f"({expanding} in the DIV* regime)"
    )
    return checked, expanding


def prefixed_cases() -> int:
    cases = 0
    period_bank: list[tuple[int, ...]] = []
    for p in range(1, 13):
        candidates = {
            (1 << p) - 1,
            (1 << p) - 2,
            sum(1 << i for i in range(p) if i % 2 == 0),
            sum(1 << i for i in range(p) if i % 3 != 0),
        }
        for mask in sorted(candidates):
            period = mask_bits(mask, p)
            if 3 ** sum(period) > 2**p:
                period_bank.append(period)
    for l in range(0, 11):
        prefix_masks = {
            0,
            (1 << l) - 1 if l else 0,
            sum(1 << i for i in range(l) if i % 2 == 0),
            (l * 37 + 11) % (1 << l) if l else 0,
        }
        for prefix_mask in sorted(prefix_masks):
            prefix = mask_bits(prefix_mask, l)
            for period in period_bank:
                value = closed_formula(prefix, period)
                require(value < 0, "prefixed expanding formula is negative")
                require(raw_residue(prefix, period)
                        == rational_mod_2_power(value),
                        "512-bit raw recurrence equals closed rational")
                cases += 1
    print(
        f"PASS {cases} prefixed expanding cases, including L=0 and "
        "periods through p=12, at 512 exact 2-adic bits"
    )
    return cases


def representation_invariance() -> None:
    """Repeating a period block gives the same closed rational."""
    samples = (
        ((1, 1), ()),
        ((1, 1, 0), (1, 0, 1)),
        ((1, 1, 1, 0), (0, 1)),
    )
    for period, prefix in samples:
        require(3 ** sum(period) > 2 ** len(period), "expanding sample")
        twice = period + period
        require(closed_formula(prefix, period) == closed_formula(prefix, twice),
                "formula invariant under nonminimal doubled period")
    print("PASS invariance under doubled, nonminimal period descriptions")


def logical_converse_gap() -> None:
    """Truth-table countermodel to the inference used by the consequence."""
    # E := the parity word is eventually periodic.
    # R := its 2-adic seed/tape is rational.
    # The proved direction is E -> R.  Take E=False, R=True.
    eventual = False
    rational = True
    proved_direction = (not eventual) or rational
    converse_needed = (not rational) or eventual
    require(proved_direction, "one-way theorem holds in logical model")
    require(not converse_needed, "converse fails in logical model")
    print(
        "COUNTERMODEL to the consequence inference: E=false, R=true "
        "satisfies eventual=>rational but falsifies rational=>eventual. "
        "Parts (1)-(3) therefore do not entail the claimed vocabulary "
        "disjointness."
    )


def exact_rational_tif_example() -> None:
    """Test the consequence sentence against a concrete expanding period."""
    period = (1, 1, 1, 0)
    value = closed_formula((), period)
    require(value == Fraction(-19, 11), "period 1110 has seed -19/11")
    require(3 ** sum(period) > 2 ** len(period), "period 1110 is DIV*")
    require(value < 0 and value.denominator % 2 == 1,
            "seed is a negative 2-adic rational")
    require(
        raw_residue((), period, 512) == rational_mod_2_power(value, 512),
        "period 1110 raw tape equals exact rational",
    )
    # By part (3), already being audited, this negative rational has
    # infinitely many nonzero binary digits.  Thus "TIF tape" and "exact
    # rational tape" are not disjoint as bare tape properties.
    print(
        "COUNTEREXAMPLE to the bare consequence sentence: periodic 1110 has "
        "DIV*, exact rational seed -19/11, and (by part (3)) infinitely many "
        "nonzero binary digits"
    )


def mutation_tests() -> None:
    prefix = (1, 0, 1)
    period = (1, 1)
    value = closed_formula(prefix, period)
    raw = raw_residue(prefix, period, 128)
    expect_failure(
        "closed-form sign reversed",
        lambda: require(raw == rational_mod_2_power(-value, 128),
                        "wrong sign formula"),
    )
    expect_failure(
        "closed-form numerator incremented",
        lambda: require(
            raw
            == rational_mod_2_power(
                Fraction(value.numerator + 1, value.denominator), 128
            ),
            "mutated numerator",
        ),
    )
    expect_failure(
        "DIV* inequality inverted on the all-ones period",
        lambda: require(3 ** sum(period) < 2 ** len(period),
                        "inverted regime criterion"),
    )


def main() -> None:
    print(f"PIN {PIN}")
    checked, expanding = exhaustive_pure_periods()
    cases = prefixed_cases()
    representation_invariance()
    logical_converse_gap()
    exact_rational_tif_example()
    mutation_tests()
    print(
        "LOT_B_RESULT: parts (1)-(3) reproduced on "
        f"{checked + cases} exact cases ({expanding} expanding pure periods); "
        "structured-numerator consequence refuted as an inference"
    )


if __name__ == "__main__":
    main()
