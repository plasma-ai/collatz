"""Independent exact audit of L576's coverage splice and a_j=1 interlocks."""

from __future__ import annotations

import argparse
from fractions import Fraction


CF = (1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55)


def convergents() -> tuple[list[int], list[int]]:
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    ps, qs = [], []
    for digit in CF:
        p, q = digit * pm1 + pm2, digit * qm1 + qm2
        ps.append(p)
        qs.append(q)
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    return ps, qs


def ceil_log3_integer(target: int) -> int:
    exponent, value = 0, 1
    while value < target:
        exponent += 1
        value *= 3
    return exponent


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--control", choices=("exponent-133",))
    args = parser.parse_args()
    failures = 0

    def check(name: str, condition: bool, detail: str) -> None:
        nonlocal failures
        failures += not condition
        print(f"CHECK {name}={condition} {detail}")

    ps, qs = convergents()
    check(
        "known_denominators",
        (qs[13], qs[14]) == (190537, 10590737),
        f"q13={qs[13]} q14={qs[14]}",
    )

    condition_rows = {}
    for j in range(4, 14):
        qnext = qs[j + 1]
        if CF[j] >= 2:
            margin, constant = qs[j] - 2 * qs[j - 1], 11
            label = "Cond2"
        else:
            margin, constant = qs[j - 1] - qs[j - 2], 12
            label = "Cond2pp"
        holds = margin >= constant and 3 ** (margin - constant) >= qnext**3
        condition_rows[j] = holds
        expected = j >= 6
        check(
            f"j{j}_{label}",
            holds == expected,
            f"margin={margin} qnext={qnext} holds={holds} expected={expected}",
        )

    a = Fraction(133, 1) if args.control == "exponent-133" else Fraction(133, 10)
    b = Fraction(537, 100)
    l14 = Fraction(14724, 1000)
    check(
        "log3_360_ceiling",
        360**100 < 3**537,
        "360^100 < 3^537 (so log3(360) < 5.37)",
    )
    check(
        "log3_q14_ceiling",
        qs[14] ** 250 < 3**3681,
        "q14^250 < 3^3681 (so log3(q14) < 14.724)",
    )

    def iterate(k: int) -> tuple[Fraction, Fraction]:
        aa, bb = Fraction(1), Fraction(0)
        for _ in range(k):
            aa, bb = a * aa, a * bb + b
        return aa, bb

    def branch_holds(k: int, constant: int, lhs: int) -> bool:
        aa, bb = iterate(k)
        return Fraction(lhs - constant, 3) >= aa * l14 + bb

    check(
        "j14_branch",
        branch_holds(1, 11, qs[14] - 2 * qs[13]),
        f"lhs={qs[14] - 2 * qs[13]}",
    )
    check("j15_all_branches", branch_holds(2, 12, qs[13]), f"lhs={qs[13]}")
    check("j16_all_branches", branch_holds(3, 12, qs[13]), f"lhs={qs[13]}")

    a4, b4 = iterate(4)
    check("tail_A_ceiling", 3 * a4 < 93871, f"3A4={3*a4}")
    check("tail_B_ceiling", 3 * b4 + 12 < 40994, f"3B4+12={3*b4+12}")
    tail_base = qs[14] >= 93871 * (l14 + 1) + 40994
    tail_step = 2 * qs[14] >= 93871
    check("tail_base", tail_base, f"q14={qs[14]}")
    check("tail_step", tail_step, f"2q14={2*qs[14]}")

    # The four regions are adjacent: direct base 3..5, exact condition table
    # 6..13, branch closure 14..16, and the monotone tail from 17.
    splice = (
        not condition_rows[4]
        and not condition_rows[5]
        and all(condition_rows[j] for j in range(6, 14))
        and tail_base
        and tail_step
    )
    check(
        "coverage_splice_no_gap",
        splice,
        "base=[3,5], cond=[6,13], branch=[14,16], tail=[17,infinity)",
    )

    # Integer-threshold form of the two a_j=1 cover interlocks.  If H2''
    # and T2''-beta fail, g starts at q'-k49+1; if H2'' and
    # T2''-alpha fail, g starts at q'-k49-k16+2.
    for j in (6, 12, 13):
        qnext = qs[j + 1]
        k49 = ceil_log3_integer(49 * qnext)
        k16 = ceil_log3_integer(16 * qnext)
        separation = qs[j - 1] - qs[j - 2]
        beta_to_x = separation + 1 >= 2 * k49
        alpha_to_x = separation + 2 >= 2 * k49 + k16
        check(
            f"j{j}_X2pp_beta_interlock",
            beta_to_x,
            f"q'-q''={separation}, k49={k49}",
        )
        check(
            f"j{j}_X2pp_alpha_interlock",
            alpha_to_x,
            f"q'-q''={separation}, k49={k49}, k16={k16}",
        )

        # Directly test the three fourfold top-pair bounds at every known
        # a_j=1 level in the finite table.
        p, q = ps[j], qs[j]
        p2, q2 = ps[j - 2], qs[j - 2]
        conductor = abs((1 << p) - 3**q)
        d2 = abs((1 << p2) - 3**q2)
        top = (24 * 3**q2, 24 * d2, 32 * d2)
        check(
            f"j{j}_top_pair_actual_bounds",
            all(value < conductor for value in top),
            f"bitlengths={[value.bit_length() for value in top]} < Dbits={conductor.bit_length()}",
        )

    # Universal integer witnesses obtained from Cond2'' and q''>=1.
    check("top_pair_first_universal", 3**13 > 80, "3^13 > 80")
    check("top_pair_Dpp_universal", 3**14 > 256, "3^14 > 256")
    check("interlock_constant", 49**2 * 16 < 3**12, "49^2*16 < 3^12")

    verdict = failures == 0
    print(f"FAILURES={failures}")
    print(f"VERDICT={'PASS' if verdict else 'FAIL'}")
    return 0 if verdict else 1


if __name__ == "__main__":
    raise SystemExit(main())
