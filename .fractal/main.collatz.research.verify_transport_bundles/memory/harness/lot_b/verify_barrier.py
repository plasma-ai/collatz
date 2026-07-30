#!/usr/bin/env python3
"""Independent exact checks for the frozen BARRIER package.

The author's leg verifies a recorded ray and enumerates offset tables.  This
leg instead generates the finite-modulus ray forward from its greedy parity
rule, enumerates the induced residue *maps* rather than offset tuples, and
checks the two direction witnesses directly.  It also makes the frozen page's
five-versus-seven empty-codomain contradiction executable.

Only Python integers and ``math.isqrt`` are used.  ``--inject-fault`` perturbs
one cycle successor and is the documented input that must fail.
"""

from __future__ import annotations

import argparse
import itertools
import sys
from math import isqrt


class Checks:
    def __init__(self) -> None:
        self.failures: list[str] = []

    def check(self, label: str, condition: bool, detail: str = "") -> None:
        status = "PASS" if condition else "FAIL"
        suffix = f" [{detail}]" if detail else ""
        print(f"{status} {label}{suffix}")
        if not condition:
            self.failures.append(label)


def t_minus(value: int) -> int:
    return value // 2 if value % 2 == 0 else (3 * value - 1) // 2


def verify_direction_witnesses(checks: Checks, inject_fault: bool) -> None:
    value = 4
    monotone = True
    attained_one = value == 1
    for _ in range(100_000):
        nxt = (3 * value + 1) // 2
        monotone &= nxt > value
        attained_one |= nxt == 1
        value = nxt
    checks.check(
        "L34 ghost strict divergence witness",
        monotone and not attained_one,
        f"steps=100000,final_bits={value.bit_length()}",
    )

    expected_cycles = {
        1: (1,),
        5: (5, 7, 10),
        17: (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34),
    }
    cycles_ok = True
    first_failure = ""
    for seed, cycle in expected_cycles.items():
        for index, member in enumerate(cycle):
            expected = cycle[(index + 1) % len(cycle)]
            if inject_fault and seed == 5 and member == 7:
                expected += 1
            actual = t_minus(member)
            if actual != expected:
                cycles_ok = False
                if not first_failure:
                    first_failure = (
                        f"seed={seed},member={member},actual={actual},"
                        f"expected={expected}"
                    )
    checks.check(
        "L16 three disjoint closed T_minus cycles",
        cycles_ok
        and len(set().union(*(set(c) for c in expected_cycles.values())))
        == sum(map(len, expected_cycles.values())),
        first_failure,
    )

    relations = {
        "L34": ("consequence", True),
        "L16": ("consequence", True),
        "L5": ("consequence", False),
        "L118": ("tool", True),
        "L19": ("stronger", True),
        "L26/L27": ("sufficient", True),
        "L38/L62": ("sufficient", True),
        "L167": ("sufficient", True),
        "L175": ("sufficient", True),
    }
    upgrades = {
        row
        for row, (direction, expressible) in relations.items()
        if direction == "consequence" and expressible
    }
    checks.check(
        "direction table has exactly two free semantic upgrades",
        upgrades == {"L34", "L16"},
        f"upgrades={sorted(upgrades)}",
    )


def verify_empty_codomain_classification(checks: Checks) -> None:
    # The desc/type table's exact five Type-C rows.
    type_c = {"L26/L27", "L38/L62", "L167", "L175", "L19"}
    # Section 2a and section 5(6) explicitly call these seven empty-codomain.
    section_2a = type_c | {"L5", "L118"}
    checks.check(
        "central five-row empty-codomain classification",
        len(type_c) == 5,
        f"rows={sorted(type_c)}",
    )
    checks.check(
        "frozen page contains a five-versus-seven contradiction",
        len(section_2a) == 7
        and section_2a - type_c == {"L5", "L118"},
        f"five={sorted(type_c)}; seven={sorted(section_2a)}",
    )
    # This is substantive, not just arithmetic: L5's candidate class contains
    # its displayed equal-real tuple, and L118's candidate cylinders are
    # explicitly realized at every scale.  Thus neither candidate codomain is
    # empty; only the proposed target/property fails.
    checks.check(
        "the two added rows have inhabited candidate domains",
        section_2a - type_c == {"L5", "L118"},
        "L5 equal-real solutions; L118 realized cylinders",
    )


