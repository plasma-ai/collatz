#!/usr/bin/env python3
"""Exact finite probe of the even-(11,17) cyclotomic tower.

Only m=7 or m=8 is accepted.  Banked, independently produced
factorizations are reused after exact multiplication checks; the one new
cyclotomic part is factored in a child process with a wall-clock guard.
"""

from __future__ import annotations

import argparse
import json
import math
import multiprocessing as mp
from math import gcd
from pathlib import Path
import time

from sympy import Symbol, cyclotomic_poly, factorint, isprime


ROOT = Path(__file__).resolve().parents[5]
BANK = (
    ROOT
    / ".fractal/main.collatz.g2p.scout/tmp/survey/order_import/scratch03"
)
ALLOWED_M = {7, 8}


def factor_worker(value: int, queue: mp.Queue) -> None:
    try:
        queue.put(("ok", {int(p): int(a) for p, a in factorint(value).items()}))
    except BaseException as exc:  # child boundary: serialize the defect
        queue.put(("error", repr(exc)))


def guarded_factor(value: int, seconds: int) -> tuple[dict[int, int] | None, str]:
    ctx = mp.get_context("fork")
    queue = ctx.Queue()
    proc = ctx.Process(target=factor_worker, args=(value, queue))
    proc.start()
    proc.join(seconds)
    if proc.is_alive():
        proc.terminate()
        proc.join()
        return None, f"timeout>{seconds}s"
    if queue.empty():
        return None, f"worker-exit-{proc.exitcode}-without-result"
    tag, payload = queue.get()
    if tag != "ok":
        return None, str(payload)
    factors = payload
    product = math.prod(p**a for p, a in factors.items())
    if product != value:
        return None, "factor-product-mismatch"
    if not all(isprime(p) for p in factors):
        return None, "nonprime-factor-returned"
    return factors, "fresh"


def cyclotomic_part(e: int, x: int, y: int) -> int:
    t = Symbol("t")
    poly = cyclotomic_poly(e, t).as_poly(t)
    degree = poly.degree()
    return sum(
        int(poly.nth(i)) * x**i * y ** (degree - i)
        for i in range(degree + 1)
    )


def banked_factorizations() -> dict[int, dict[int, int]]:
    cache: dict[int, dict[int, int]] = {}
    for filename in (
        "s2_family.json",
        "s2b_extra.json",
        "s2c_1117.json",
        "s2d_1117x12.json",
    ):
        for row in json.loads((BANK / filename).read_text()):
            if (row.get("D0"), row.get("S0")) != (11, 17):
                continue
            for part in row.get("parts", {}).values():
                factors_raw = part.get("factors")
                if not factors_raw:
                    continue
                value = int(part["size"])
                factors = {int(p): int(a) for p, a in factors_raw.items()}
                assert math.prod(p**a for p, a in factors.items()) == value
                assert all(isprime(p) for p in factors)
                cache[value] = factors
    return cache


def exact_factor(
    value: int, bank: dict[int, dict[int, int]], seconds: int
) -> tuple[dict[int, int] | None, str]:
    if value in bank:
        return bank[value], "banked+rechecked"
    return guarded_factor(value, seconds)


def merge_factorizations(
    total: int, part_factors: list[dict[int, int]]
) -> dict[int, int]:
    merged: dict[int, int] = {}
    for factors in part_factors:
        for p, a in factors.items():
            merged[p] = merged.get(p, 0) + a
    assert math.prod(p**a for p, a in merged.items()) == total
    return merged


