#!/usr/bin/env python3
"""Independent exact-arithmetic checks for the frozen STEPCL package.

No corpus code is imported.  The deliberately disjoint primitives are:

* target-directed Stern--Brocot ancestor reconstruction, rather than one
  forward path generated toward log_2(3);
* trial-division order certificates plus baby-step giant-step membership,
  rather than repeated enumeration of ``<2>``;
* divisor-first projection cases, rather than a conductor-first sweep; and
* Bezout-generated unimodular neighbours, rather than a coordinate-box scan.

Only integers are used.  ``--inject-fault`` changes one quoted quotient order
and must produce a named failure with a nonzero exit status.
"""

from __future__ import annotations

import argparse
import sys
from math import gcd, isqrt, lcm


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

C1 = (
    ((317, 200), ((2593, 8), (6791, 5))),
    ((3647, 2301), ((601, 3),)),
    ((6809, 4296), ((961, 6),)),
    ((13133, 8286), ((8719, 6),)),
    ((22619, 14271), ((43, 3), (5953, 3))),
    ((25781, 16266), ((5167, 6),)),
    ((125743, 79335), ((42937, 3),)),
)

PHASE_DATA = (
    # predecessor v, current, factorization of |E(v)|, phase, expected order
    ((5, 3), (8, 5), (5,), 3, 4),
    ((8, 5), (19, 12), (13,), 11, 12),
    ((19, 12), (27, 17), (23, 311), 1686, 1705),
    ((27, 17), (46, 29), (5, 71, 14303), 1001113, 1001140),
    ((46, 29), (65, 41), (39409, 44110909), 9365962583, 36215055468),
    (
        (65, 41),
        (84, 53),
        (19, 29, 17021, 44835377399),
        1507584097278761,
        3433941554912820,
    ),
    (
        (84, 53),
        (149, 94),
        (11, 467, 11979433, 657030219467),
        1146192361748037144726,
        1146192361748037144810,
    ),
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


def modexp(base: int, exponent: int, modulus: int) -> int:
    """Square-and-multiply, including negative exponents."""

    if exponent < 0:
        return modexp(inverse(base, modulus), -exponent, modulus)
    result = 1
    factor = base % modulus
    while exponent:
        if exponent & 1:
            result = result * factor % modulus
        factor = factor * factor % modulus
        exponent >>= 1
    return result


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


def inverse(value: int, modulus: int) -> int:
    divisor, coefficient, _ = extended_gcd(value % modulus, modulus)
    if divisor != 1:
        raise ValueError(f"{value} is not invertible modulo {modulus}")
    return coefficient % modulus


def factor_trial(value: int) -> dict[int, int]:
    """Complete trial factorization; inputs here are at most 657030219466."""

    if value < 1:
        raise ValueError("factorization expects a positive integer")
    factors: dict[int, int] = {}
    while value % 2 == 0:
        factors[2] = factors.get(2, 0) + 1
        value //= 2
    divisor = 3
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            value //= divisor
        divisor += 2
    if value > 1:
        factors[value] = factors.get(value, 0) + 1
    return factors


def is_prime_trial(value: int) -> bool:
    if value < 2:
        return False
    factors = factor_trial(value)
    return len(factors) == 1 and factors.get(value) == 1


def euler_phi(value: int) -> int:
    result = value
    for prime in factor_trial(value):
        result = result // prime * (prime - 1)
    return result


def multiplicative_order(base: int, modulus: int) -> int:
    if gcd(base, modulus) != 1:
        raise ValueError("multiplicative order requires a unit")
    order = euler_phi(modulus)
    for prime in factor_trial(order):
        while order % prime == 0 and modexp(base, order // prime, modulus) == 1:
            order //= prime
    return order


def bsgs_log(
    base: int, target: int, modulus: int, order: int
) -> int | None:
    """Find x in [0,order) with base^x=target, or return None."""

    width = isqrt(order) + 1
    baby: dict[int, int] = {}
    value = 1
    for exponent in range(width):
        baby.setdefault(value, exponent)
        value = value * base % modulus
    giant_factor = inverse(modexp(base, width, modulus), modulus)
    gamma = target % modulus
    for giant in range(width + 1):
        if gamma in baby:
            exponent = giant * width + baby[gamma]
            if exponent < order and modexp(base, exponent, modulus) == target % modulus:
                return exponent
        gamma = gamma * giant_factor % modulus
    return None


def quotient_order_three(modulus: int) -> tuple[int, int]:
    order_two = multiplicative_order(2, modulus)
    phi = euler_phi(modulus)
    value = 1
    for quotient_order in range(1, phi + 1):
        value = value * 3 % modulus
        if bsgs_log(2, value, modulus, order_two) is not None:
            return quotient_order, order_two
    raise AssertionError("finite quotient order was not found")


def signed_error(point: tuple[int, int]) -> int:
    a, k = point
    return (1 << a) - 3**k


def det(left: tuple[int, int], right: tuple[int, int]) -> int:
    return left[0] * right[1] - left[1] * right[0]


def add(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    return left[0] + right[0], left[1] + right[1]


def target_directed_sb_certificate(target: tuple[int, int]) -> tuple[bool, int]:
    """Certify that target occurs on the exact Stern--Brocot alpha path.

    The target, not alpha, selects the ancestor branch.  At every ancestor we
    then independently check that exact comparison of 2^A and 3^K selects the
    same branch.  This stops when the prescribed target is reached.
    """

    numerator, denominator = target
    lower = (1, 1)
    upper = (2, 1)
    limit = numerator + denominator + 4
    for depth in range(1, limit + 1):
        mediant = add(lower, upper)
        if mediant == target:
            return signed_error(mediant) != 0, depth
        target_side = numerator * mediant[1] - mediant[0] * denominator
        alpha_side = 3 ** mediant[1] - (1 << mediant[0])
        if target_side == 0 or alpha_side == 0 or (target_side > 0) != (alpha_side > 0):
            return False, depth
        if target_side > 0:
            lower = mediant
        else:
            upper = mediant
    return False, limit


def positive_bezout_neighbour(v: tuple[int, int]) -> tuple[int, int]:
    """Return positive r with det(v,r)=1, generated from Bezout."""

    a, k = v
    divisor, x, y = extended_gcd(a, k)
    if divisor != 1:
        raise ValueError("v is not primitive")
    r, s = -y, x  # a*s-k*r = 1
    while r <= 0 or s <= 0:
        r += a
        s += k
    return r, s


def check_recorded_steps(checks: Checks) -> None:
    identities = True
    riders = True
    eprimes: list[int] = []
    for previous, current in zip(SPINE, SPINE[1:]):
        a = current[0] - previous[0]
        c = current[1] - previous[1]
        eprime = (1 << a) - 3**c
        eprimes.append(eprime)
        ep = signed_error(previous)
        e = signed_error(current)
        identities &= e == (1 << a) * ep + 3 ** previous[1] * eprime
        riders &= (
            gcd(abs(e), abs(ep)) == 1
            and gcd(abs(e), 6) == 1
            and gcd(abs(eprime), abs(ep)) == 1
        )
    checks.check(
        "C step identity on all eight recorded steps",
        identities,
        f"e-primes={eprimes}",
    )
    checks.check("C recorded gcd riders", riders)


def check_fans_and_transport(checks: Checks) -> None:
    fan_failures: list[str] = []
    shift_failures: list[str] = []
    mode_counts = {"straight": 0, "turn": 0}
    shift_cells = 0

    for a in range(3, 18):
        for k in range(2, 12):
            v = (a, k)
            if gcd(a, k) != 1:
                continue
            modulus = abs(signed_error(v))
            if modulus <= 2 or gcd(modulus, 6) != 1:
                continue
            r = positive_bezout_neighbour(v)
            candidates: list[tuple[str, tuple[int, int], int]] = []
            for n in range(3):
                candidates.append(
                    ("straight", (r[0] + n * a, r[1] + n * k), n)
                )
            turn_n = max((r[0] // a) + 1, (r[1] // k) + 1)
            for n in range(turn_n, turn_n + 3):
                candidates.append(("turn", (n * a - r[0], n * k - r[1]), n))

            for mode, u, n in candidates:
                if min(u) <= 0:
                    continue
                er = signed_error(r)
                eu = signed_error(u)
                if gcd(er, modulus) != 1 or gcd(eu, modulus) != 1:
                    continue
                x = eu * inverse(er, modulus) % modulus
                if mode == "straight":
                    expected_x = modexp(2, n * a, modulus)
                else:
                    expected_x = (
                        -modexp(2, u[0], modulus) * modexp(3, -r[1], modulus)
                    ) % modulus
                if x != expected_x:
                    fan_failures.append(f"{v}/{r}/{u}/{mode}")
                mode_counts[mode] += 1

                current = add(v, u)
                epsilon = 1 if signed_error(current) > 0 else -1
                eta = 1 if er > 0 else -1
                dpp = abs(er)
                for sigma in (1, -1):
                    for beta in range(8):
                        g = (
                            -sigma
                            * epsilon
                            * modexp(3, beta - k, modulus)
                            * inverse(eu, modulus)
                        ) % modulus
                        if mode == "turn":
                            sign_factor = 1
                            beta_shift = r[1]
                            phase = -(a + u[0])
                        else:
                            sign_factor = -1
                            beta_shift = 0
                            phase = -(1 + n) * a
                        predicted = (
                            sign_factor
                            * sigma
                            * epsilon
                            * eta
                            * modexp(3, beta + beta_shift, modulus)
                            * modexp(2, phase, modulus)
                            * inverse(dpp, modulus)
                        ) % modulus
                        if g != predicted:
                            shift_failures.append(
                                f"{v}/{r}/{u}/{mode}/{sigma}/{beta}"
                            )
                        shift_cells += 1

    checks.check(
        "C fan closed forms on Bezout-generated fans",
        not fan_failures and min(mode_counts.values()) > 0,
        f"modes={mode_counts}, first={fan_failures[:1]}",
    )
    checks.check(
        "C BETA-CL witnesses are manifest in both determinant modes",
        not fan_failures and min(mode_counts.values()) > 0,
        "straight is a 2-power; turn is minus a 2,3-product",
    )
    checks.check(
        "C closed sign/beta/phase law on Bezout-generated fans",
        not shift_failures and shift_cells > 0,
        f"cells={shift_cells}, first={shift_failures[:1]}",
    )


def check_projection_divisor_first(checks: Checks) -> None:
    failures: list[tuple[int, int, int, int]] = []
    cases = 0
    for divisor in range(5, 181, 2):
        if gcd(divisor, 6) != 1:
            continue
        q_divisor, _ = quotient_order_three(divisor)
        for cofactor in range(1, 62, 2):
            conductor = divisor * cofactor
            if gcd(conductor, 6) != 1:
                continue
            q_conductor, _ = quotient_order_three(conductor)
            cases += 1
            if q_conductor % q_divisor:
                failures.append((divisor, conductor, q_divisor, q_conductor))
    checks.check(
        "C PROJ adversarial divisor-first box",
        not failures,
        f"cases={cases}, first={failures[:1]}",
    )


def check_c1_and_c2(checks: Checks, inject_fault: bool) -> None:
    failures: list[str] = []
    path_depths: list[tuple[tuple[int, int], int]] = []
    witness_count = 0
    for target_index, (target, witnesses) in enumerate(C1):
        on_path, depth = target_directed_sb_certificate(target)
        path_depths.append((target, depth))
        if not on_path:
            failures.append(f"path {target}")
        for witness_index, (modulus, quoted_q) in enumerate(witnesses):
            expected_q = quoted_q
            if inject_fault and target_index == 0 and witness_index == 0:
                expected_q = 7
            divides = (
                modexp(2, target[0], modulus)
                - modexp(3, target[1], modulus)
            ) % modulus == 0
            actual_q, _ = quotient_order_three(modulus)
            if not divides or actual_q != expected_q:
                failures.append(
                    f"{target}/m={modulus}: divides={divides}, "
                    f"q={actual_q}, expected={expected_q}"
                )
            witness_count += 1
    checks.check(
        "C seven target-directed Stern--Brocot certificates",
        all(target_directed_sb_certificate(target)[0] for target, _ in C1),
        f"depths={path_depths}",
    )
    checks.check(
        "C all nine quoted local q witnesses",
        not failures,
        f"witnesses={witness_count}, first={failures[:1]}",
    )

    r = (233, 147)
    v = (317, 200)
    u = (84, 53)
    conductor = abs(signed_error(v))
    x = signed_error(u) * inverse(signed_error(r), conductor) % conductor
    turn_ok = (
        abs(det(v, r)) == 1
        and det(v, r) == -det(v, u)
        and add(r, u) == v
        and gcd(signed_error(r), conductor) == 1
        and x
        == (
            -modexp(2, u[0], conductor) * modexp(3, -r[1], conductor)
        )
        % conductor
    )
    local = []
    for modulus in (2593, 6791):
        order_two = multiplicative_order(2, modulus)
        local.append(
            conductor % modulus == 0
            and bsgs_log(2, x, modulus, order_two) is None
            and bsgs_log(2, -x, modulus, order_two) is None
        )
    checks.check(
        "C explicit deep turn and x outside both signed local subgroups",
        turn_ok and all(local) and x % 2593 == 886,
        f"x mod 2593={x % 2593}, local={local}",
    )


def check_periods_and_phases(checks: Checks) -> None:
    order_failures: list[str] = []
    phase_failures: list[str] = []
    certified: list[tuple[int, int, int]] = []
    for index, (previous, current, factors, phase, expected_order) in enumerate(
        PHASE_DATA, start=1
    ):
        conductor = abs(signed_error(previous))
        if conductor != product(factors) or not all(is_prime_trial(p) for p in factors):
            order_failures.append(f"factorization D={conductor}")
            continue
        local_orders = [multiplicative_order(2, prime) for prime in factors]
        order = 1
        for local_order in local_orders:
            order = lcm(order, local_order)
        if order != expected_order or modexp(2, order, conductor) != 1:
            order_failures.append(
                f"D={conductor}: order={order}, expected={expected_order}"
            )
        for prime in factor_trial(order):
            if modexp(2, order // prime, conductor) == 1:
                order_failures.append(f"D={conductor}: nonminimal at {prime}")

        rpp = SPINE[index - 1]
        a = current[0] - previous[0]
        c = current[1] - previous[1]
        eprime = (1 << a) - 3**c
        epsilon = 1 if signed_error(current) > 0 else -1
        g = (
            -epsilon
            * modexp(3, -previous[1], conductor)
            * inverse(eprime, conductor)
        ) % conductor
        basis = (
            modexp(2, phase, conductor)
            * inverse(abs(signed_error(rpp)), conductor)
        ) % conductor
        if not (0 <= phase < order and (g == basis or g == (-basis) % conductor)):
            phase_failures.append(
                f"D={conductor}: phase={phase}, order={order}, g={g}, basis={basis}"
            )
        certified.append((conductor, phase, order))

    checks.check(
        "C seven exact multiplicative-order certificates",
        not order_failures,
        f"first={order_failures[:1]}",
    )
    checks.check(
        "C seven beta-zero phases are canonical modulo exact periods",
        not phase_failures,
        f"certified={certified}, first={phase_failures[:1]}",
    )


def product(values: tuple[int, ...]) -> int:
    result = 1
    for value in values:
        result *= value
    return result


def check_legacy_certificates(checks: Checks) -> None:
    r = (46, 29)
    v = (65, 41)
    u = (19, 12)
    conductor = abs(signed_error(v))
    x = signed_error(u) * inverse(signed_error(r), conductor) % conductor
    prime = 44835377399
    prime_order = multiplicative_order(2, prime)
    checks.check(
        "C strict-failure and signed-closure legacy certificate",
        conductor == 420491770248316829
        and x == 374237426643346734
        and conductor % prime == 0
        and is_prime_trial(prime)
        and prime_order == 22417688699
        and modexp(x, prime_order, prime) == prime - 1
        and modexp(2, 1926357457633994, conductor) == (-x) % conductor,
        f"x={x}, ord_P(2)={prime_order}",
    )

    factors = (11, 467, 11979433, 657030219467)
    d84 = abs(signed_error((84, 53)))
    phi = product(tuple(prime - 1 for prime in factors))
    order = PHASE_DATA[-1][-1]
    checks.check(
        "C 3-index I=32 at (84,53)",
        d84 == product(factors) and phi == 32 * order and gcd(53, 32) == 1,
        f"phi={phi}, order={order}",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--inject-fault",
        action="store_true",
        help="replace the quoted q_2593=8 by 7; must make the harness fail",
    )
    args = parser.parse_args()
    checks = Checks()

    check_recorded_steps(checks)
    check_fans_and_transport(checks)
    check_projection_divisor_first(checks)
    check_c1_and_c2(checks, args.inject_fault)
    check_periods_and_phases(checks)
    check_legacy_certificates(checks)

    if checks.failures:
        print(f"\nSTEPCL INDEPENDENT CHECKS FAILED: {len(checks.failures)}")
        for failure in checks.failures:
            print(f" - {failure}")
        return 1
    print("\nSTEPCL INDEPENDENT CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
