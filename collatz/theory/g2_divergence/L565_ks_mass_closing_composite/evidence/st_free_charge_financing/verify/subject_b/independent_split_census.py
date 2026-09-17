#!/usr/bin/env python3
"""Reverse-graph reproduction of L565's j=10/12/14 split census.

The author's probe walks each exit forward.  This verifier instead builds the
finite reverse Syracuse graph on odd values below 2^(j+1), starts at each
possible return in B_j, and traverses predecessors until it reaches an exit in
B_j.  Thus the enumeration direction and primitive are independent of the
author's per-exit orbit walk.  All verdict-bearing arithmetic is integral.
"""

from __future__ import annotations

from collections import defaultdict


LEVELS = (10, 12, 14)
EXPECTED = {
    10: {
        "returned": 103,
        "A": (46, 8, 38, 578),
        "B": (43, 5, 38, 578),
    },
    12: {
        "returned": 251,
        "A": (16, 16, 0, 0),
        "B": (10, 10, 0, 0),
    },
    14: {
        "returned": 1088,
        "A": (103, 86, 17, 217),
        "B": (87, 70, 17, 217),
    },
}


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def syracuse_odd(n: int) -> tuple[int, int]:
    t = 3 * n + 1
    a = v2(t)
    return t >> a, a


def reverse_windows(j: int) -> list[dict[str, object]]:
    """Enumerate first-return windows by reverse predecessor traversal."""

    lo, hi = 1 << j, 1 << (j + 1)
    predecessors: dict[int, list[tuple[int, int]]] = defaultdict(list)

    # Build a reverse adjacency structure once, rather than walking any exit.
    for u in range(1, hi, 2):
        successor, valuation = syracuse_odd(u)
        if successor < hi:
            predecessors[successor].append((u, valuation))

    rows: list[dict[str, object]] = []
    reached_low: set[int] = set()

    for returned in range(lo + 1, hi, 2):
        # path is in forward order from the current vertex through the return;
        # valuations are the corresponding edge valuations after a predecessor
        # is prepended.
        stack: list[tuple[int, tuple[int, ...], tuple[int, ...]]] = [
            (returned, (returned,), ())
        ]
        while stack:
            current, path, later_valuations = stack.pop()
            for predecessor, valuation in predecessors.get(current, ()):
                if lo < predecessor < hi:
                    # A direct B_j -> B_j edge is not a down-exit.  Once current
                    # is below lo, however, this is exactly the unique exit that
                    # starts the first-return window represented by path.
                    if current >= lo:
                        continue
                    valuations = (valuation,) + later_valuations
                    assert len(valuations) == len(path)
                    levels = tuple(value.bit_length() - 1 for value in path)
                    chain = 1 + sum(
                        left != right for left, right in zip(levels, levels[1:])
                    )
                    exponent = j - (j**4 - 1).bit_length()
                    dip_floor = None if exponent < 0 else 1 << exponent
                    interior = path[:-1]
                    nondipping = dip_floor is None or all(
                        value >= dip_floor for value in interior
                    )
                    rows.append(
                        {
                            "exit": predecessor,
                            "return": returned,
                            "gap": len(path),
                            "E": sum(valuations),
                            "chain": chain,
                            "nondipping": nondipping,
                            "values": path,
                        }
                    )
                elif predecessor < lo:
                    # The 1-cycle cannot lead to a return in B_j; do not recurse
                    # around it.  Every other reached low vertex has a unique
                    # forward return, so seeing it twice would expose a bug in
                    # the reverse construction.
                    if predecessor == 1:
                        continue
                    assert predecessor not in reached_low, (j, predecessor)
                    reached_low.add(predecessor)
                    stack.append(
                        (
                            predecessor,
                            (predecessor,) + path,
                            (valuation,) + later_valuations,
                        )
                    )

    rows.sort(key=lambda row: int(row["exit"]))
    assert len({int(row["exit"]) for row in rows}) == len(rows)
    return rows


def summarize(j: int, rows: list[dict[str, object]]) -> dict[str, tuple[int, int, int, int]]:
    predicates = {
        "A": lambda gap: 10_000 * gap > 6_637 * j,
        "B": lambda gap: gap > (6_637 * j + 9_999) // 10_000,
    }
    result: dict[str, tuple[int, int, int, int]] = {}
    high_sets: dict[str, set[int]] = {}
    for name, predicate in predicates.items():
        qualified = [
            row
            for row in rows
            if bool(row["nondipping"]) and predicate(int(row["gap"]))
        ]
        high = [row for row in qualified if 100 * int(row["chain"]) > 66 * j + 100]
        low = [row for row in qualified if 100 * int(row["chain"]) <= 66 * j + 100]
        assert len(low) + len(high) == len(qualified)
        assert {int(row["exit"]) for row in low}.isdisjoint(
            {int(row["exit"]) for row in high}
        )
        high_sets[name] = {int(row["exit"]) for row in high}
        result[name] = (
            len(qualified),
            len(low),
            len(high),
            sum(int(row["chain"]) for row in high),
        )
    assert high_sets["A"] == high_sets["B"]
    return result


def validate_observation(j: int, returned: int, summary: dict[str, tuple[int, int, int, int]]) -> None:
    expected = EXPECTED[j]
    assert returned == expected["returned"], (j, returned, expected["returned"])
    assert summary["A"] == expected["A"], (j, "A", summary["A"], expected["A"])
    assert summary["B"] == expected["B"], (j, "B", summary["B"], expected["B"])


def main() -> None:
    all_rows: dict[int, list[dict[str, object]]] = {}
    for j in LEVELS:
        rows = reverse_windows(j)
        summary = summarize(j, rows)
        validate_observation(j, len(rows), summary)
        all_rows[j] = rows
        print(f"j={j} returned={len(rows)} A={summary['A']} B={summary['B']}")

    witness = next(row for row in all_rows[10] if row["exit"] == 1029)
    witness_tuple = tuple(int(witness[key]) for key in ("exit", "return", "gap", "E", "chain"))
    assert witness_tuple == (1029, 1079, 29, 46, 18)
    assert 100 * int(witness["chain"]) > 66 * 10 + 100
    print(f"witness(j=10)={witness_tuple}")

    # Sensitivity test: one-unit corruption of a filed HIGH weight must be
    # rejected.  If this does not fail, the census leg is decorative.
    tampered = summarize(10, all_rows[10]).copy()
    q, low, high, weight = tampered["A"]
    tampered["A"] = (q, low, high, weight - 1)
    try:
        validate_observation(10, len(all_rows[10]), tampered)
    except AssertionError:
        print("negative_control=REJECTED (A high weight 578 -> 577)")
    else:
        raise AssertionError("negative control was not rejected")

    print("INDEPENDENT REVERSE CENSUS PASS")


if __name__ == "__main__":
    main()
