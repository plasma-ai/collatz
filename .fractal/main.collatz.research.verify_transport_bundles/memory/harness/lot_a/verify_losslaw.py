#!/usr/bin/env python3
"""Independent exact checks for the frozen LOSSLAW package.

This leg deliberately does not import corpus code.  Unlike the author's
modular-power, forward-offset census, it:

* enumerates the minimal-floor hypotheses directly over a universal box;
* constructs a guarded window at its right endpoint and walks offsets
  backwards by modular halving;
* checks the transport congruence without negative modular powers, by
  clearing every inverse; and
* uses ``Fraction`` for the normalized drift equality.

All verdict-bearing arithmetic is exact.  ``--inject-fault`` is the documented
failing input used to show that the leg is not a tautology.
"""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction
from math import gcd

SPINE = (
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
)


class Checks:
    def __init__(self) -> None:
        self.failures: list[str] = []

    def check(self, label: str, condition: bool, detail: str = "") -> None:
        status = "PASS" if condition else "FAIL"
        suffix = f" [{detail}]" if detail else ""
        print(f"{status} {label}{suffix}")
        if not condition:
            self.failures.append(label)


def signed_error(rung: tuple[int, int]) -> int:
    a, k = rung
    return (1 << a) - 3**k


def ceil_div(numerator: int, denominator: int) -> int:
    return -((-numerator) // denominator)


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    return old_r, old_s, old_t


def inverse(a: int, modulus: int) -> int:
    divisor, coefficient, _ = extended_gcd(a % modulus, modulus)
    if divisor != 1:
        raise ValueError(f"{a} has no inverse modulo {modulus}")
    return coefficient % modulus


def maximum_guarded_offset(d: int, beta: int) -> int:
    """Largest t >= 0 with 3^beta 2^t < d."""

    base = 3**beta
    if base >= d:
        raise ValueError("empty guarded window")
    return ((d - 1) // base).bit_length() - 1


def descending_window(
    previous: tuple[int, int],
    current: tuple[int, int],
    sigma: int,
    beta: int,
    maximum_offset: int,
) -> list[tuple[int, int, int]]:
    """Return (t,y_t,s_t), generating y values from right to left.

    The only modular inverse is found by extended Euclid.  No modular
    exponentiation is used.
    """

    dp = abs(signed_error(previous))
    d = abs(signed_error(current))
    coefficient = sigma * 3**beta * inverse(dp, d)
    y = (coefficient * (1 << maximum_offset)) % d
    if y == 0:
        raise AssertionError("canonical section unexpectedly hit zero")
    result: list[tuple[int, int, int]] = []
    for t in range(maximum_offset, -1, -1):
        u = 3**beta << t
        numerator = y * dp - sigma * u
        if numerator % d:
            raise AssertionError("transport numerator is not divisible")
        result.append((t, y, numerator // d))
        if t:
            # Since d is odd, this is the unique modular half in (0,d).
            y = y // 2 if y % 2 == 0 else (y + d) // 2
    result.reverse()
    return result


def verify_general_floor(checks: Checks) -> None:
    """Exhaust the theorem's complete hypothesis space for D<=60,z<=12."""

    antecedent_count = 0
    range_ok = True
    bound_ok = True
    first_range_failure = ""
    first_bound_failure = ""
    for d in range(2, 61):
        for z in range(2, 13):
            if gcd(z, d) != 1:
                continue
            for u in range(1, d):
                if u % z == 0:
                    continue
                for y in range(1, d):
                    for sigma in (1, -1):
                        if (y * z - sigma * u) % d:
                            continue
                        antecedent_count += 1
                        s = (y * z - sigma * u) // d
                        if not 1 <= s <= z - 1:
                            range_ok = False
                            if not first_range_failure:
                                first_range_failure = (
                                    f"D={d},z={z},u={u},y={y},"
                                    f"sigma={sigma},s={s}"
                                )
                        expected = (
                            Fraction(d + u, z)
                            if sigma == 1
                            else Fraction(d - u, z)
                        )
                        if not Fraction(y, 1) >= expected:
                            bound_ok = False
                            if not first_bound_failure:
                                first_bound_failure = (
                                    f"D={d},z={z},u={u},y={y},"
                                    f"sigma={sigma},bound={expected}"
                                )
    checks.check(
        "minimal-floor range on universal small box",
        range_ok,
        first_range_failure,
    )
    checks.check(
        "minimal-floor asymmetric y bound on universal small box",
        bound_ok,
        first_bound_failure,
    )
    checks.check(
        "universal small-box floor census nonempty",
        antecedent_count > 0,
        f"antecedent tuples={antecedent_count}",
    )


def verify_transport(checks: Checks) -> None:
    parameter_cells = 0
    offset_cells = 0
    bound_rows = 0
    congruence_ok = True
    range_ok = True
    drift_ok = True
    bounds_ok = True
    first_failure: dict[str, str] = {}
    for index in range(2, len(SPINE)):
        previous, current = SPINE[index - 1], SPINE[index]
        ap, kp = previous
        a, k = current
        ep = signed_error(previous)
        e = signed_error(current)
        dp, d = abs(ep), abs(e)
        step_a, step_k = a - ap, k - kp
        step_error = (1 << step_a) - 3**step_k
        epsilon = 1 if e > 0 else -1

        checks.check(
            "conductor step identity",
            e == (1 << step_a) * ep + 3**kp * step_error,
            f"{previous}->{current}",
        )
        checks.check(
            "rung coprimality",
            gcd(d, dp) == gcd(abs(step_error), dp) == 1
            and gcd(d, 6) == gcd(dp, 6) == 1,
            f"{previous}->{current}",
        )

        beta = 0
        while 3**beta < d:
            maximum_offset = maximum_guarded_offset(d, beta)
            for sigma in (1, -1):
                parameter_cells += 1
                rows = descending_window(
                    previous, current, sigma, beta, maximum_offset
                )
                ys: list[int] = []
                carries: list[int] = []
                for t, y, s in rows:
                    u = 3**beta << t
                    # Clear the inverse in clause 1:
                    # eps*3^Kp*e'*s == -sigma*3^beta*2^t (mod Dp).
                    residue_cleared = (
                        epsilon * 3**kp * step_error * s + sigma * u
                    )
                    detail = (
                        f"{previous}->{current},sigma={sigma},"
                        f"beta={beta},t={t},y={y},s={s}"
                    )
                    if residue_cleared % dp:
                        congruence_ok = False
                        first_failure.setdefault("congruence", detail)
                    if not 1 <= s <= dp - 1:
                        range_ok = False
                        first_failure.setdefault("range", detail)
                    if Fraction(y, d) != (
                        Fraction(s, dp) + sigma * Fraction(u, d * dp)
                    ):
                        drift_ok = False
                        first_failure.setdefault("drift", detail)
                    ys.append(y)
                    carries.append(s)
                    offset_cells += 1

                b = min(carries)
                if sigma == 1:
                    lower = ceil_div(d * b + 3**beta, dp)
                else:
                    lower = max(
                        1,
                        ceil_div(
                            d * b - (3**beta << maximum_offset),
                            dp,
                        ),
                    )
                if min(ys) < lower:
                    bounds_ok = False
                    first_failure.setdefault(
                        "bounds",
                        (
                            f"{previous}->{current},sigma={sigma},beta={beta},"
                            f"M={min(ys)},B={b},bound={lower}"
                        ),
                    )
                bound_rows += 1
            beta += 1

    checks.check(
        "clause 1 cleared transport congruence",
        congruence_ok,
        first_failure.get("congruence", ""),
    )
    checks.check(
        "clause 2 canonical range",
        range_ok,
        first_failure.get("range", ""),
    )
    checks.check(
        "clause 3 exact drift",
        drift_ok,
        first_failure.get("drift", ""),
    )
    checks.check(
        "clause 4 asymmetric window bounds",
        bounds_ok,
        first_failure.get("bounds", ""),
    )
    checks.check(
        "full guarded census size",
        (parameter_cells, offset_cells, bound_rows) == (456, 20544, 456),
        (
            f"parameter_cells={parameter_cells},"
            f"offset_cells={offset_cells},bound_rows={bound_rows}"
        ),
    )


def verify_reconciliation(checks: Checks) -> None:
    expected = (
        (+1, 0, 9, 1, -39, 1, -8, False),
        (+1, 0, 1, 3, 1, 1, 0, True),
        (-1, 0, 0, 5, 2, 2, 0, True),
    )
    previous, current = (5, 3), (8, 5)
    dp = abs(signed_error(previous))
    d = abs(signed_error(current))
    for sigma, beta, t, want_y, want_s, want_r, want_lam, guarded in expected:
        row = descending_window(previous, current, sigma, beta, t)[t]
        _, y, s = row
        r = s % dp
        lam = (s - r) // dp
        checks.check(
            "rung-transfer reconciliation witness",
            (y, s, r, lam, (3**beta << t) < d)
            == (want_y, want_s, want_r, want_lam, guarded),
            f"sigma={sigma},t={t},got={(y,s,r,lam)}",
        )


def verify_anti_telescope(checks: Checks) -> None:
    conductors = [abs(signed_error(rung)) for rung in SPINE]
    bit_lengths = [d.bit_length() for d in conductors]
    checks.check(
        "recorded conductor bit lengths",
        bit_lengths == [1, 3, 4, 13, 23, 41, 59, 76, 143],
        str(bit_lengths),
    )
    failures = []
    for index in range(2, len(conductors)):
        t = conductors[index].bit_length() - 1
        if (1 << t) < conductors[index - 1]:
            failures.append(index)
    checks.check(
        "natural window cannot make a second index-preserving step",
        failures == [],
        f"unexpected second-step indices={failures}",
    )
    checks.check(
        "anchor telescope iff T<=2",
        all((1 << t) < 5 for t in range(3))
        and all(not ((1 << t) < 5) for t in range(3, 16)),
    )


def verify_redundancy(checks: Checks) -> None:
    bad = []
    for ap in range(1, 18):
        for kp in range(1, 18):
            dp = abs((1 << ap) - 3**kp)
            if dp <= 1:
                continue
            for a in range(ap + 1, 22):
                for k in range(kp + 1, 22):
                    d = abs((1 << a) - 3**k)
                    if d <= 1 or gcd(d, dp) != 1:
                        continue
                    step_error = (1 << (a - ap)) - 3 ** (k - kp)
                    if gcd(abs(step_error), dp) != 1:
                        bad.append((ap, kp, a, k))
    checks.check(
        "redundancy implication bounded counterexample search",
        bad == [],
        f"counterexamples={bad[:3]}",
    )


def verify_bricks(checks: Checks, inject_fault: bool) -> None:
    previous, current = (19, 12), (27, 17)
    dp = abs(signed_error(previous))
    d = abs(signed_error(current))
    minus = descending_window(previous, current, -1, 0, 12)
    minimum_row = min(minus, key=lambda row: row[1])
    carry_minimum = min(row[2] for row in minus)
    checks.check(
        "scalar brick current minimum and transported carry",
        minimum_row == (4, 33363, 47) and carry_minimum == 47,
        f"minimum_row={minimum_row},B={carry_minimum}",
    )

    predecessor_minima = []
    for sigma in (1, -1):
        predecessor_rows = descending_window((8, 5), previous, sigma, 0, 12)
        predecessor_minima.append(min(row[1] for row in predecessor_rows))
    checks.check(
        "scalar brick ordinary predecessor minimum",
        min(predecessor_minima) == 549,
        f"sign minima={predecessor_minima}",
    )
    substitution = max(1, ceil_div(d * 549 - (1 << 12), dp))
    if inject_fault:
        substitution += 1
    checks.check(
        "scalar brick false substitution value",
        substitution == 389708 and substitution > 33363,
        f"substitution={substitution}",
    )
    checks.check(
        "scalar brick integer identity",
        33363 * 7153 + (1 << 4) == 47 * 5077565,
    )

    own_bound_rows = 0
    for index in range(2, len(SPINE)):
        p, c = SPINE[index - 1], SPINE[index]
        d_here = abs(signed_error(c))
        t_max = d_here.bit_length() - 1
        for sigma in (1, -1):
            rows = descending_window(p, c, sigma, 0, t_max)
            m = min(row[1] for row in rows)
            b = min(row[2] for row in rows)
            dp_here = abs(signed_error(p))
            lower = (
                ceil_div(d_here * b + 1, dp_here)
                if sigma == 1
                else max(1, ceil_div(d_here * b - (1 << t_max), dp_here))
            )
            checks.check(
                "lemma's own beta=0 bound",
                m >= lower,
                f"{p}->{c},sigma={sigma},M={m},B={b},bound={lower}",
            )
            own_bound_rows += 1
    checks.check("lemma own-bound row count", own_bound_rows == 14)

    # At beta=0 and the natural current window, even beta'=r=0 already
    # violates the next guard: 2^T > Dp.  Thus no representation satisfying
    # the page's stated predecessor guard can exist, independently of its
    # otherwise unstated membership convention.
    impossible = 0
    for index in range(2, len(SPINE)):
        dp_here = abs(signed_error(SPINE[index - 1]))
        d_here = abs(signed_error(SPINE[index]))
        t_max = d_here.bit_length() - 1
        if (1 << t_max) >= dp_here:
            impossible += 1
    checks.check(
        "anchored beta=0 predecessor guard impossible",
        impossible == 7,
        f"pairs={impossible}/7",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--inject-fault",
        action="store_true",
        help="perturb the scalar-brick certificate; expected exit is nonzero",
    )
    args = parser.parse_args()
    checks = Checks()
    verify_general_floor(checks)
    verify_transport(checks)
    verify_reconciliation(checks)
    verify_anti_telescope(checks)
    verify_redundancy(checks)
    verify_bricks(checks, args.inject_fault)
    print(
        "SUMMARY "
        f"failures={len(checks.failures)} "
        f"arithmetic=exact_integer_and_Fraction "
        f"generation=descending_modular_halving"
    )
    if checks.failures:
        print("FAILED LABELS:", "; ".join(checks.failures))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
