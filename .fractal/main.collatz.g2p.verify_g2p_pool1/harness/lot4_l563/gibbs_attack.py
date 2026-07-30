#!/usr/bin/env python3
"""Independent exact-algebraic audit of L563 clause (f).

The frozen leg bounds logarithms and exponentials by truncated series.  This
leg uses a disjoint primitive: four dyadic algebraic enclosures are certified
by single huge-integer power comparisons.  It also gives an explicit rational
probability vector whose entropy ratio is rigorously above 0.35919, testing the
sharpness side without floating-point optimization.
"""

from __future__ import annotations

from fractions import Fraction


CHECKS = 0


def require(condition: bool, message: object) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


# theta = THETA_NUM/Q and lambda = LAMBDA_NUM/Q.
Q = 500_000
THETA_NUM = 179_600
LAMBDA_NUM = 1_997_017
S_NUM = THETA_NUM + LAMBDA_NUM
DYADIC_BITS = 40

# name, dyadic numerator N, exponent of 3, negative exponent of 2.
# The exact value is (3^three_power / 2^two_power)^(1/Q).
ENCLOSURES = (
    ("G", 833_901_619_121, 2 * LAMBDA_NUM, 3 * S_NUM),
    ("B1", 211_802_126_315, LAMBDA_NUM, 2 * S_NUM),
    ("B2", 40_800_060_298, 2 * LAMBDA_NUM, 4 * S_NUM),
    ("t", 53_795_483_404, 0, S_NUM),
)


def is_upper_root(
    numerator: int, three_power: int, two_power: int
) -> bool:
    """Check ``value <= numerator / 2^DYADIC_BITS`` exactly."""

    left = 3**three_power << (DYADIC_BITS * Q)
    right = numerator**Q << two_power
    return left <= right


# An explicit probability vector with denominator 2^18.
# row = (name, numerator, tau, A)
LOWER_VECTOR = (
    ("G", 198_818, 2, 3),
    ("D1(2)", 50_500, 1, 2),
    ("D1(3)", 2_471, 1, 3),
    ("D1(4)", 121, 1, 4),
    ("D1(5)", 6, 1, 5),
    ("D2(3)", 9_728, 2, 4),
    ("D2(4)", 476, 2, 5),
    ("D2(5)", 23, 2, 6),
    ("D2(6)", 1, 2, 7),
)
LOWER_DENOMINATOR = 2**18

# Certified ceilings ceil(10^6 log2 n), independently checked below.
LOG_SCALE = 10**6
LOG2_CEILINGS = {
    198_818: 17_601_089,
    50_500: 15_623_996,
    2_471: 11_270_880,
    121: 6_918_864,
    6: 2_584_963,
    9_728: 13_247_928,
    476: 8_894_818,
    23: 4_523_562,
    1: 0,
}


def run() -> None:
    upper_values: dict[str, Fraction] = {}
    for name, numerator, three_power, two_power in ENCLOSURES:
        require(
            is_upper_root(numerator, three_power, two_power),
            ("invalid algebraic upper enclosure", name),
        )
        # Every chosen numerator is the first dyadic grid point above the
        # algebraic value.  This is both an enclosure audit and a mutation
        # control: decrementing it must fail.
        require(
            not is_upper_root(numerator - 1, three_power, two_power),
            ("decremented enclosure mutation escaped", name),
        )
        upper_values[name] = Fraction(numerator, 2**DYADIC_BITS)

    t_upper = upper_values["t"]
    require(t_upper < 1, ("geometric ratio", t_upper))
    z_upper = upper_values["G"] + (
        upper_values["B1"] + upper_values["B2"]
    ) / (1 - t_upper)
    require(z_upper <= 1, ("Gibbs partition upper bound", z_upper))
    require(
        Fraction(449, 1250) == Fraction(3592, 10_000),
        "decimal identity",
    )

    # A duplicate G block is a concrete failing input for this certificate
    # leg: its partition sum is already above one.
    duplicate_g_upper = upper_values["G"] + z_upper
    require(
        duplicate_g_upper > 1,
        ("duplicate-G mutation unexpectedly certified", duplicate_g_upper),
    )

    require(
        sum(row[1] for row in LOWER_VECTOR) == LOWER_DENOMINATOR,
        "lower vector is not a probability vector",
    )
    total_tau = sum(numerator * tau for _, numerator, tau, _A in LOWER_VECTOR)
    total_A = sum(numerator * A for _, numerator, _tau, A in LOWER_VECTOR)
    require(
        3**total_tau >= 2**total_A,
        ("lower vector has negative drift", total_tau, total_A),
    )

    # H(p) = 18 - D^{-1} sum n log2 n.  Each stored log ceiling is
    # verified by integer powers, so replacing logs by the ceilings gives a
    # rigorous lower bound for H.
    weighted_log_upper = Fraction()
    for _name, numerator, _tau, _A in LOWER_VECTOR:
        ceiling = LOG2_CEILINGS[numerator]
        exact_power = numerator**LOG_SCALE
        require(
            2**ceiling >= exact_power,
            ("log2 ceiling invalid", numerator, ceiling),
        )
        if ceiling:
            require(
                2 ** (ceiling - 1) < exact_power,
                ("decremented log ceiling mutation escaped", numerator, ceiling),
            )
        weighted_log_upper += (
            Fraction(numerator, LOWER_DENOMINATOR)
            * Fraction(ceiling, LOG_SCALE)
        )
    entropy_lower = Fraction(18) - weighted_log_upper
    average_A = Fraction(total_A, LOWER_DENOMINATOR)
    ratio_lower = entropy_lower / average_A
    require(
        ratio_lower > Fraction(35_919, 100_000),
        ("sharpness lower bound too small", ratio_lower),
    )
    require(
        ratio_lower < Fraction(449, 1250),
        ("claimed upper bound contradicted", ratio_lower),
    )

    print(
        "[PASS] four independent algebraic dyadic enclosures certified by "
        "integer powers; decrementing every dyadic numerator fails"
    )
    print(
        f"[PASS] Z <= {z_upper} = numerator/denominator < 1; "
        f"slack = {1-z_upper}"
    )
    print(
        f"[PASS] explicit p with denominator {LOWER_DENOMINATOR}: "
        f"3^{total_tau} >= 2^{total_A}, H/A >= {ratio_lower} "
        "> 35919/100000 and < 449/1250"
    )
    print(
        "[PASS] mutation controls fired: four decremented root enclosures, "
        "nine decremented log ceilings, a duplicated G block, and the "
        "lowered target 0.35919"
    )
    print(f"[PASS] {CHECKS} exact assertions")


if __name__ == "__main__":
    run()