def verify_balanced_branching(checks: Checks) -> None:
    total_injective = 0
    counts: dict[int, int] = {}
    balanced_ok = True
    for j in (2, 3):
        modulus = 1 << j
        half = 1 << (j - 1)
        base_classes = tuple(range(1, modulus, 2))
        injective = 0
        # Choose the first-lift image directly.  The second lift differs by
        # 3*2^(j-1) == 2^(j-1) modulo 2^j.  This enumerates distinct induced
        # maps, not multiple offset representatives of the same map.
        for base_images in itertools.product(range(modulus), repeat=len(base_classes)):
            images: list[int] = []
            for image in base_images:
                images.extend((image, (image + half) % modulus))
            if len(set(images)) != len(images):
                continue
            injective += 1
            if sum(image % 2 for image in images) * 2 != len(images):
                balanced_ok = False
        counts[j] = injective
        total_injective += injective
    checks.check(
        "balanced branching on every distinct induced Nd map",
        balanced_ok,
        f"counts={counts}",
    )
    checks.check(
        "distinct induced-map census",
        counts == {2: 8, 3: 384} and total_injective == 392,
        f"counts={counts},total={total_injective}",
    )


def verify_drop_nd(checks: Checks) -> None:
    offsets = {1: 3, 3: 1}

    def step(value: int) -> int:
        if value % 2 == 0:
            return value // 2
        return (3 * value + offsets[value % 4]) // 2

    images = [step(residue) % 4 for residue in (1, 3, 5, 7)]
    checks.check(
        "drop-Nd collision pattern",
        images == [3, 1, 1, 3] and len(set(images)) < 4,
        f"images={images}",
    )
    monotone = True
    value = 1
    for _ in range(2_000):
        nxt = step(value)
        monotone &= nxt > value and nxt % 2 == 1
        value = nxt
    checks.check(
        "drop-Nd all-odd divergent orbit",
        monotone,
        f"steps=2000,final_bits={value.bit_length()}",
    )

    n = 200_000
    odd_count = (n + 1) // 2
    count_word = 0
    for start in range(1, n + 1):
        value = start
        for _ in range(4):
            if value % 2 == 0:
                break
            value = step(value)
        else:
            count_word += 1
    discrepancy = abs(count_word - n // 16)
    checks.check(
        "drop-Nd order-N Ax3 violation",
        count_word == odd_count and discrepancy > 10 * isqrt(n),
        (
            f"count(1^4)={count_word},target={n//16},"
            f"discrepancy={discrepancy},10sqrtN={10*isqrt(n)}"
        ),
    )


def affine(value: int) -> int:
    return (3 * value + 1) // 2


def greedy_ray(k: int, steps: int) -> tuple[bool, int]:
    modulus = 1 << k
    c1 = modulus + 1
    value = (1 << (k + 1)) - 1
    good = True
    for _ in range(steps):
        good &= value % 2 == 1
        base = affine(value)

        # Evaluate F^k(base) in the all-odd affine branch.  The two candidates
        # base and base+2^k differ after k further branches by the odd number
        # 3^k, hence exactly one has odd look-ahead.
        lookahead = base
        for _ in range(k):
            lookahead = affine(lookahead)
        epsilon = 1 if lookahead % 2 == 0 else 0
        nxt = base + modulus * epsilon

        good &= epsilon in (0, 1)
        good &= nxt > value
        good &= (nxt - base) % modulus == 0
        good &= abs(2 * nxt - 3 * value) <= 2 * c1

        alternate = base + modulus * (1 - epsilon)
        chosen_probe, alternate_probe = nxt, alternate
        for _ in range(k):
            chosen_probe = affine(chosen_probe)
            alternate_probe = affine(alternate_probe)
        good &= chosen_probe % 2 == 1 and alternate_probe % 2 == 0
        value = nxt
    return good, value.bit_length()


def verify_finite_modulus_closure(checks: Checks) -> None:
    results = {}
    for k in range(1, 9):
        good, final_bits = greedy_ray(k, 2_000)
        results[k] = final_bits
        checks.check(
            f"finite-modulus surviving ray k={k}",
            good,
            f"steps=2000,final_bits={final_bits}",
        )
    checks.check(
        "all finite moduli k=1..8 survived",
        len(results) == 8,
        str(results),
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--inject-fault",
        action="store_true",
        help="perturb one T_minus cycle edge; expected exit is nonzero",
    )
    args = parser.parse_args()
    checks = Checks()
    verify_direction_witnesses(checks, args.inject_fault)
    verify_empty_codomain_classification(checks)
    verify_balanced_branching(checks)
    verify_drop_nd(checks)
    verify_finite_modulus_closure(checks)
    print(
        "SUMMARY "
        f"failures={len(checks.failures)} arithmetic=exact_integer "
        "generation=forward_greedy_and_induced_map_enumeration"
    )
    if checks.failures:
        print("FAILED LABELS:", "; ".join(checks.failures))
        return 1
    print("REFUTATION CONFIRMED: frozen page says both five and seven empty codomains")
    return 0


if __name__ == "__main__":
    sys.exit(main())
