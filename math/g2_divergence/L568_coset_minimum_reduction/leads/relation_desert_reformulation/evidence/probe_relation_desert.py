#!/usr/bin/env python3
"""Period-15/16 relation-lattice and lambda-carveout census.

The input is the banked exact reduced-conductor census.  This driver does
not enumerate a larger domain: it accepts only L=15,16 and computes one
lattice per reduced conductor, retaining its necklace multiplicity.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from math import gcd, isqrt
from pathlib import Path
import time

from sympy import discrete_log, factorint, isprime, primitive_root


ROOT = Path(__file__).resolve().parents[5]
SOURCE = (
    ROOT
    / ".fractal/main.collatz.g2p.scout/tmp/survey/order_import/scratch03"
    / "s1_L18.json"
)
REGISTERED_LENGTHS = (15, 16)


def divisors(n: int) -> list[int]:
    small, large = [], []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            small.append(d)
            if d * d != n:
                large.append(n // d)
    return small + large[::-1]


def lcm(a: int, b: int) -> int:
    return a // gcd(a, b) * b


def crt_pair(r1: int, m1: int, r2: int, m2: int) -> tuple[int, int] | None:
    common = gcd(m1, m2)
    if (r2 - r1) % common:
        return None
    modulus = m1 // common * m2
    reduced = m2 // common
    if reduced == 1:
        return r1 % modulus, modulus
    t = (
        (r2 - r1)
        // common
        * pow(m1 // common, -1, reduced)
    ) % reduced
    return (r1 + m1 * t) % modulus, modulus


LOG_CACHE: dict[int, dict[str, object]] = {}


def prime_power_logs(p: int, exponent: int) -> dict[str, object]:
    pe = p**exponent
    if pe not in LOG_CACHE:
        group_order = (p - 1) * p ** (exponent - 1)
        generator = int(primitive_root(pe))
        x = int(discrete_log(pe, 2, generator))
        y = int(discrete_log(pe, 3, generator))
        assert pow(generator, x, pe) == 2 % pe
        assert pow(generator, y, pe) == 3 % pe
        group_factors = {
            int(q): int(a) for q, a in factorint(group_order).items()
        }
        assert __import__("math").prod(
            q**a for q, a in group_factors.items()
        ) == group_order
        assert all(isprime(q) for q in group_factors)
        assert all(
            pow(generator, group_order // q, pe) != 1 for q in group_factors
        )
        LOG_CACHE[pe] = {
            "p": p,
            "exponent": exponent,
            "modulus": pe,
            "group_order": group_order,
            "group_order_factors": group_factors,
            "primitive_root": generator,
            "log_2": x,
            "log_3": y,
        }
    return LOG_CACHE[pe]


def beta_and_c(
    modulus: int,
    factors: dict[int, int],
    delta: int,
    order2: int,
) -> tuple[int, int, list[dict[str, object]]]:
    local = [prime_power_logs(p, exponent) for p, exponent in factors.items()]
    for beta in divisors(delta):
        current: tuple[int, int] | None = (0, 1)
        for certificate in local:
            group_order = int(certificate["group_order"])
            x = int(certificate["log_2"])
            y = int(certificate["log_3"])
            common = gcd(x, group_order)
            rhs = (-beta * y) % group_order
            if rhs % common:
                current = None
                break
            reduced = group_order // common
            a0 = (
                (rhs // common)
                * pow(x // common, -1, reduced)
            ) % reduced
            assert current is not None
            current = crt_pair(current[0], current[1], a0, reduced)
            if current is None:
                break
        if current is not None:
            c = current[0] % order2
            assert pow(2, c, modulus) * pow(3, beta, modulus) % modulus == 1
            serialized = []
            for certificate in local:
                serialized.append(
                    {
                        key: (
                            {
                                str(q): a
                                for q, a in certificate[key].items()
                            }
                            if key == "group_order_factors"
                            else str(certificate[key])
                            if key
                            in {
                                "modulus",
                                "group_order",
                                "primitive_root",
                                "log_2",
                                "log_3",
                            }
                            else certificate[key]
                        )
                        for key in (
                            "p",
                            "exponent",
                            "modulus",
                            "group_order",
                            "group_order_factors",
                            "primitive_root",
                            "log_2",
                            "log_3",
                        )
                    }
                )
            return beta, c, serialized
    raise AssertionError("defining relation did not yield beta | Delta")


def nearest_integer(numerator: int, denominator: int) -> int:
    q, r = divmod(numerator, denominator)
    if 2 * r > denominator:
        q += 1
    return q


def norm2(vector: tuple[int, int]) -> int:
    return vector[0] ** 2 + vector[1] ** 2


def gauss_reduce(
    first: tuple[int, int], second: tuple[int, int]
) -> tuple[tuple[int, int], tuple[int, int]]:
    u, v = first, second
    if norm2(u) > norm2(v):
        u, v = v, u
    while True:
        quotient = nearest_integer(u[0] * v[0] + u[1] * v[1], norm2(u))
        candidate = (v[0] - quotient * u[0], v[1] - quotient * u[1])
        if norm2(candidate) >= norm2(u):
            # Standard two-dimensional Gauss conditions.
            assert 2 * abs(u[0] * candidate[0] + u[1] * candidate[1]) <= norm2(u)
            return u, candidate
        u, v = candidate, u


def collinear(u: tuple[int, int], v: tuple[int, int]) -> bool:
    return u[0] * v[1] == u[1] * v[0]


def count_min(q: int, delta: int, exponent_sum: int) -> tuple[int, int]:
    best: int | None = None
    best_k = 0
    k = 1
    while True:
        denominator = 1 << (k * exponent_sum)
        count = (1 << (k * delta)) * ((q + denominator - 1) // denominator)
        if best is None or count < best:
            best, best_k = count, k
        if denominator >= q:
            assert best is not None
            return best, best_k
        k += 1


def ord_3_power_of_2S(r: int, exponent_sum: int) -> int:
    if r == 0:
        return 1
    sigma = 0
    work = exponent_sum
    while work % 3 == 0:
        sigma += 1
        work //= 3
    return (2 // gcd(2, exponent_sum)) * 3 ** max(0, r - 1 - sigma)


def lambda_3_power(r: int) -> int:
    return 1 if r == 0 else 2 * 3 ** (r - 1)


def analyze_row(source: dict[str, object]) -> dict[str, object]:
    modulus = int(source["M"])
    delta = int(source["D"])
    exponent_sum = int(source["S"])
    factors = {int(p): int(a) for p, a in source["factorM"].items()}
    assert all(isprime(p) for p in factors)
    assert modulus == __import__("math").prod(p**a for p, a in factors.items())
    order2 = int(source["ord2"])
    omega = int(source["omega"])
    lambda_m = int(source["lam"])
    beta, c, log_certificates = beta_and_c(
        modulus, factors, delta, order2
    )
    basis0 = (order2, 0)
    basis1 = (c, beta)
    reduced0, reduced1 = gauss_reduce(basis0, basis1)
    determinant = abs(
        reduced0[0] * reduced1[1] - reduced0[1] * reduced1[0]
    )
    assert determinant == order2 * beta
    defining = (exponent_sum, -delta)
    assert pow(2, exponent_sum, modulus) == pow(3, delta, modulus)
    assert (
        defining[0] * basis1[1] - defining[1] * basis1[0]
    ) % determinant == 0
    assert (
        defining[0] * basis0[1] - defining[1] * basis0[0]
    ) % determinant == 0

    lambda1_sq = norm2(reduced0)
    lambda2_sq = norm2(reduced1)
    assert lambda1_sq <= lambda2_sq
    lambda1_on_line = collinear(reduced0, defining)
    if lambda1_on_line:
        off_line = reduced1
    else:
        off_line = reduced0
    off_line_sq = norm2(off_line)
    short_kill = exponent_sum**2 * off_line_sq <= 1 << (2 * delta)

    actual_failures = []
    certificate_failures = []
    point_rows = []
    for r in range(int(source["r0"])):
        q = modulus * 3**r
        count, k = count_min(q, delta, exponent_sum)
        order_q = lcm(omega, ord_3_power_of_2S(r, exponent_sum))
        lambda_q = lcm(lambda_m, lambda_3_power(r))
        actual_holds = count < order_q
        certificate_holds = lambda_q > count
        if not actual_holds:
            actual_failures.append(r)
        if not certificate_holds:
            certificate_failures.append(r)
        point_rows.append(
            {
                "r": r,
                "count": str(count),
                "k": k,
                "order": str(order_q),
                "lambda": str(lambda_q),
                "actual_holds": actual_holds,
                "certificate_holds": certificate_holds,
            }
        )
    assert actual_failures == source["failing_r"]
    class_actual_loses = bool(actual_failures)
    class_certificate_carves = bool(certificate_failures)
    return {
        "L": int(source["L"]),
        "K": int(source["K"]),
        "D": delta,
        "S": exponent_sum,
        "G": int(source["G"]),
        "M": str(modulus),
        "sample": source["sample"],
        "necklaces": int(source["necklaces"]),
        "rotations": int(source["rotations"]),
        "factorM": source["factorM"],
        "order2": str(order2),
        "beta": beta,
        "c": str(c),
        "prime_power_log_certificates": log_certificates,
        "determinant_pair_subgroup": str(determinant),
        "defining_vector": list(defining),
        "gauss_basis": [list(reduced0), list(reduced1)],
        "lambda1_sq": str(lambda1_sq),
        "lambda2_sq": str(lambda2_sq),
        "lambda1_on_defining_line": lambda1_on_line,
        "shortest_off_line_vector": list(off_line),
        "shortest_off_line_norm_sq": str(off_line_sq),
        "registered_threshold_comparison": (
            f"S^2*norm2 {'<=' if short_kill else '>'} 2^(2D)"
        ),
        "registered_short_relation_kill": short_kill,
        "r0": int(source["r0"]),
        "actual_failure_r": actual_failures,
        "certificate_failure_r": certificate_failures,
        "class_actual_loses": class_actual_loses,
        "class_certificate_carves": class_certificate_carves,
        "class_exact_isolation": class_actual_loses == class_certificate_carves,
        "point_rows": point_rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--progress", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    source_bytes = SOURCE.read_bytes()
    all_rows = json.loads(source_bytes)
    selected = [row for row in all_rows if int(row["L"]) in REGISTERED_LENGTHS]
    assert selected and {int(row["L"]) for row in selected} == set(REGISTERED_LENGTHS)
    completed = []
    args.progress.write_text("")
    for index, source in enumerate(selected, 1):
        row = analyze_row(source)
        completed.append(row)
        line = {
            key: row[key]
            for key in (
                "L",
                "K",
                "G",
                "M",
                "necklaces",
                "lambda1_sq",
                "lambda2_sq",
                "lambda1_on_defining_line",
                "registered_short_relation_kill",
                "actual_failure_r",
                "certificate_failure_r",
                "class_exact_isolation",
            )
        }
        with args.progress.open("a") as handle:
            handle.write(json.dumps(line, sort_keys=True) + "\n")
        print(f"ROW {index}/{len(selected)} " + json.dumps(line, sort_keys=True), flush=True)

    short = [row for row in completed if row["registered_short_relation_kill"]]
    mismatch = [row for row in completed if not row["class_exact_isolation"]]
    result = {
        "probe": "period_15_16_relation_desert_and_lambda_carveout",
        "source": str(SOURCE.relative_to(ROOT)),
        "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "registered_lengths": list(REGISTERED_LENGTHS),
        "reduced_conductor_classes": len(completed),
        "necklace_classes_represented": sum(row["necklaces"] for row in completed),
        "rotations_represented": sum(row["rotations"] for row in completed),
        "rows": completed,
        "short_relation_kill_count": len(short),
        "short_relation_kill_keys": [
            [row["L"], row["K"], row["G"], row["M"]] for row in short
        ],
        "relation_desert_survives_registered_constant_one_probe": not short,
        "carveout_class_mismatch_count": len(mismatch),
        "carveout_class_mismatch_keys": [
            [row["L"], row["K"], row["G"], row["M"]] for row in mismatch
        ],
        "lambda_carveout_exact_isolation_as_sharpened": not mismatch,
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        "RESULT "
        + json.dumps(
            {
                key: result[key]
                for key in (
                    "reduced_conductor_classes",
                    "necklace_classes_represented",
                    "short_relation_kill_count",
                    "relation_desert_survives_registered_constant_one_probe",
                    "carveout_class_mismatch_count",
                    "lambda_carveout_exact_isolation_as_sharpened",
                    "elapsed_seconds",
                )
            },
            sort_keys=True,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
