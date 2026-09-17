#!/usr/bin/env python3
"""Independent cyclic-coordinate certificates for STEPCL's C1/C2 claims.

This second-cycle leg deliberately avoids both prior routes.  The frozen author
driver advances powers until they enter ``<2>``.  The first-cycle verifier used
breadth-first subgroup closure and cardinality ratios.  Here each witness
modulus is put in a cyclic primitive-root coordinate, discrete logarithms are
computed by baby-step/giant-step, and quotient orders and signed membership are
then linear congruences in the exponent coordinate.

All arithmetic is exact Python integer arithmetic.  No random choices, floats,
or third-party packages are used.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import gcd, isqrt, lcm


C1 = (
    ((317, 200), ((2593, 8), (6791, 5))),
    ((3647, 2301), ((601, 3),)),
    ((6809, 4296), ((961, 6),)),
    ((13133, 8286), ((8719, 6),)),
    ((22619, 14271), ((43, 3), (5953, 3))),
    ((25781, 16266), ((5167, 6),)),
    ((125743, 79335), ((42937, 3),)),
)


def spf_sieve(limit: int) -> list[int]:
    """Bulk smallest-prime-factor sieve, not per-value trial division."""

    spf = list(range(limit + 1))
    if limit >= 1:
        spf[1] = 1
    for p in range(2, isqrt(limit) + 1):
        if spf[p] != p:
            continue
        for n in range(p * p, limit + 1, p):
            if spf[n] == n:
                spf[n] = p
    return spf


MAX_MODULUS = max(m for _, witnesses in C1 for m, _ in witnesses)
SPF = spf_sieve(MAX_MODULUS)


def factor(value: int) -> dict[int, int]:
    if not 1 <= value <= MAX_MODULUS:
        raise ValueError(f"factor input outside certified sieve: {value}")
    out: dict[int, int] = {}
    while value > 1:
        p = SPF[value]
        out[p] = out.get(p, 0) + 1
        value //= p
    return out


def phi_prime_power(modulus: int) -> int:
    f = factor(modulus)
    if len(f) != 1:
        raise ArithmeticError(f"witness modulus is not a prime power: {modulus}")
    p, exponent = next(iter(f.items()))
    return (p - 1) * p ** (exponent - 1)


def primitive_root(modulus: int, order: int) -> int:
    prime_divisors = factor(order)
    for candidate in range(2, modulus):
        if gcd(candidate, modulus) != 1:
            continue
        if pow(candidate, order, modulus) != 1:
            continue
        if all(pow(candidate, order // q, modulus) != 1 for q in prime_divisors):
            return candidate
    raise ArithmeticError(f"no primitive root found modulo {modulus}")


def bsgs(base: int, target: int, modulus: int, order: int) -> int:
    """Return the unique exponent in [0, order) for a generator base."""

    width = isqrt(order) + (isqrt(order) ** 2 < order)
    babies: dict[int, int] = {}
    value = 1
    for j in range(width):
        babies.setdefault(value, j)
        value = value * base % modulus
    giant_factor = pow(pow(base, width, modulus), -1, modulus)
    gamma = target % modulus
    for i in range(width + 1):
        if gamma in babies:
            answer = i * width + babies[gamma]
            if answer < order and pow(base, answer, modulus) == target % modulus:
                return answer
        gamma = gamma * giant_factor % modulus
    raise ArithmeticError(f"discrete logarithm missing modulo {modulus}")


@dataclass(frozen=True)
class CyclicData:
    modulus: int
    order: int
    generator: int
    log2: int
    log3: int
    subgroup_index: int
    quotient_order: int


def cyclic_data(modulus: int) -> CyclicData:
    order = phi_prime_power(modulus)
    generator = primitive_root(modulus, order)
    log2 = bsgs(generator, 2, modulus, order)
    log3 = bsgs(generator, 3, modulus, order)
    subgroup_index = gcd(log2, order)
    quotient_order = subgroup_index // gcd(subgroup_index, log3)
    return CyclicData(
        modulus,
        order,
        generator,
        log2,
        log3,
        subgroup_index,
        quotient_order,
    )


def e_mod(pair: tuple[int, int], modulus: int) -> int:
    return (pow(2, pair[0], modulus) - pow(3, pair[1], modulus)) % modulus


def in_subgroup2(value: int, data: CyclicData) -> bool:
    exponent = bsgs(data.generator, value % data.modulus, data.modulus, data.order)
    return exponent % data.subgroup_index == 0


def validate(control: str) -> list[str]:
    errors: list[str] = []
    witness_count = 0
    for conductor_index, (pair, witnesses) in enumerate(C1):
        tested_pair = pair
        if control == "bad_divisor" and conductor_index == 0:
            tested_pair = (pair[0] + 1, pair[1])
        for witness_index, (modulus, expected_q) in enumerate(witnesses):
            if control == "bad_q" and conductor_index == 0 and witness_index == 0:
                expected_q += 1
            data = cyclic_data(modulus)
            divides = e_mod(tested_pair, modulus) == 0
            good = divides and data.quotient_order == expected_q
            print(
                f"{'PASS' if good else 'FAIL'} C1 pair={tested_pair} m={modulus} "
                f"g={data.generator} log2={data.log2} log3={data.log3} "
                f"q={data.quotient_order} expected={expected_q} divides={divides}"
            )
            if not good:
                errors.append(f"C1:{tested_pair}:{modulus}")
            witness_count += 1

    r, v, u = (233, 147), (317, 200), (84, 53)
    det = lambda x, y: x[0] * y[1] - x[1] * y[0]
    turn_ok = (
        abs(det(v, r)) == abs(det(v, u)) == 1
        and det(v, r) == -det(v, u)
        and (r[0] + u[0], r[1] + u[1]) == v
    )
    if not turn_ok:
        errors.append("C2:fan")
    for modulus, expected_x in ((2593, 886), (6791, 2979)):
        data = cyclic_data(modulus)
        x = e_mod(u, modulus) * pow(e_mod(r, modulus), -1, modulus) % modulus
        if control == "bad_twist" and modulus == 2593:
            expected_x += 1
        plus = in_subgroup2(x, data)
        minus = in_subgroup2((-x) % modulus, data)
        good = x == expected_x and not plus and not minus and data.quotient_order > 2
        print(
            f"{'PASS' if good else 'FAIL'} C2 m={modulus} x={x} "
            f"expected={expected_x} in_H={plus} neg_in_H={minus} q={data.quotient_order}"
        )
        if not good:
            errors.append(f"C2:{modulus}")

    q_lcm = lcm(cyclic_data(2593).quotient_order, cyclic_data(6791).quotient_order)
    if q_lcm != 40:
        errors.append("C2:lcm")
    print(
        f"SUMMARY arithmetic=exact-integers conductors={len(C1)} "
        f"witnesses={witness_count} c2_local_lcm={q_lcm}"
    )
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control",
        choices=("none", "bad_q", "bad_divisor", "bad_twist"),
        default="none",
        help="deliberately falsify one asserted datum; the run must fail",
    )
    args = parser.parse_args()
    failures = validate(args.control)
    if failures:
        print(f"RESULT=FAIL failures={failures}")
        return 1
    print("RESULT=PASS cyclic-coordinate C1/C2 certificates")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
