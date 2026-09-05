#!/usr/bin/env python3
"""Exploratory exact search for a terminating designed suffix and its guarded
reverse ancestors.

This is an ATTACK scratch instrument, not a claim checker.  It uses only exact
integer arithmetic.  The first phase enumerates the unique least positive
residue realizing (1^D 0)^m 0^L and checks its complete orbit.  The second
phase (added below once a root is selected) enumerates reverse paths while
propagating the exact D3 register from the known future.
"""

from __future__ import annotations

import argparse


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    assert x > 0
    return (x & -x).bit_length() - 1


def word_residue(word: list[int]) -> int:
    """Unique residue in [0,2^N) realizing the parity word."""
    c = 0
    o = 0
    for j, bit in enumerate(word):
        if bit:
            # 2^(j+1) x_{j+1} = 3^(o+1) n + 3*c + 2^j
            c = 3 * c + (1 << j)
            o += 1
        # even letters leave c and o unchanged
    mod = 1 << len(word)
    return (-c * pow(pow(3, o, mod), -1, mod)) % mod


def orbit_to_cycle(n: int, cap: int = 2_000_000) -> tuple[list[int], int]:
    """Return values through six steps after first 1, and its first clock."""
    values: list[int] = []
    x = n
    one = None
    for k in range(cap + 1):
        values.append(x)
        if x == 1 and one is None:
            one = k
        if one is not None and k >= one + 6:
            return values, one
        x = T(x)
    raise RuntimeError(f"orbit cap {cap} hit for n={n}")


def profile(n: int, V: int) -> dict:
    values, one = orbit_to_cycle(n)
    a = [v2(x + 1) for x in values]
    B = [3 * a[k] - 2 * k for k in range(len(a))]
    suffix = [0] * len(a)
    cur = -10**30
    for k in range(len(a) - 1, -1, -1):
        cur = max(cur, B[k])
        suffix[k] = cur
    anchors = []
    for r, d in enumerate(a):
        if d >= 1 and (r == 0 or a[r - 1] == 0):
            e = r + d
            if e >= len(a):
                continue
            pd = B[r] == suffix[r]
            q = max(0, suffix[e] + 2 * e)
            anchors.append((r, d, pd, q, values[r]))
    pdrows = [(r, d, q, x) for r, d, pd, q, x in anchors if pd]
    cp = []
    for row in pdrows:
        if row[2] > V:
            cp.append(row)
        else:
            break
    return {
        "n": n,
        "bits": n.bit_length(),
        "one": one,
        "values": values,
        "D3": suffix[0],
        "anchors": anchors,
        "pd": pdrows,
        "cp": cp,
    }


def orbit_d3_table(n: int) -> tuple[dict[int, int], list[int]]:
    """Exact D3 for every value on the known terminating orbit of n."""
    values, _ = orbit_to_cycle(n)
    a = [v2(x + 1) for x in values]
    B = [3 * a[k] - 2 * k for k in range(len(a))]
    suffix = [0] * len(a)
    cur = -10**30
    for k in range(len(a) - 1, -1, -1):
        cur = max(cur, B[k])
        suffix[k] = cur
    table: dict[int, int] = {}
    # Repeated 1/2 values have the same D3; the late finite suffix already
    # contains enough cycle repetitions for these values to be exact.
    for k, x in enumerate(values):
        q = suffix[k] + 2 * k
        if x in table:
            assert table[x] == q
        table[x] = q
    assert table[1] == 3 and table[2] == 1
    return table, values


def anchor_guard_ok(x: int, D3: dict[int, int], V: int) -> tuple[bool, tuple]:
    """Check x if it is being declared an anchor by an even predecessor."""
    assert x & 1
    d = v2(x + 1)
    exit_value = x
    for _ in range(d):
        exit_value = T(exit_value)
    assert exit_value in D3
    q = D3[exit_value]
    pd = D3[x] == 3 * d
    ok = not pd or q > V
    return ok, (x, d, D3[x], exit_value, q, pd)


def reverse_predecessors(x: int) -> tuple[int, ...]:
    even = 2 * x
    if x % 3 == 2:
        return even, (2 * x - 1) // 3
    return (even,)


