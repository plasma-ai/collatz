#!/usr/bin/env python3
"""Certify the seven predecessor conductors, exact 2-orders, and phases.

The certificate is deliberately independent of ``main.py``:

* each displayed conductor is recomputed as ``abs(2**A - 3**K)``;
* its supplied factorization is multiplied back, and every factor is proved
  prime by complete trial division;
* the order of 2 is derived separately at each prime from a complete
  factorization of ``p-1``, then combined by lcm;
* every prime divisor of each local and global candidate order gets the
  nontrivial cofactor test ``2**(order/q) != 1``;
* the recorded phase is reduced to ``[0, order)`` and realizes the transported
  beta-zero base up to the reported sign.

All arithmetic is exact Python integer arithmetic.  The driver takes an output
directory so a verifier can rerun it without overwriting a preserved artifact.
Expected runtime is under ten seconds on a laptop; no third-party dependency is
used.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from functools import cache
from math import gcd, isqrt, lcm
from pathlib import Path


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


@dataclass(frozen=True)
class Certificate:
    previous: tuple[int, int]
    current: tuple[int, int]
    conductor_factors: tuple[int, ...]
    phase: int
    expected_order: int


CERTIFICATES = (
    Certificate((5, 3), (8, 5), (5,), 3, 4),
    Certificate((8, 5), (19, 12), (13,), 11, 12),
    Certificate((19, 12), (27, 17), (23, 311), 1_686, 1_705),
    Certificate((27, 17), (46, 29), (5, 71, 14_303), 1_001_113, 1_001_140),
    Certificate(
        (46, 29),
        (65, 41),
        (39_409, 44_110_909),
        9_365_962_583,
        36_215_055_468,
    ),
    Certificate(
        (65, 41),
        (84, 53),
        (19, 29, 17_021, 44_835_377_399),
        1_507_584_097_278_761,
        3_433_941_554_912_820,
    ),
    Certificate(
        (84, 53),
        (149, 94),
        (11, 467, 11_979_433, 657_030_219_467),
        1_146_192_361_748_037_144_726,
        1_146_192_361_748_037_144_810,
    ),
)


def signed_error(rung: tuple[int, int]) -> int:
    a, k = rung
    return (1 << a) - 3**k


def multiply(values: tuple[int, ...]) -> int:
    answer = 1
    for value in values:
        answer *= value
    return answer


@cache
def trial_factor(value: int) -> tuple[tuple[int, int], ...]:
    """Complete factorization by trial division."""

    if value < 1:
        raise ValueError("factorization domain is the positive integers")
    remainder = value
    factors: list[tuple[int, int]] = []
    exponent = 0
    while remainder % 2 == 0:
        remainder //= 2
        exponent += 1
    if exponent:
        factors.append((2, exponent))
    divisor = 3
    while divisor <= isqrt(remainder):
        exponent = 0
        while remainder % divisor == 0:
            remainder //= divisor
            exponent += 1
        if exponent:
            factors.append((divisor, exponent))
        divisor += 2
    if remainder > 1:
        factors.append((remainder, 1))
    return tuple(factors)


def is_prime_trial(value: int) -> bool:
    return value >= 2 and trial_factor(value) == ((value, 1),)


def exact_prime_order(base: int, prime: int) -> tuple[int, dict[int, int]]:
    """Derive ord_prime(base), returning it and the nontrivial cofactor tests."""

    if not is_prime_trial(prime) or gcd(base, prime) != 1:
        raise ValueError("prime-order certificate requires a prime modulus/unit")
    order = prime - 1
    for divisor, _ in trial_factor(prime - 1):
        while order % divisor == 0 and pow(base, order // divisor, prime) == 1:
            order //= divisor
    if pow(base, order, prime) != 1:
        raise ArithmeticError("derived local order is not an exponent")
    cofactors = {
        divisor: pow(base, order // divisor, prime)
        for divisor, _ in trial_factor(order)
    }
    if any(residue == 1 for residue in cofactors.values()):
        raise ArithmeticError("local order has a trivial prime cofactor")
    return order, cofactors


def certify(certificate: Certificate) -> dict[str, object]:
    previous = certificate.previous
    current = certificate.current
    position = SPINE.index(previous)
    if position == 0 or SPINE[position + 1] != current:
        raise ArithmeticError("certificate does not describe a consecutive spine step")
    previous_previous = SPINE[position - 1]

    conductor = abs(signed_error(previous))
    factors = certificate.conductor_factors
    if multiply(factors) != conductor:
        raise ArithmeticError("factorization does not multiply back")
    if len(set(factors)) != len(factors):
        raise ArithmeticError("the conductor certificate is not squarefree")
    if not all(is_prime_trial(prime) for prime in factors):
        raise ArithmeticError("a displayed conductor factor is composite")

    local_rows: list[dict[str, object]] = []
    global_order = 1
    for prime in factors:
        local_order, local_cofactors = exact_prime_order(2, prime)
        global_order = lcm(global_order, local_order)
        local_rows.append(
            {
                "prime": prime,
                "p_minus_1_factorization": dict(trial_factor(prime - 1)),
                "order": local_order,
                "cofactor_residues": local_cofactors,
            }
        )

    if global_order != certificate.expected_order:
        raise ArithmeticError(
            f"combined order {global_order} != expected {certificate.expected_order}"
        )
    if pow(2, global_order, conductor) != 1:
        raise ArithmeticError("combined order is not an exponent modulo conductor")
    global_cofactors = {
        divisor: pow(2, global_order // divisor, conductor)
        for divisor, _ in trial_factor(global_order)
    }
    if any(residue == 1 for residue in global_cofactors.values()):
        raise ArithmeticError("combined order has a trivial prime cofactor")

    delta_a = current[0] - previous[0]
    delta_k = current[1] - previous[1]
    step_error = (1 << delta_a) - 3**delta_k
    epsilon = 1 if signed_error(current) > 0 else -1
    transported = (
        -epsilon
        * pow(3, -previous[1], conductor)
        * pow(step_error, -1, conductor)
    ) % conductor
    phase_base = (
        pow(2, certificate.phase, conductor)
        * pow(abs(signed_error(previous_previous)), -1, conductor)
    ) % conductor
    if not 0 <= certificate.phase < global_order:
        raise ArithmeticError("phase is not canonical modulo the exact order")
    if transported == phase_base:
        phase_sign = 1
    elif transported == (-phase_base) % conductor:
        phase_sign = -1
    else:
        raise ArithmeticError("phase does not realize the transported base")

    return {
        "previous": previous,
        "current": current,
        "conductor": conductor,
        "conductor_factors": factors,
        "local_certificates": local_rows,
        "order": global_order,
        "global_order_factorization": dict(trial_factor(global_order)),
        "global_cofactor_residues": global_cofactors,
        "phase": certificate.phase,
        "phase_sign": phase_sign,
        "transported_base": transported,
        "phase_base": phase_base,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().with_name("output"),
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    failures: list[str] = []
    rows: list[dict[str, object]] = []
    for certificate in CERTIFICATES:
        try:
            row = certify(certificate)
            rows.append(row)
            print(
                "PASS "
                f"D={row['conductor']} factors={row['conductor_factors']} "
                f"ord={row['order']} phase={row['phase']} "
                f"sign={row['phase_sign']:+d}"
            )
        except (ArithmeticError, ValueError) as exc:
            label = f"{certificate.previous}->{certificate.current}: {exc}"
            failures.append(label)
            print(f"FAIL {label}")

    result = {
        "arithmetic": "exact integers",
        "certificate_count": len(rows),
        "rows": rows,
        "failures": failures,
        "verdict": "PASS" if not failures and len(rows) == 7 else "FAIL",
    }
    (args.output_dir / "phase_orders.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        f"{result['verdict']}: seven complete conductor/prime/order/phase "
        "certificates"
    )
    return 0 if result["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
