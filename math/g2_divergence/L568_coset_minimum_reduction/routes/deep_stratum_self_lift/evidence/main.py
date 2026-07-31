#!/usr/bin/env python3
"""PR-3: exact exhaustive DSL and shallow-ambiguity probe.

This is the survey report's Section 6 predicate, extended only to serialize
all pre-registered sharpness counts.  Standard library and exact integers.
"""

import argparse
import json
import math
from collections import defaultdict


def rung(A: int, K: int) -> tuple[int, int, int]:
    D = abs(2**A - 3**K)
    Q, S = divmod(2**A, D)
    return D, Q, S


def cyclic_consecutive(xs: list[int], M: int) -> bool:
    """Whether a nonempty sorted subset is one cyclic interval."""
    if len(xs) <= 1:
        return True
    breaks = 0
    for a, b in zip(xs, xs[1:]):
        if b != a + 1:
            breaks += 1
    if (xs[0] - xs[-1]) % M != 1:
        breaks += 1
    return breaks <= 1


def multiplicity(xs: list[int], v: int) -> int:
    modulus = 1 << v
    return sum(1 for x in xs if (x + 1) % modulus == 0)


def check_rung_local(A: int, K: int, deep_v: int) -> dict:
    D, Q, S = rung(A, K)
    M = 1 << A
    fib: dict[int, list[int]] = defaultdict(list)
    observable_ok = True
    for x in range(M):
        xh = (D * x) % M
        r = xh % D
        fib[r].append(x)
        if (A, K) == (19, 12):
            observable_ok &= r == (-pow(3, K, D) * ((D * x) // M)) % D
    assert len(fib) == D
    ellmax = max(map(len, fib.values()))
    assert ellmax <= Q + 1
    assert all(cyclic_consecutive(xs, M) for xs in fib.values())
    vmin = math.ceil(math.log2(ellmax))
    worst_by_v = {}
    for v in sorted({vmin, deep_v}):
        worst = max(multiplicity(xs, v) for xs in fib.values())
        assert worst <= 1
        worst_by_v[str(v)] = worst
    lowered_v = vmin - 1
    lowered_double_fibers = sum(multiplicity(xs, lowered_v) >= 2 for xs in fib.values())
    shallow_v2_double_fibers = sum(multiplicity(xs, 2) >= 2 for xs in fib.values())
    return {
        "A": A,
        "K": K,
        "states": M,
        "fibers": len(fib),
        "D": D,
        "Q": Q,
        "remainder_2A_mod_D": S,
        "ell_max": ellmax,
        "v_min": vmin,
        "deep_v": deep_v,
        "worst_by_v": worst_by_v,
        "lowered_v": lowered_v,
        "lowered_double_fibers": lowered_double_fibers,
        "shallow_v2_double_fibers": shallow_v2_double_fibers,
        "all_fibers_cyclic_consecutive": True,
        "observable_identity": observable_ok,
    }


def check_joint_prefix() -> dict:
    rungs = [(5, 3), (8, 5), (19, 12)]
    M = 1 << 19
    fib: dict[tuple[int, ...], list[int]] = defaultdict(list)
    for x in range(M):
        key = tuple(
            ((abs(2**A - 3**K) * (x % (1 << A))) % (1 << A))
            % abs(2**A - 3**K)
            for A, K in rungs
        )
        fib[key].append(x)
    max_fiber = max(map(len, fib.values()))
    depth3_max = max(multiplicity(xs, 3) for xs in fib.values())
    depth2_double = sum(multiplicity(xs, 2) >= 2 for xs in fib.values())
    assert max_fiber == 7
    assert depth3_max == 1
    return {
        "rungs": [list(r) for r in rungs],
        "states": M,
        "fibers": len(fib),
        "max_fiber": max_fiber,
        "depth3_max_multiplicity": depth3_max,
        "depth2_double_fibers": depth2_double,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default=None)
    args = ap.parse_args()
    local = [check_rung_local(8, 5, 5), check_rung_local(19, 12, 11)]
    joint = check_joint_prefix()
    assert [r["lowered_double_fibers"] for r in local] == [3, 1039]
    assert local[1]["shallow_v2_double_fibers"] == 7153
    assert joint["depth2_double_fibers"] == 36788
    payload = {
        "probe": "PR-3 DSL exhaustive state spaces",
        "arithmetic": "exact Python integers",
        "local": local,
        "joint": joint,
        "all_pass": True,
    }
    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2, sort_keys=True)
            fh.write("\n")
    print("PASS: DSL exhaustive; joint max 7, depth-3 max 1; sharpness 3/1039/36788; all 7153 local fibers shallow-ambiguous")


if __name__ == "__main__":
    main()
