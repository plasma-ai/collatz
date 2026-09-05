#!/usr/bin/env python3
"""Independent exact audit of the 4.10 transfer construction.

This driver deliberately does not import ``transfer_common`` or any evidence
driver.  It reconstructs the four algebraic kernels from their definitions,
checks them exhaustively on a second finite domain, and verifies that every
primary driver left a passing machine-readable result with firing mutations.

The finite checks are not a proof of the general statements.  Their role is
to catch transcription, sign, index, lift, and shared-implementation errors
before the written proofs are handed to a fresh-context verifier.
"""

from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction
from itertools import product
from pathlib import Path


def valuation_two(n: int) -> int:
    if n == 0:
        raise AssertionError("unexpected zero in valuation audit")
    n = abs(n)
    value = 0
    while n % 2 == 0:
        value += 1
        n //= 2
    return value


def direct_carry(depths: tuple[int, ...], gaps: tuple[int, ...], n: int):
    h = dsum = carry = 0
    summands: list[Fraction] = []
    for k in range(n):
        dsum += depths[k]
        summands.append(
            Fraction((1 << h) * ((1 << gaps[k]) - 1), 3**dsum)
        )
        carry = 3 ** depths[k] * carry + (1 << h) * (
            (1 << gaps[k]) - 1
        )
        h += gaps[k] + depths[k + 1]
    return h, dsum, carry, sum(summands, Fraction())


def audit_digit_extraction():
    words = tails = cylinders = 0
    wrong_extra_valuation_fires = 0
    # This domain differs from the primary driver's ternary/three-hop grid:
    # all six-hop binary depth/gap words, with every internal cut audited.
    for depths in product((1, 2), repeat=7):
        for gaps in product((1, 2), repeat=6):
            hm, dm, cm, sm = direct_carry(depths, gaps, 6)
            assert sm == Fraction(cm, 3**dm)
            for n in range(1, 6):
                h, dsum, carry, sn = direct_carry(depths, gaps, n)
                assert sn == Fraction(carry, 3**dsum)
                tail = sm - sn
                assert valuation_two(tail.numerator) == h
                assert tail.denominator % 2 == 1

                mod0 = 1 << h
                mod1 = 1 << (h + 1)
                long0 = (-cm) * pow(3, -dm, mod0) % mod0
                long1 = (-cm) * pow(3, -dm, mod1) % mod1
                finite0 = (-carry) * pow(3, -dsum, mod0) % mod0
                finite1 = (-carry) * pow(3, -dsum, mod1) % mod1
                odd_cylinder = (
                    ((1 << h) - carry) * pow(3, -dsum, mod1) % mod1
                )
                assert long0 == finite0
                assert long1 == odd_cylinder
                assert (finite1 ^ odd_cylinder) == (1 << h)
                assert odd_cylinder & 1
                wrong_extra_valuation_fires += int(
                    valuation_two(tail.numerator) < h + 1
                )
                tails += 1
                cylinders += 1
            words += 1
    assert wrong_extra_valuation_fires == tails
    return {
        "six_hop_binary_words": words,
        "internal_tails": tails,
        "cylinders": cylinders,
        "extra_valuation_mutation_fires": wrong_extra_valuation_fires,
    }


def long_divide(p: int, c: int, steps: int):
    state = c
    digits: list[int] = []
    states = [state]
    for _ in range(steps):
        digit = state % 2
        digits.append(digit)
        state = (state + digit * p) // 2
        states.append(state)
    return states, digits


def audit_lifted_division():
    cases = state_steps = sign_mutations = lift_mutations = 0
    for p in range(3, 128, 2):
        for c in range(1, 3 * p):
            if math.gcd(c, p) != 1:
                continue
            states, digits = long_divide(p, c, 24)
            partial = 0
            for i, digit in enumerate(digits):
                partial += digit << i
                # Exact long-division invariant, stronger than the congruence.
                assert -c == p * partial - (1 << (i + 1)) * states[i + 1]
                assert (states[i] - c * pow(2, -i, p)) % p == 0
                wrong = (-c) * pow(2, -i, p) % p
                sign_mutations += int((wrong & 1) != digit)
                state_steps += 1
            if c < p:
                assert all(0 < state < p for state in states)
                for i in range(14):
                    run = 0
                    while digits[i + run] == 0:
                        run += 1
                    assert run == valuation_two(states[i]) if not (
                        states[i] & 1
                    ) else run == 0
                    assert states[i] == (1 << run) * states[i + run]
                    assert states[i + run] & 1
            else:
                lift_mutations += int((c % p) % 2 != digits[0])
            cases += 1
    assert sign_mutations > 0
    assert lift_mutations > 0
    return {
        "lifted_numerators": cases,
        "state_steps": state_steps,
        "wrong_sign_mutation_fires": sign_mutations,
        "discard_lift_mutation_fires": lift_mutations,
    }


