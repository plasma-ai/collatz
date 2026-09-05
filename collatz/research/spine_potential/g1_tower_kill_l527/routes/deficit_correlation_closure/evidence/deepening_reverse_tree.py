#!/usr/bin/env python3
"""Exact bounded reverse-tree attack on the first arithmetically viable tail.

For D=3,m=3, the three-block affine map is
    z = (19683*y + 26923)/4096,
where y is the value after the leading-zero delimiter and z is the value
before the descent tail.  If z=2^L*u, then
    2^(L+12) u == 26923 (mod 19683).
The ceiling clause is exactly (z+1)^3 < 2^(5L+22).

This script:
  * exhaustively solves those endpoint constraints for L=0..13;
  * applies the exact mod-3 predecessor/compliance screen to every endpoint:
    target 0 mod 3 has no odd ancestor; target 1 mod 3 forces an even
    predecessor, making the last pre-design clearance <=5;
  * explores every reverse preimage of the first endpoint that survives that
    screen (at L=13) through N=50, testing every odd n<2^N by the full pd/Q
    definitions at V=5.

Hard bounds: L<=13, reverse depth N<=50, orbit cap 1,000,000, external
subprocess timeout supplied by the runner.
"""

from orbitlib import analyze

MAX_N = 50
ORBIT_CAP = 1_000_000
V = 5
A = 3**9
C = 26923


def endpoints(L: int):
    exponent = 5 * L + 22
    u0 = (C * pow(2 ** (L + 12), -1, A)) % A
    if u0 == 0:
        u0 = A
    rows = []
    u = u0
    while ((1 << L) * u + 1) ** 3 < (1 << exponent):
        z = (1 << L) * u
        numerator = (1 << 12) * z - C
        assert numerator > 0 and numerator % A == 0
        y = numerator // A
        rows.append((u, z, y))
        u += A
    return u0, rows


def predecessors(values):
    out = set()
    for x in values:
        out.add(2 * x)
        if x % 3 == 2:
            out.add((2 * x - 1) // 3)
    return out


def iterate_T(x: int, steps: int) -> int:
    for _ in range(steps):
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    return x


def check_designed_endpoint(y: int, z: int):
    x = y
    bits = []
    for _ in range(12):
        bits.append(x & 1)
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    assert bits == ([1, 1, 1, 0] * 3)
    assert x == z


def main():
    table = {}
    for L in range(14):
        u0, rows = endpoints(L)
        table[L] = rows
        print(f"L={L}: least residue u0={u0}; ceiling endpoints={rows}")
    assert [L for L, rows in table.items() if rows] == [7, 11, 12, 13]
    assert table[7] == [(2027, 259456, 53991)]
    assert table[11] == [(8738, 17895424, 3724007)]
    viable = []
    for L, rows in table.items():
        for u, z, y in rows:
            check_designed_endpoint(y, z)
            # At continuation start, before the leading zero, x0=2*y.
            target = 2 * y
            residue = target % 3
            if residue == 0:
                status = "dead: no odd ancestor (only doubling, mod 3 stays 0)"
            elif residue == 1:
                status = (
                    "dead for V=5 compliance: immediate predecessor forced even, "
                    "so last pre-design exit <=N-1 and Q<=3*3-2*2=5"
                )
            else:
                status = "passes necessary screen: odd immediate predecessor exists"
                viable.append((L, u, z, y, target))
            print(
                f"SCREEN L={L} u={u} y={y} start={target} mod3={residue}: "
                f"{status}"
            )
    assert viable[0] == (13, 51392, 421003264, 87610087, 175220174)
    L, u, z, y, target = viable[0]
    print(
        f"FIRST potentially compliant endpoint: L={L}, u={u}, z={z}, "
        f"post-delimiter y={y}, continuation-start target={target}"
    )

    layer = {target}
    total_candidates = 0
    found = []
    for N in range(1, MAX_N + 1):
        layer = predecessors(layer)
        if N < 27:  # J=26 needs N>=27 to fit post-tape with one bit slack.
            continue
        candidates = sorted(n for n in layer if n & 1 and n < (1 << N))
        total_candidates += len(candidates)
        max_cp = -1
        best = []
        for n in candidates:
            assert iterate_T(n, N) == target
            state = analyze(n, V=V, max_steps=ORBIT_CAP)
            cp = state["compliant_prefix"]
            post = state["post_tape_in_prefix"]
            if cp > max_cp:
                max_cp = cp
                best = [(n, post)]
            elif cp == max_cp and len(best) < 5:
                best.append((n, post))
            if post >= 2:
                found.append((N, n, state))
        print(
            f"N={N}: reverse_states={len(layer)} candidates={len(candidates)} "
            f"max_compliant_prefix={max_cp} best={best}"
        )
        if found:
            break

    if found:
        N, n, state = found[0]
        print(
            f"FOUND full V=5 mechanism witness N={N} n={n} "
            f"bits={state['bits']} cp={state['compliant_prefix']} "
            f"post={state['post_tape_in_prefix']}"
        )
        print(
            "pd:",
            [(a["r"], a["d"], a["Q"]) for a in state["pd_list"][:30]],
        )
    else:
        print(
            f"NO full V=5 witness through N={MAX_N}; "
            f"{total_candidates} odd size-qualified reverse candidates tested."
        )
    print("PASS bounded modular/reverse-tree probe")


if __name__ == "__main__":
    main()
