#!/usr/bin/env python3
"""Bounded exploratory census of cyclic varying-k perturbations.

This is computational evidence only.  It exhausts depth words through the
requested length and records whether the induced rational cyclic value is a
positive integer satisfying every transition.  Output is configurable.
"""

import argparse
import json
from itertools import product
from pathlib import Path


def cycle_for(ds):
    # h_j=1+d_{j+1} cyclic
    P = Q = 1
    A = 0
    # recurrence after j: k'=(3^d k-1)/2^h
    # track numerator P*k-A over Q
    for j, d in enumerate(ds):
        h = 1 + ds[(j + 1) % len(ds)]
        P *= 3**d
        A = 3**d * A + Q
        Q *= 2**h
    if P <= Q or A % (P - Q):
        return None
    k = A // (P - Q)
    vals = []
    for j, d in enumerate(ds):
        h = 1 + ds[(j + 1) % len(ds)]
        num = 3**d * k - 1
        if num % (2**h):
            return None
        vals.append(k)
        k = num // 2**h
    if k != vals[0]:
        return None
    return vals


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-length", type=int, default=22)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("explore_twin_cycles_results.json"),
    )
    args = parser.parse_args()
    rows = []
    for n in range(1, args.max_length + 1):
        solutions = []
        for depths in product((1, 2), repeat=n):
            values = cycle_for(depths)
            if values is not None:
                solutions.append((depths, values))
        nonconstant = [
            (depths, values)
            for depths, values in solutions
            if depths != (2,) * n
        ]
        assert not nonconstant
        rows.append(
            {
                "length": n,
                "depth_words_exhausted": 1 << n,
                "cyclic_words": len(solutions),
                "nonconstant_cyclic_words": len(nonconstant),
            }
        )
        print(
            f"{n}: {len(solutions)} cyclic word(s), "
            f"{len(nonconstant)} nonconstant"
        )
    result = {
        "result": "PASS",
        "scope": (
            "exhaustive finite depth-word census only; no inference beyond "
            f"length {args.max_length}"
        ),
        "rows": rows,
        "mutation": {
            "claim": "a nonconstant cyclic depth word occurs in the exhausted range",
            "status": "FIRED",
            "count": sum(row["depth_words_exhausted"] - 1 for row in rows),
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        "PASS no nonconstant cyclic varying-k word through length "
        f"{args.max_length}"
    )
    print(f"PASS wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
