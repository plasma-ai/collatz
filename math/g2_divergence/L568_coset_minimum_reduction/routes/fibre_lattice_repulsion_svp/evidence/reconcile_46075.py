#!/usr/bin/env python3
"""Exact direct-count and common-translation reconciliation at q=46075."""

from __future__ import annotations

import argparse
import itertools
import json
import time
from pathlib import Path


HERE = Path(__file__).resolve().parent


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--max-words", type=int, required=True)
    p.add_argument("--max-translations", type=int, required=True)
    p.add_argument("--timeout", type=float, required=True)
    return p.parse_args()


def main() -> int:
    args = parse_args()
    start = time.monotonic()
    source = json.loads((HERE / "svp_verdict.json").read_text())
    row = next(r for r in source["rows"] if r["name"] == "order_table_46075_r0")
    assert row["status"] == "short-vector-found"
    widths = row["widths"]
    exponents = row["exponents"]
    x = row["x"]
    q, modulus, u, nu = row["q"], row["N"], row["u"], row["nu"]
    total_words = 1
    total_translations = 1
    for width, xi in zip(widths, x):
        total_words *= width
        total_translations *= width - abs(xi)
    assert total_words == 4_194_304
    assert total_translations == 186_624
    if total_words > args.max_words or total_translations > args.max_translations:
        raise SystemExit("pre-registered enumeration cap too small")

    def deadline_check(counter: int) -> None:
        if counter % 65536 == 0 and time.monotonic() - start > args.timeout:
            partial = {
                "complete": False,
                "reason": "timeout",
                "counter": counter,
                "timeout_seconds": args.timeout,
            }
            (HERE / "reconcile_46075.json").write_text(
                json.dumps(partial, indent=2, sort_keys=True) + "\n"
            )
            raise TimeoutError("bounded reconciliation timed out")

    powers = [1 << e for e in exponents]
    v2 = 0
    for counter, digits in enumerate(itertools.product(*(range(w) for w in widths)), 1):
        a = sum(d * p for d, p in zip(digits, powers))
        residue = (u * a) % modulus
        v2 += 0 < residue < q
        deadline_check(counter)

    pos = [max(t, 0) for t in x]
    neg = [max(-t, 0) for t in x]
    tally = {"neither": 0, "a_only": 0, "b_only": 0, "both": 0}
    fibre_endpoints: set[int] = set()
    min_circular_distance = modulus
    displacement_failures = 0
    ranges = [range(w - abs(t)) for w, t in zip(widths, x)]
    for counter, common in enumerate(itertools.product(*ranges), 1):
        a = sum((c + p) * power for c, p, power in zip(common, pos, powers))
        b = sum((c + n) * power for c, n, power in zip(common, neg, powers))
        ra, rb = (u * a) % modulus, (u * b) % modulus
        centered = (ra - rb) % modulus
        if centered > modulus // 2:
            centered -= modulus
        displacement_failures += centered != nu
        ina, inb = 0 < ra < q, 0 < rb < q
        key = "both" if ina and inb else "a_only" if ina else "b_only" if inb else "neither"
        tally[key] += 1
        if ina:
            fibre_endpoints.add(a)
        if inb:
            fibre_endpoints.add(b)
        min_circular_distance = min(
            min_circular_distance,
            ra,
            modulus - ra,
            rb,
            modulus - rb,
        )
        deadline_check(counter)

    result = {
        "complete": True,
        "row": row["name"],
        "enumeration_bounds": {
            "max_words": args.max_words,
            "max_translations": args.max_translations,
            "timeout_seconds": args.timeout,
        },
        "words_enumerated": total_words,
        "translations_enumerated": total_translations,
        "direct_V2": v2,
        "naive_density_numerator": q,
        "naive_density_denominator": 2 ** (2 * row["L"]),
        "direct_count_at_or_below_naive": v2 * 2 ** (2 * row["L"]) <= q,
        "translation_tally": tally,
        "unique_fibre_endpoints_in_translation_family": len(fibre_endpoints),
        "displacement_failures": displacement_failures,
        "minimum_endpoint_circular_distance_from_zero": min_circular_distance,
        "elapsed_seconds": time.monotonic() - start,
    }
    assert v2 == 10
    assert result["direct_count_at_or_below_naive"]
    assert sum(tally.values()) == total_translations
    assert displacement_failures == 0
    (HERE / "reconcile_46075.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n"
    )
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