def order_prime_power(
    base: int, p: int, exponent: int, seconds: int
) -> tuple[int | None, str]:
    pm1_fac, source = guarded_factor(p - 1, seconds)
    if pm1_fac is None:
        return None, f"p-1 factor failed: {source}"
    group_order = (p - 1) * p ** (exponent - 1)
    order = group_order
    candidates = dict(pm1_fac)
    if exponent > 1:
        candidates[p] = candidates.get(p, 0) + exponent - 1
    modulus = p**exponent
    for q in candidates:
        while order % q == 0 and pow(base, order // q, modulus) == 1:
            order //= q
    assert pow(base, order, modulus) == 1
    return order, "exact"


def v3(value: int) -> int:
    answer = 0
    while value % 3 == 0:
        value //= 3
        answer += 1
    return answer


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


def longest_consecutive(values: list[int]) -> tuple[int, list[int]]:
    if not values:
        return 0, []
    best = current = [values[0]]
    for value in values[1:]:
        if value == current[-1] + 1:
            current.append(value)
        else:
            if len(current) > len(best):
                best = current
            current = [value]
    if len(current) > len(best):
        best = current
    return len(best), best


def analyze(m: int, seconds: int) -> dict[str, object]:
    started = time.monotonic()
    n = 2 * m
    delta, exponent_sum = 22 * m, 34 * m
    difference = exponent_sum - delta
    x, y = 3**11, 2**17
    conductor = 3**delta - 2**exponent_sum
    divisors = [e for e in range(1, n + 1) if n % e == 0]
    bank = banked_factorizations()
    part_rows = []
    complete_parts: list[dict[int, int]] = []
    product = 1
    for e in divisors:
        value = cyclotomic_part(e, x, y)
        product *= value
        fac, source = exact_factor(value, bank, seconds)
        part_rows.append(
            {
                "e": e,
                "value": str(value),
                "digits": len(str(value)),
                "source": source,
                "factors": (
                    {str(p): a for p, a in sorted(fac.items())}
                    if fac is not None
                    else None
                ),
            }
        )
        if fac is None:
            return {
                "probe": "even_11_17_tower",
                "m": m,
                "n": n,
                "D": delta,
                "S": exponent_sum,
                "registered_r_stop": 3 * difference + 40,
                "parts": part_rows,
                "complete_factorization": False,
                "persistence_as_sharpened": None,
                "elapsed_seconds": time.monotonic() - started,
            }
        complete_parts.append(fac)
    assert product == conductor
    factors = merge_factorizations(conductor, complete_parts)

    orders = []
    per_prime = []
    base = 2**exponent_sum
    for p, a in sorted(factors.items()):
        order, source = order_prime_power(base, p, a, seconds)
        per_prime.append(
            {
                "p": str(p),
                "a": a,
                "order_2S": str(order) if order is not None else None,
                "source": source,
            }
        )
        if order is None:
            return {
                "probe": "even_11_17_tower",
                "m": m,
                "n": n,
                "D": delta,
                "S": exponent_sum,
                "registered_r_stop": 3 * difference + 40,
                "parts": part_rows,
                "factorization": {str(p): a for p, a in sorted(factors.items())},
                "complete_factorization": True,
                "complete_order": False,
                "per_prime": per_prime,
                "persistence_as_sharpened": None,
                "elapsed_seconds": time.monotonic() - started,
            }
        orders.append(order)

    omega = 1
    for order in orders:
        omega = omega * order // gcd(omega, order)
    assert pow(base, omega, conductor) == 1
    sigma = v3(exponent_sum)
    a3 = v3(omega)
    r_stop = 3 * difference + 40
    failures = []
    rows = []
    for r in range(r_stop):
        q = conductor * 3**r
        order_3r = (
            1
            if r == 0
            else (2 // gcd(2, exponent_sum))
            * 3 ** max(0, r - 1 - sigma)
        )
        order_q = omega * order_3r // gcd(omega, order_3r)
        count, k = count_min(q, delta, exponent_sum)
        failed = count >= order_q
        if failed:
            failures.append(r)
        rows.append(
            {
                "r": r,
                "count": str(count),
                "k": k,
                "order": str(order_q),
                "failed": failed,
            }
        )
    run_length, run = longest_consecutive(failures)
    pin_lower = 1 << max(0, delta - 16)
    pin_upper = 1 << (delta + 16)
    pinned = pin_lower <= omega <= pin_upper
    linear_required = (delta + 3) // 4
    linear = run_length >= linear_required
    return {
        "probe": "even_11_17_tower",
        "m": m,
        "n": n,
        "D": delta,
        "S": exponent_sum,
        "L": difference,
        "conductor": str(conductor),
        "conductor_digits": len(str(conductor)),
        "registered_r_stop": r_stop,
        "parts": part_rows,
        "factorization": {str(p): a for p, a in sorted(factors.items())},
        "complete_factorization": True,
        "complete_order": True,
        "per_prime": per_prime,
        "omega": str(omega),
        "v3_omega": a3,
        "order_pin_exact_bounds": [str(pin_lower), str(pin_upper)],
        "order_pinned_as_sharpened": pinned,
        "failure_r": failures,
        "longest_failure_run": run,
        "longest_failure_run_length": run_length,
        "linear_run_required": linear_required,
        "linear_failure_window_as_sharpened": linear,
        "persistence_as_sharpened": pinned and linear,
        "r_rows": rows,
        "elapsed_seconds": time.monotonic() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--m", type=int, required=True)
    parser.add_argument("--part-timeout", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.m not in ALLOWED_M or args.part_timeout <= 0:
        raise SystemExit("REGISTERED-DOMAIN GUARD: m in {7,8}, timeout > 0")
    result = analyze(args.m, args.part_timeout)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    digest = {
        key: result.get(key)
        for key in (
            "m",
            "D",
            "S",
            "complete_factorization",
            "complete_order",
            "omega",
            "order_pinned_as_sharpened",
            "longest_failure_run",
            "longest_failure_run_length",
            "linear_run_required",
            "linear_failure_window_as_sharpened",
            "persistence_as_sharpened",
            "elapsed_seconds",
        )
    }
    print("RESULT " + json.dumps(digest, sort_keys=True), flush=True)
    if result.get("persistence_as_sharpened") is None:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
