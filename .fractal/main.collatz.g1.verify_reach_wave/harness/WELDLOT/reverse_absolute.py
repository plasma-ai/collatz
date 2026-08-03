#!/usr/bin/env python3
"""Independent reverse-tree reproduction using explicit forward score scans.

The author's enumerator propagates D3 values recursively.  This oracle stores
only the exact forward-parent relation.  Whenever an anchor guard or freeze
hypothesis is decided, it walks the full path forward to the fixed root and
takes the maximum of the absolute score list, adjoining a separately computed
root-future maximum.  No D3 value or lower register is propagated over a
reverse edge.
"""

from __future__ import annotations

import argparse

ROOT = 873_957_452_025_164_307_455
V = 26


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    return (x & -x).bit_length() - 1


def direct_root_profile(root: int) -> dict[int, int]:
    values = [root]
    while values[-1] != 1:
        values.append(T(values[-1]))
        require(len(values) <= 2_000_000, "root orbit cap")
    d3 = [0] * len(values)
    d3[-1] = 3
    for j in range(len(values) - 2, -1, -1):
        d3[j] = max(3 * v2(values[j] + 1), d3[j + 1] - 2)
    return dict(zip(values, d3))


def path_d3(x: int, parent: dict[int, int], root_profile: dict[int, int]) -> int:
    if x in root_profile:
        return root_profile[x]
    y = x
    clock = 0
    best = 3 * v2(y + 1)
    while y not in root_profile:
        require(y in parent, "missing forward parent")
        y = parent[y]
        clock += 1
        best = max(best, 3 * v2(y + 1) - 2 * clock)
    return max(best, root_profile[y] - 2 * clock)


def advance(x: int, count: int, parent: dict[int, int], root_profile: dict[int, int]) -> int:
    for _ in range(count):
        if x in parent:
            x = parent[x]
        else:
            require(x in root_profile, "odd run leaves stored rooted path")
            x = T(x)
    return x


def guard_data(x: int, parent: dict[int, int], root_profile: dict[int, int]) -> tuple[int, int, bool]:
    require(x & 1, "guard requested at an even value")
    depth = v2(x + 1)
    d3 = path_d3(x, parent, root_profile)
    exit_value = advance(x, depth, parent, root_profile)
    clearance = path_d3(exit_value, parent, root_profile)
    return d3, clearance, d3 > 3 * depth or clearance > V


def layer_absorbed(layer: set[int], parent: dict[int, int], root_profile: dict[int, int]) -> bool:
    for x in layer:
        d3 = path_d3(x, parent, root_profile)
        if not x & 1:
            if d3 != 0:
                return False
        else:
            depth = v2(x + 1)
            if d3 != 3 * depth:
                return False
            exit_value = advance(x, depth, parent, root_profile)
            if path_d3(exit_value, parent, root_profile) != 0:
                return False
    return True


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-depth", type=int, default=80)
    parser.add_argument("--accept-wrong-depth", action="store_true")
    args = parser.parse_args()
    require(args.max_depth >= 68, "must reach the claimed freeze depth")

    root_profile = direct_root_profile(ROOT)
    parent: dict[int, int] = {}
    layer = {ROOT}
    rows = []
    first_absorbed = None
    previous_even = None
    for h in range(0, args.max_depth + 1):
        even = sum(1 for x in layer if not x & 1)
        odd = len(layer) - even
        guard_cache: dict[int, tuple[int, int, bool]] = {}
        passes = 0
        for x in layer:
            if x & 1:
                data = guard_data(x, parent, root_profile)
                guard_cache[x] = data
                passes += int(data[2])
        absorbed = layer_absorbed(layer, parent, root_profile)
        if absorbed and first_absorbed is None:
            first_absorbed = h
        rows.append((h, len(layer), even, odd, passes, absorbed))
        if h == args.max_depth:
            break

        nxt: set[int] = set()
        for x in layer:
            if not x & 1 or guard_cache[x][2]:
                p = 2 * x
                require(T(p) == x, "even inverse")
                parent[p] = x
                nxt.add(p)
            if x % 3 == 2:
                p = (2 * x - 1) // 3
                require(p & 1 and T(p) == x, "odd inverse")
                parent[p] = x
                nxt.add(p)
        next_even = sum(1 for x in nxt if not x & 1)
        require(next_even == even + passes, f"width identity at depth {h}")
        previous_even = even
        layer = nxt

    expected_depth = 67 if args.accept_wrong_depth else 68
    require(first_absorbed == expected_depth, f"first absorbed depth {first_absorbed}")
    last_positive_pass = max(row[0] for row in rows if row[4] > 0)
    zero_tail_start = last_positive_pass + 1
    require(zero_tail_start == 58, f"A_h zero tail starts at {zero_tail_start}")
    tail = [row for row in rows if row[0] >= 68]
    require(all(row[5] and row[4] == 0 for row in tail), "absorbing tail")
    require({row[2] for row in tail} == {22_079}, "frozen even count")
    widths = [row[1] for row in tail]
    require(min(widths) >= 33_079 and max(widths) <= 33_220, "width range through requested depth")
    print(
        f"RESULT PASS: explicit-forward reverse tree checked_to={args.max_depth} "
        f"A_zero_from={zero_tail_start} absorbed={first_absorbed} "
        f"frozen_even=22079 width_range=[{min(widths)},{max(widths)}]"
    )


if __name__ == "__main__":
    main()