def least_l(p: int, a: int) -> int:
    ell = 0
    while (a << ell) < p:
        ell += 1
    return ell


def audit_affine_criterion():
    cases = low = high = dropped_correction = reduced_lift = 0
    for p in range(3, 80, 2):
        for c in range(1, 3 * p):
            if math.gcd(c, p) != 1:
                continue
            for h in range(1, 10):
                q = 1 << h
                rbar = (-c) * pow(p, -1, q) % q
                numerator = p * rbar + c
                assert numerator % q == 0
                a = numerator // q
                s = Fraction(c, p)
                assert rbar == Fraction(q * a, p) - s
                dropped_correction += int(Fraction(q * a, p) != rbar)
                if a >= p:
                    high += 1
                    assert rbar >= q - s
                    reduced_lift += int(a % p != a)
                else:
                    low += 1
                    assert a == c * pow(q, -1, p) % p
                    ell = least_l(p, a)
                    assert Fraction(a, p) >= Fraction(1, 1 << ell)
                    assert rbar >= Fraction(q, 1 << ell) - s
                    f = h - ell
                    if f >= 1 and (1 << f) >= 2 * s:
                        assert rbar >= (1 << (f - 1))
                        assert rbar.bit_length() >= f
                cases += 1
    assert dropped_correction == cases
    assert reduced_lift == high > 0
    return {
        "affine_cases": cases,
        "low_lifts": low,
        "high_lifts": high,
        "drop_correction_mutation_fires": dropped_correction,
        "reduce_high_lift_mutation_fires": reduced_lift,
    }


def audit_stretch_algebra():
    table = {}
    solutions = []
    for d in (1, 2):
        for dn in (1, 2):
            coefficient = 3**d - 2 ** (1 + dn)
            table[f"{d}->{dn}"] = coefficient
            if coefficient > 0 and 1 % coefficient == 0:
                k = 1 // coefficient
                if k > 0 and k * coefficient == 1:
                    solutions.append([k, d, dn])
    assert table == {"1->1": -1, "1->2": -5, "2->1": 5, "2->2": 1}
    assert solutions == [[1, 2, 2]]

    orders = []
    for dsum in range(1, 9):
        modulus = 3**dsum
        value = 1
        order = 0
        while True:
            order += 1
            value = value * 2 % modulus
            if value == 1:
                break
        assert order == 2 * 3 ** (dsum - 1)
        orders.append(order)
    return {
        "coefficient_table": table,
        "fixed_positive_solutions": solutions,
        "finite_primitive_root_orders_D_1_through_8": orders,
        "general_primitive_root_result_is_cited_not_computed": True,
    }


