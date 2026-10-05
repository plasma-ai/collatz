#!/usr/bin/env python3
"""Reverse-graph reproduction of sampled extended-census levels."""

from collections import defaultdict


EXPECTED = {
    16: {"windows": 4478, "minimum": 703,
         "A": (474, 9814, 31, 188), "B": (414, 9154, 31, 188)},
    18: {"windows": 17718, "minimum": 1819,
         "A": (1496, 29843, 29, 506), "B": (1278, 27227, 29, 506)},
    20: {"windows": 70710, "minimum": 4255,
         "A": (4390, 91997, 41, 1086), "B": (3788, 83569, 41, 1086)},
}


def odd_step(n: int) -> tuple[int, int]:
    t = 3 * n + 1
    v = (t & -t).bit_length() - 1
    return t >> v, v


def reverse_rows(j: int):
    lo, hi = 1 << j, 1 << (j + 1)
    pred = defaultdict(list)
    for u in range(1, hi, 2):
        v, a = odd_step(u)
        if v < hi:
            pred[v].append((u, a))
    rows = []
    reached = set()
    for ret in range(lo + 1, hi, 2):
        stack = [(ret, (ret,))]
        while stack:
            cur, path = stack.pop()
            for pre, _ in pred.get(cur, ()):
                if lo < pre < hi:
                    if cur >= lo:
                        continue
                    levels = tuple(x.bit_length() - 1 for x in path)
                    chain = 1 + sum(a != b for a, b in zip(levels, levels[1:]))
                    interior = path[:-1]
                    rows.append((pre, len(path), chain, min(interior) if interior else None))
                elif pre < lo and pre != 1:
                    assert pre not in reached
                    reached.add(pre)
                    stack.append((pre, (pre,) + path))
    assert len(rows) == len({r[0] for r in rows})
    return rows


def summary(rows, j, proxy):
    if proxy == "A":
        selected = [r for r in rows if 10000 * r[1] > 6637 * j]
    else:
        threshold = (6637 * j + 9999) // 10000
        selected = [r for r in rows if r[1] > threshold]
    return (len(selected), sum(r[1] for r in selected),
            max(r[2] for r in selected),
            sum(100 * r[2] > 66 * j + 100 for r in selected))


def main() -> None:
    for j, expected in EXPECTED.items():
        rows = reverse_rows(j)
        minimum = min(r[3] for r in rows if r[3] is not None)
        assert len(rows) == expected["windows"]
        assert minimum == expected["minimum"]
        assert summary(rows, j, "A") == expected["A"]
        assert summary(rows, j, "B") == expected["B"]
        print(f"j={j} reverse_windows={len(rows)} min={minimum} A={summary(rows,j,'A')} B={summary(rows,j,'B')}")
    # A one-count mutation must fail the fixed observation.
    bad = dict(EXPECTED[20]); bad["windows"] += 1
    assert len(reverse_rows(20)) != bad["windows"]
    print("negative_control=REJECTED (j=20 windows +1)")
    print("INDEPENDENT REVERSE SAMPLE PASS")


if __name__ == "__main__":
    main()