def reverse_search(
    root: int, V: int, max_depth: int, *, print_every: int = 1
) -> dict | None:
    """Exhaust the guard-legal reverse tree rooted at ``root``.

    The root's full future is known because it reaches 1.  D3 is propagated
    exactly by D3(p)=max(3*v2(p+1),D3(Tp)-2).  Whenever adding an even
    predecessor makes its successor an anchor, that anchor is rejected iff it
    is pd and has clearance <=V.  At each layer the seed itself is checked as
    an initial anchor when odd.
    """
    D3, root_orbit = orbit_d3_table(root)
    root_profile = profile(root, V)
    assert len(root_profile["cp"]) >= 2
    layer = {root}
    parent: dict[int, tuple[int, int]] = {}
    print(
        "REVERSE_ROOT",
        f"root={root} bits={root.bit_length()} D3={D3[root]}",
        f"target_cp={[(r,d,q) for r,d,q,_ in root_profile['cp'][:2]]}",
    )
    global_best: tuple[int, int, int] | None = None  # gap,h,n
    for h in range(1, max_depth + 1):
        new: set[int] = set()
        rejected = 0
        branches = 0
        for x in layer:
            for p in reverse_predecessors(x):
                branches += 1
                assert T(p) == x
                dp = max(3 * v2(p + 1), D3[x] - 2)
                if p in D3:
                    assert D3[p] == dp
                else:
                    D3[p] = dp
                if p % 2 == 0 and x % 2 == 1:
                    ok, _ = anchor_guard_ok(x, D3, V)
                    if not ok:
                        rejected += 1
                        continue
                if p not in new:
                    new.add(p)
                    parent[p] = (x, h)
        layer = new
        qualified = []
        min_bits_minus_h = None
        odd_nodes = 0
        for n in layer:
            if n & 1:
                odd_nodes += 1
                seed_ok, _ = anchor_guard_ok(n, D3, V)
            else:
                seed_ok = True
            gap = n.bit_length() - h
            if global_best is None or (gap, h, n) < global_best:
                global_best = (gap, h, n)
            min_bits_minus_h = gap if min_bits_minus_h is None else min(
                min_bits_minus_h, gap
            )
            if seed_ok and n < (1 << h):
                qualified.append(n)
        if (
            print_every > 0
            and (h <= 10 or h % print_every == 0 or qualified or not layer)
        ):
            print(
                f"DEPTH h={h} frontier={len(layer)} odd={odd_nodes} "
                f"branches={branches} rejected={rejected} "
                f"min(bits-h)={min_bits_minus_h} qualified={len(qualified)}"
            )
        if qualified:
            n = min(qualified)
            full = profile(n, V)
            post = [row for row in full["cp"] if row[0] >= n.bit_length()]
            assert T_iter(n, h) == root
            assert len(post) >= 2, (h, n, full["cp"], n.bit_length())
            print(
                "ROOTED_WITNESS",
                f"V={V} h={h} n={n} bits={n.bit_length()}",
                f"post={[(r,d,q) for r,d,q,_ in post[:5]]}",
            )
            return {
                "h": h,
                "n": n,
                "profile": full,
                "best": global_best,
                "max_frontier": len(layer),
            }
        if not layer:
            print(f"REVERSE_EXTINCT h={h}")
            return {
                "witness": None,
                "best": global_best,
                "extinct": h,
                "last_frontier": 0,
            }
    print(
        f"NO_ROOTED_WITNESS through h={max_depth}; "
        f"best(bits-h,h,n)={global_best}; last_frontier={len(layer)}"
    )
    return {
        "witness": None,
        "best": global_best,
        "last_frontier": len(layer),
    }


def T_iter(n: int, h: int) -> int:
    for _ in range(h):
        n = T(n)
    return n


def scan_design(V: int, D: int, m: int, max_tail: int) -> list[dict]:
    hits = []
    base = ([1] * D + [0]) * m
    for L in range(max_tail + 1):
        word = base + [0] * L
        n = word_residue(word)
        if n == 0:
            continue
        # The least residue is required to have the full length word.
        x = n
        actual = []
        for _ in word:
            actual.append(x & 1)
            x = T(x)
        assert actual == word
        try:
            p = profile(n, V)
        except RuntimeError:
            continue
        if len(p["cp"]) >= 2:
            p["tail"] = L
            p["word_len"] = len(word)
            hits.append(p)
            print(
                "DESIGN",
                f"V={V} D={D} m={m} L={L}",
                f"root={n} bits={n.bit_length()} one={p['one']} D3={p['D3']}",
                f"cp={[(r,d,q) for r,d,q,_ in p['cp'][:5]]}",
            )
    return hits


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--V", type=int, default=22)
    ap.add_argument("--D", type=int, default=9)
    ap.add_argument("--m", type=int, default=3)
    ap.add_argument("--max-tail", type=int, default=120)
    ap.add_argument("--reverse-root", type=int)
    ap.add_argument("--max-depth", type=int, default=200)
    ap.add_argument("--print-every", type=int, default=1)
    args = ap.parse_args()
    if args.reverse_root is not None:
        reverse_search(
            args.reverse_root,
            args.V,
            args.max_depth,
            print_every=args.print_every,
        )
        return
    hits = scan_design(args.V, args.D, args.m, args.max_tail)
    print(f"TOTAL_DESIGNS={len(hits)}")


if __name__ == "__main__":
    main()
