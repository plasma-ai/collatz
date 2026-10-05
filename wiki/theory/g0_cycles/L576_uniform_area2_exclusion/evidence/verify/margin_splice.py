"""Exact arithmetic audit of L576's SZ constants and splice thresholds."""

from __future__ import annotations

import argparse
from fractions import Fraction


CF = (1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55)


def convergent_denominators() -> list[int]:
    qm2, qm1 = 1, 0
    out = []
    for a in CF:
        q = a * qm1 + qm2
        out.append(q)
        qm2, qm1 = qm1, q
    return out


def first_power_at_least(base: int, target: int) -> int:
    exponent, value = 0, 1
    while value < target:
        value *= base
        exponent += 1
    return exponent


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--control", choices=("weaken-49",))
    args = parser.parse_args()
    c49 = 40 if args.control == "weaken-49" else 49
    failures = 0

    def check(name: str, condition: bool, witness: str) -> None:
        nonlocal failures
        failures += not condition
        print(f"CHECK {name}={condition} witness={witness}")

    # Each comparison is the exact integer form of its logarithmic row.
    check(
        "K1",
        40**15 * 2**4 < c49**15,
        f"40^15*2^4 < {c49}^15",
    )
    check(
        "K2_left_and_K3_left",
        40**1500 * 2**275 < 3**5211,
        "40^1500*2^275 < 3^5211",
    )
    check("K2_right", 3**1737 < c49**500, f"3^1737 < {c49}^500")
    check("K3_right", 3**1237 < 16**500, "3^1237 < 16^500")
    check("K4", 40 < c49, f"40 < {c49}")
    check(
        "R_at_qprime_41",
        4**60 * 2**197 < 205**60,
        "4^60*2^197 < (5*41)^60",
    )

    # Compare all four positive first-monomial slacks after raising each
    # multiplicative ratio to the common 60th power.
    ratios = {
        "K1": Fraction(c49**60, 40**60 * 2**16),
        "K2": Fraction(c49**60, 40**60 * 2**11),
        "K3": Fraction(6**60, 5**60 * 2**11),
        "K4": Fraction(c49**60, 40**60),
    }
    binding = min(ratios, key=ratios.__getitem__)
    check(
        "all_margins_positive",
        all(ratio > 1 for ratio in ratios.values()),
        "common-power ratios all exceed 1",
    )
    check(
        "K1_is_unique_binding_margin",
        binding == "K1"
        and ratios["K1"] < ratios["K2"]
        and ratios["K1"] < ratios["K3"]
        and ratios["K1"] < ratios["K4"],
        f"binding={binding}",
    )
    print(
        "MARGIN_ORDER="
        + "<".join(sorted(ratios, key=ratios.__getitem__))
        + " (exact 60th-power comparison)"
    )

    # Cover interlocks, exactly as integer comparisons.
    check("Dprime_interlock_2C", c49**2 < 3**11, f"{c49}^2 < 3^11")
    check("Dprime_interlock_3C", c49**3 < 3**11, f"{c49}^3 < 3^11")
    check(
        "Ddoubleprime_interlock",
        c49**2 * 16 < 3**12,
        f"{c49}^2*16 < 3^12",
    )

    q = convergent_denominators()
    print("SZ_THRESHOLD_BOUNDARIES=")
    for j in range(4, 14):
        qnext = q[j + 1]
        k49 = first_power_at_least(3, c49 * qnext)
        k16 = first_power_at_least(3, 16 * qnext)
        boundary49 = 3**k49 >= c49 * qnext and (
            k49 == 0 or 3 ** (k49 - 1) < c49 * qnext
        )
        boundary16 = 3**k16 >= 16 * qnext and (
            k16 == 0 or 3 ** (k16 - 1) < 16 * qnext
        )
        check(
            f"j{j}_threshold_boundaries",
            boundary49 and boundary16,
            f"qnext={qnext}, min_x49={k49}, min_x16={k16}",
        )

    # The two-application L328 constant is 76.791, not 76.79.  The final
    # integer ceiling 8057 nevertheless remains safe with the exact value.
    a = Fraction(133, 10)
    b = Fraction(537, 100)
    a2 = a * a
    b2 = b * (1 + a)
    display_b2 = Fraction(7679, 100)
    check("L328_A2_exact", a2 == Fraction(17689, 100), f"A2={a2}")
    check("L328_B2_exact", b2 == Fraction(76791, 1000), f"B2={b2}")
    print(
        f"FINDING branch_display_B2={display_b2} exact_B2={b2} "
        f"under_by={b2 - display_b2}"
    )
    l14 = Fraction(14724, 1000)
    check(
        "j15_final_ceiling_survives_exact_B2",
        3 * (a2 * l14 + b2) + 12 < 8057,
        f"exact_rhs={3 * (a2 * l14 + b2) + 12} < 8057",
    )

    # This is a non-load-bearing false approximation in the author's source
    # comment; decisions above use the exact c49 predicates.
    false_comment = 49**1000 < 3**3543
    print(
        "FINDING evidence_comment_49_ge_3pow3.543_is_false="
        f"{false_comment} (exact witness 49^1000 < 3^3543)"
    )

    verdict = failures == 0
    print(f"FAILURES={failures}")
    print(f"VERDICT={'PASS' if verdict else 'FAIL'}")
    return 0 if verdict else 1


if __name__ == "__main__":
    raise SystemExit(main())