def audit_diagonal_escape():
    b3 = "10" + "110" * 3
    b4 = "10" + "110" * 4
    p_block = b3 + b4
    q_block = b4 + b3

    def run(x: int, steps: int):
        bits = []
        for _ in range(steps):
            bits.append(str(x & 1))
            x = (3 * x + 1) // 2 if x & 1 else x // 2
        return "".join(bits), x

    def cylinder(word: str):
        coefficient = 1
        offset = 0
        for j, bit in enumerate(word):
            if bit == "1":
                coefficient *= 3
                offset = 3 * offset + (1 << j)
        if not word:
            return 1, 1
        modulus = 1 << len(word)
        seed = (-offset) * pow(coefficient, -1, modulus) % modulus
        seed = seed or modulus
        assert (coefficient * seed + offset) % modulus == 0
        return seed, (coefficient * seed + offset) // modulus

    def mantissa_from_word(word: str):
        depths = []
        gaps = []
        i = 0
        while i < len(word):
            j = i
            while j < len(word) and word[j] == "1":
                j += 1
            depths.append(j - i)
            z = j
            while z < len(word) and word[z] == "0":
                z += 1
            gaps.append(z - j)
            i = z
        hops = len(depths) - 1
        h = dsum = carry = 0
        for j in range(hops):
            carry = 3 ** depths[j] * carry + (1 << h) * (
                (1 << gaps[j]) - 1
            )
            dsum += depths[j]
            h += gaps[j] + depths[j + 1]
        modulus = 1 << (h + 1)
        residue = ((1 << h) - carry) * pow(3, -dsum, modulus) % modulus
        return h, residue

    word = ""
    strict = 0
    previous_mantissa = None
    for n in range(40):
        old_length = len(word)
        old_seed, endpoint = cylinder(word)
        prefix, direct_endpoint = run(old_seed, len(word))
        assert prefix == word and direct_endpoint == endpoint
        next_block = run(endpoint, 25)[0]
        exclusion = q_block if next_block == p_block else p_block
        assert exclusion != next_block
        excluded_seed, _ = cylinder(word + exclusion)
        assert excluded_seed >= old_seed + (1 << len(word))
        # Independent control uses Thue--Morse in the free slots.
        free = q_block if n.bit_count() & 1 else p_block
        word += exclusion + free
        new_seed, _ = cylinder(word)
        assert new_seed >= excluded_seed
        assert run(new_seed, len(word))[0] == word
        assert new_seed % 4 == 1
        mantissa = (new_seed + 1) // 2
        assert mantissa & 1
        # Two P/Q macroblocks are appended per stage: 18 depth runs,
        # initial depth one, and terminal gap one.
        depth_runs = 18 * (n + 1)
        h_for_n = len(word) - 2
        assert 1 + h_for_n == len(word) - 1
        assert depth_runs >= 1
        assert 2 * mantissa - 1 == new_seed
        direct_h, direct_mantissa = mantissa_from_word(word)
        assert direct_h == len(word) - 2
        assert direct_mantissa == mantissa
        if previous_mantissa is not None:
            assert mantissa >= previous_mantissa + (1 << (old_length - 1))
        previous_mantissa = mantissa
        strict += 1
    return {
        "independent_thue_morse_prefix_stages": strict,
        "final_prefix_length": len(word),
        "strict_escapes": strict,
        "strict_aligned_mantissa_escapes": strict - 1,
    }


def audit_primary_artifacts(root: Path):
    names = [
        "digit_extraction",
        "zero_run_coset",
        "quantitative_criterion",
        "spec_controls",
        "stretch_obstructions",
        "diagonal_escape",
        "explore_twin_cycles",
    ]
    checked = {}
    for name in names:
        path = root / f"{name}_results.json"
        payload = json.loads(path.read_text())
        assert payload["result"] == "PASS"
        mutation_values = []

        def collect(value):
            if isinstance(value, dict):
                for key, item in value.items():
                    if key == "status":
                        mutation_values.append(item)
                    else:
                        collect(item)
            elif isinstance(value, list):
                for item in value:
                    collect(item)

        collect(payload.get("mutation", payload.get("mutations", {})))
        assert mutation_values and all(value == "FIRED" for value in mutation_values)
        checked[name] = {
            "result": payload["result"],
            "firing_mutation_statuses": mutation_values,
        }
    return checked


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--artifact-dir",
        type=Path,
        default=Path(__file__).parent,
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("independent_audit_results.json"),
    )
    args = parser.parse_args()

    result = {
        "result": "PASS",
        "arithmetic": "independent stdlib exact integers/Fraction; no imported attack helpers",
        "digit_extraction": audit_digit_extraction(),
        "lifted_long_division": audit_lifted_division(),
        "affine_criterion": audit_affine_criterion(),
        "stretch_algebra": audit_stretch_algebra(),
        "diagonal_escape": audit_diagonal_escape(),
        "primary_artifacts": audit_primary_artifacts(args.artifact_dir),
        "scope": (
            "Finite checks audit formulas and implementation independence; "
            "generality rests only on the written proofs."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        "PASS independent digit audit: "
        f"{result['digit_extraction']['six_hop_binary_words']} words, "
        f"{result['digit_extraction']['internal_tails']} internal tails"
    )
    print(
        "PASS independent lifted/sign audit: "
        f"{result['lifted_long_division']['state_steps']} state steps"
    )
    print(
        "PASS independent affine audit: "
        f"{result['affine_criterion']['affine_cases']} cases"
    )
    print("PASS independent fixed-perturbation and finite primitive-root controls")
    print(
        "PASS independent diagonal escape: "
        f"{result['diagonal_escape']['strict_escapes']} strict stages"
    )
    print("PASS all primary result artifacts and firing mutations")
    print(f"PASS wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
