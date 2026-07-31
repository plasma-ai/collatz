#!/usr/bin/env python3
"""Disjoint verifier for the small-order-strata-sieve docket lot.

The frozen author scan forms ``H_d = gcd(2^d-1, 3^d-1)`` first and only
then reduces the corner determinant modulo that usually small integer.  This
verifier reverses the computation.  It first computes

    gcd(2^A - 3^K, 2^d - 1)

by reducing the determinant modulo ``2^d-1`` and only tests ``3^d-1`` on
the surviving divisor.  Thus the full 1..20000 scan does not share the
author's common-base-gcd-first bug class.

The proof audit separately stresses a square prime-power divisor, and the
anchor uses deterministic Miller--Rabin rather than the author's trial
division.  In normal mode the final leg detects an exact evidence-contract
failure in the frozen author scan: a planted corner failure is printed but
the process still exits zero.  Each ``--control`` changes exactly one verifier
leg and must be detected.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path


PIN = "fcd08fb40b8834aa267eda51b37269f495dc6fba"
A = 325_919_355_854_421_968_365
K = 205_632_218_873_398_596_256
D_MAX = 20_000
P = 17_218_217
EXPECTED_DIGEST = "00313813877d8bbe227ddfe321d27d39a77154ab9ae1bb892c1c02b2f7e54218"
EXPECTED_FACTORS = {2: 3, 53: 1, 40_609: 1}

CONTROL_TARGETS = {
    "radical_only": "prime_power_identity",
    "scan_wrong_exponent": "scan_triviality",
    "range_truncated": "scan_range",
    "order_single_base": "order_scope",
    "anchor_wrong_prime": "anchor",
    "gate_fixed": "author_exit_gate",
}


def egcd(a: int, b: int) -> tuple[int, int, int]:
    """Iterative extended gcd, deliberately distinct from both author files."""
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    return old_r, old_s, old_t


def radical(number: int) -> int:
    answer = 1
    prime = 2
    while prime * prime <= number:
        if number % prime == 0:
            answer *= prime
            while number % prime == 0:
                number //= prime
        prime += 1 if prime == 2 else 2
    if number > 1:
        answer *= number
    return answer


def factor_trial(number: int) -> dict[int, int]:
    factors: dict[int, int] = {}
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            number //= divisor
        divisor += 1 if divisor == 2 else 2
    if number > 1:
        factors[number] = factors.get(number, 0) + 1
    return factors


def is_prime_64(number: int) -> bool:
    """Deterministic Miller--Rabin for unsigned 64-bit integers."""
    if number < 2:
        return False
    for prime in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if number % prime == 0:
            return number == prime
    odd, twos = number - 1, 0
    while odd % 2 == 0:
        odd //= 2
        twos += 1
    for base in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if base % number == 0:
            continue
        value = pow(base, odd, number)
        if value in (1, number - 1):
            continue
        for _ in range(twos - 1):
            value = value * value % number
            if value == number - 1:
                break
        else:
            return False
    return True


def multiplicative_order(base: int, prime: int) -> tuple[int, dict[int, int]]:
    factors = factor_trial(prime - 1)
    order = prime - 1
    for factor, exponent in factors.items():
        for _ in range(exponent):
            if order % factor == 0 and pow(base, order // factor, prime) == 1:
                order //= factor
            else:
                break
    return order, factors


def prime_power_identity_leg(control: str | None) -> dict:
    # 2^13 - 3^2 = 8183 = 7^2 * 167 and 2*7 - 13*1 = 1.
    cell_k, cell_a, x, m, d = 2, 13, 7, 1, 42
    determinant = 2**cell_a - 3**cell_k
    direct = math.gcd(determinant, 2 ** (x * d) - 3 ** (m * d))
    succinct = math.gcd(determinant, 2**d - 1, 3**d - 1)
    computed = radical(succinct) if control == "radical_only" else succinct

    def g_value(index: int) -> int:
        return math.gcd(determinant, 2**index - 1, 3**index - 1)

    composition_pairs = ((42, 84), (84, 126), (42, 126), (294, 588))
    composition_ok = all(
        math.gcd(g_value(left), g_value(right))
        == g_value(math.gcd(left, right))
        for left, right in composition_pairs
    )
    passed = all(
        (
            determinant == 49 * 167,
            pow(2, d, 49) == 1,
            pow(3, d, 49) == 1,
            direct == 49,
            computed == direct,
            composition_ok,
        )
    )
    return {
        "pass": passed,
        "synthetic_cell": [cell_k, cell_a],
        "determinant": determinant,
        "square_divisor": 49,
        "d": d,
        "direct_gcd": direct,
        "succinct_gcd": succinct,
        "verifier_value": computed,
        "v7": 2 if direct % 49 == 0 else 1,
        "composition_pairs": len(composition_pairs),
        "composition_ok": composition_ok,
    }


def scan_delta_first(d_max: int) -> dict:
    """Full exact scan with the determinant-first route described above."""
    two_minus_one = 1
    rows: list[str] = []
    left_candidates: list[dict] = []
    nontrivial: list[dict] = []
    for d in range(1, d_max + 1):
        if d > 1:
            two_minus_one = 2 * two_minus_one + 1
        modulus = two_minus_one
        if modulus == 1:
            delta_two_gcd = 1
        else:
            delta_modulus = (
                pow(2, A % d, modulus) - pow(3, K, modulus)
            ) % modulus
            delta_two_gcd = math.gcd(modulus, delta_modulus)
        if delta_two_gcd > 1:
            left_candidates.append(
                {
                    "d": d,
                    "gcd_Delta_2d_minus_1": str(delta_two_gcd),
                    "bits": delta_two_gcd.bit_length(),
                }
            )
            value = math.gcd(
                delta_two_gcd, (pow(3, d, delta_two_gcd) - 1) % delta_two_gcd
            )
        else:
            value = 1
        rows.append(f"{d}:{value}")
        if value > 1:
            nontrivial.append({"d": d, "G_d": str(value)})
    return {
        "pin": PIN,
        "A": A,
        "K": K,
        "d_range": [1, d_max],
        "last_d": d_max,
        "route": "Delta-first modulo 2^d-1, then 3^d-1 on survivors",
        "left_candidate_count": len(left_candidates),
        "left_candidates": left_candidates,
        "nontrivial_G_d": nontrivial,
        "G_sequence_sha256": hashlib.sha256("\n".join(rows).encode()).hexdigest(),
    }


def load_or_run_scan(output: Path, cache: Path | None) -> dict:
    if cache is None:
        result = scan_delta_first(D_MAX)
        (output / "scan-cache.json").write_text(
            json.dumps(result, indent=2, sort_keys=True) + "\n"
        )
        return result
    result = json.loads(cache.read_text())
    if result.get("pin") != PIN or result.get("A") != A or result.get("K") != K:
        raise ValueError("scan cache has the wrong frozen constants")
    return result


def small_mutated_scan() -> list[dict]:
    """The exact A+1 control: its first joint-order hit is 7 at d=6."""
    hits = []
    two_minus_one, three_minus_one = 1, 2
    for d in range(1, 7):
        if d > 1:
            two_minus_one = 2 * two_minus_one + 1
            three_minus_one = 3 * three_minus_one + 2
        common = math.gcd(two_minus_one, three_minus_one)
        value = math.gcd(
            common, (pow(2, A + 1, common) - pow(3, K, common)) % common
        )
        if value > 1:
            hits.append({"d": d, "G_d": str(value)})
    return hits


def scan_legs(scan: dict, author_clean: dict, control: str | None) -> tuple[dict, dict]:
    hits = (
        small_mutated_scan()
        if control == "scan_wrong_exponent"
        else scan["nontrivial_G_d"]
    )
    triviality_pass = all(
        (
            not hits,
            scan["G_sequence_sha256"] == EXPECTED_DIGEST,
            author_clean["corner_nontrivial_G_d"] == [],
            author_clean["corner_G_sequence_sha256"] == EXPECTED_DIGEST,
        )
    )
    reported_last = D_MAX - 1 if control == "range_truncated" else scan["last_d"]
    range_pass = all(
        (
            scan["d_range"][0] == 1,
            reported_last == D_MAX,
            author_clean["corner_domain"]["d_range"] == [1, D_MAX],
        )
    )
    return (
        {
            "pass": triviality_pass,
            "nontrivial_G_d": hits,
            "digest": scan["G_sequence_sha256"],
            "left_candidate_count": scan["left_candidate_count"],
            "author_nontrivial_G_d": author_clean["corner_nontrivial_G_d"],
        },
        {
            "pass": range_pass,
            "first_d": scan["d_range"][0],
            "reported_last_d": reported_last,
            "required_last_d": D_MAX,
            "author_range": author_clean["corner_domain"]["d_range"],
        },
    )


def anchor_data(prime: int) -> dict:
    gcd_ka, x, y = egcd(K, A)
    generator = pow(2, x, prime) * pow(3, y, prime) % prime
    order, factors = multiplicative_order(generator, prime)
    order_two, _ = multiplicative_order(2, prime)
    order_three, _ = multiplicative_order(3, prime)
    return {
        "p": prime,
        "is_prime": is_prime_64(prime),
        "gcd_K_A": gcd_ka,
        "bezout_x": x,
        "bezout_y": y,
        "delta_mod_p": (pow(2, A, prime) - pow(3, K, prime)) % prime,
        "g_mod_p": generator,
        "factorization_p_minus_1": factors,
        "ord_p_g": order,
        "ord_p_2": order_two,
        "ord_p_3": order_three,
    }


def anchor_leg(author_anchor: dict, control: str | None) -> tuple[dict, dict]:
    selected = P + 2 if control == "anchor_wrong_prime" else P
    data = anchor_data(selected)
    passed = all(
        (
            data["p"] == P,
            data["is_prime"],
            data["gcd_K_A"] == 1,
            data["delta_mod_p"] == 0,
            data["g_mod_p"] == 12_705_234,
            data["factorization_p_minus_1"] == EXPECTED_FACTORS,
            data["ord_p_g"] == P - 1,
            author_anchor["p"] == P,
            author_anchor["g_mod_p"] == data["g_mod_p"],
            author_anchor["ord_p(g)"] == data["ord_p_g"],
        )
    )
    clean = anchor_data(P)
    claimed_order = clean["ord_p_2"] if control == "order_single_base" else math.lcm(
        clean["ord_p_2"], clean["ord_p_3"]
    )
    scope_pass = all(
        (
            clean["delta_mod_p"] == 0,
            pow(clean["g_mod_p"], K, P) == 2,
            pow(clean["g_mod_p"], A, P) == 3,
            math.lcm(clean["ord_p_2"], clean["ord_p_3"])
            == clean["ord_p_g"],
            claimed_order == clean["ord_p_g"],
            claimed_order > D_MAX,
        )
    )
    return (
        {"pass": passed, **data},
        {
            "pass": scope_pass,
            "ord_p_2": clean["ord_p_2"],
            "ord_p_3": clean["ord_p_3"],
            "ord_p_g": clean["ord_p_g"],
            "claimed_order": claimed_order,
            "scan_bound": D_MAX,
            "scope": "ord_p(g)=lcm(ord_p(2),ord_p(3))",
        },
    )


def author_exit_gate_leg(
    author_clean: dict,
    author_mutated: dict,
    mutated_exit: int,
    source: str,
    control: str | None,
) -> dict:
    effective_exit = 1 if control == "gate_fixed" else mutated_exit
    mutation_hits = author_mutated["corner_nontrivial_G_d"]
    exit_lines = [line.strip() for line in source.splitlines() if "SystemExit" in line]
    exit_line = exit_lines[-1] if exit_lines else ""
    omits_corner = (
        "toy_failures" in exit_line
        and "grid_failures" in exit_line
        and "corner" not in exit_line
        and "nontrivial" not in exit_line
    )
    witnessed = all(
        (
            author_clean["corner_nontrivial_G_d"] == [],
            author_mutated["corner_domain"]["A"] == A + 1,
            author_mutated["corner_domain"]["d_range"] == [1, 6],
            mutation_hits == [
                {
                    "G_d": "7",
                    "G_d_bits": 3,
                    "H_d": "7",
                    "H_d_bits": 3,
                    "d": 6,
                }
            ],
            effective_exit == 0,
            omits_corner,
        )
    )
    return {
        "pass": witnessed,
        "mutation": "CORNER_A + 1",
        "mutation_hits": mutation_hits,
        "observed_mutated_exit": mutated_exit,
        "effective_mutated_exit": effective_exit,
        "exit_line": exit_line,
        "exit_line_omits_corner_result": omits_corner,
        "page_exit_gate_refuted": witnessed,
    }


def compact_detail(result: dict) -> str:
    detail = {key: value for key, value in result.items() if key != "pass"}
    return json.dumps(detail, sort_keys=True, separators=(",", ":"))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("--scan-cache", type=Path)
    parser.add_argument("--author-clean", type=Path, required=True)
    parser.add_argument("--author-anchor", type=Path, required=True)
    parser.add_argument("--author-mutated", type=Path, required=True)
    parser.add_argument("--author-mutated-exit", type=int, required=True)
    parser.add_argument("--author-source", type=Path, required=True)
    parser.add_argument("--control", choices=tuple(CONTROL_TARGETS))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    author_clean = json.loads(args.author_clean.read_text())
    author_anchor = json.loads(args.author_anchor.read_text())
    author_mutated = json.loads(args.author_mutated.read_text())
    source = args.author_source.read_text()
    scan = load_or_run_scan(args.output, args.scan_cache)

    identity = prime_power_identity_leg(args.control)
    triviality, scan_range = scan_legs(scan, author_clean, args.control)
    anchor, order_scope = anchor_leg(author_anchor, args.control)
    author_gate = author_exit_gate_leg(
        author_clean,
        author_mutated,
        args.author_mutated_exit,
        source,
        args.control,
    )
    legs = {
        "prime_power_identity": identity,
        "scan_triviality": triviality,
        "scan_range": scan_range,
        "order_scope": order_scope,
        "anchor": anchor,
        "author_exit_gate": author_gate,
    }
    failures = [name for name, result in legs.items() if not result["pass"]]
    record = {
        "pin": PIN,
        "control": args.control,
        "legs": legs,
        "failures": failures,
    }
    (args.output / "audit.json").write_text(
        json.dumps(record, indent=2, sort_keys=True) + "\n"
    )
    for name, result in legs.items():
        print(
            f"leg={name} pass={str(result['pass']).lower()} "
            f"detail={compact_detail(result)}"
        )
    print(f"checks={len(legs)} failures={len(failures)}")

    if args.control is not None:
        expected = CONTROL_TARGETS[args.control]
        print(f"control={args.control}")
        print(f"expected_failed_leg={expected}")
        print(f"actual_failed_legs={','.join(failures)}")
        if failures == [expected]:
            print("status=control-detected")
            return 0
        print("status=control-misfired")
        return 1

    print(
        "page_exit_gate_refuted="
        + str(author_gate["page_exit_gate_refuted"]).lower()
    )
    if not failures and author_gate["page_exit_gate_refuted"]:
        print("page_verdict=refuted-as-stated")
        print("status=pass")
        return 0
    print("page_verdict=undetermined")
    print("status=fail")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
