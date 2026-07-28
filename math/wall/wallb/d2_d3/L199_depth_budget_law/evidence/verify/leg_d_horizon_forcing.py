#!/usr/bin/env python3
"""Leg D — the horizon corollary's quantifier, attacked head-on.

L199 corollary under attack: "class-guaranteed families have ZERO
depth budget: no residue-class family realizes endpoint nu2-depth
growing with the scale" at the c = 1 horizon (window k0 = n - 1 at
scale n). The card's _proof.md derives this only for families that pin
the FULL length-k0 word plus d endpoint bits; the displayed clause
quantifies over residue-class families generally. This leg attacks the
gap from both sides.

Part (i) — the uniform reading (the card's Conventions: forced by the
class alone, uniformly over ALL its members): EXHAUSTIVE search at
n in {8, 10, 12, 13} over every modulus 2^B with B <= n - 1 (the
guaranteed-membership modulus range) and every class r mod 2^B for a
class ALL of whose integer members have odd endpoint after k0 = n - 1
steps (depth >= 1, the weakest possible depth guarantee). Endpoint
parity is determined by x mod 2^n (the row's own bijection at
(k, d) = (n - 1, 1)), so the search over lifts mod 2^n is exact, not
sampled. The claim survives iff NO such class exists — i.e. every
class with B <= n - 1 has a lift with even endpoint. The sharp
converse is checked too: at B = n (one past the budget) word+parity
ARE pinned, so odd-endpoint-forcing classes exist.

Part (ii) — the per-block reading (depth forced only over the class's
members inside the scale block): for n in {10, 12, 14}, for every
B <= n - 2 (classes with >= 2 block members, hence NOT word-pinning:
letters B..n-2 vary within the class), compute
F(n, B) = max over classes of (min endpoint depth over block members).
The leg checks that F(n, B) >= 1 for some B at every tested n —
i.e. multi-member per-block depth coincidences DO exist — which is
exactly why the corollary's clause is only true under the uniform
all-members reading of "class-guaranteed" (part (i)), not under a
per-block reading. The F table is printed for the report.

What would make this leg fail: part (i) fails if some class mod 2^B,
B <= n - 1, forces odd endpoints on all lifts (that would be a
COUNTEREXAMPLE DIRECTION: depth forced without the full word, breaking
the proof's word-pinning route and rearming class families); part (i)
also fails if at B = n no forcing class existed (the boundary would
not be sharp); part (ii) fails if per-block coincidences never occur,
which would collapse the reading distinction this leg documents.

Exact integer arithmetic; exhaustive within the stated bounds.
Rerun: python3 leg_d_horizon_forcing.py
"""

import sys


def t_map(x):
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def nu2(n):
    assert n != 0
    return (n & -n).bit_length() - 1


def endpoint_parity_table(n):
    """Parity of T^(n-1)(x) for every class x mod 2^n (exact)."""
    k0 = n - 1
    par = bytearray(1 << n)
    for r in range(1 << n):
        x = r + (1 << n)  # representative in the class, > 0
        for _ in range(k0):
            x = t_map(x)
        par[r] = x & 1
    return par


def main():
    all_ok = True

    # -- part (i): uniform forcing is impossible up to the budget,
    #    and possible exactly one past it
    for n in (8, 10, 12, 13):
        par = endpoint_parity_table(n)
        ok = True
        for b in range(1, n):
            m = 1 << b
            # forced[r] = True iff every lift of r mod 2^b has odd
            # endpoint; scan all 2^n classes once
            all_odd = [True] * m
            for r in range(1 << n):
                if not par[r]:
                    all_odd[r & (m - 1)] = False
            forcing = sum(all_odd)
            if forcing:
                ok = False
                print(f'  [FAIL] n = {n}, B = {b} <= n - 1: {forcing} '
                      'classes force odd endpoints on ALL members — '
                      'counterexample direction, investigate')
        # sharp converse at B = n: some single classes pin odd parity
        odd_at_n = sum(1 for r in range(1 << n) if par[r])
        ok = ok and odd_at_n > 0 and odd_at_n < (1 << n)
        all_ok = all_ok and ok
        print(f'  [{"ok" if ok else "FAIL"}] n = {n}: no class mod '
              f'2^B, B <= {n - 1}, forces depth >= 1 uniformly over '
              f'all members (exhaustive); at B = {n} exactly '
              f'{odd_at_n}/2^{n} classes pin an odd endpoint '
              '(boundary sharp)')

    # -- part (ii): per-block coincidences exist (why the uniform
    #    reading is the operative one)
    for n in (10, 12, 14):
        k0 = n - 1
        lo, hi = 1 << (n - 1), 1 << n
        depth = {}
        for x0 in range(lo, hi):
            x = x0
            for _ in range(k0):
                x = t_map(x)
            depth[x0] = nu2(x + 1) if x != 0 else -1
        rows = []
        found_ge1 = False
        for b in range(1, n - 1):
            m = 1 << b
            mins = {}
            for x0 in range(lo, hi):
                r = x0 & (m - 1)
                d = depth[x0]
                if r not in mins or d < mins[r]:
                    mins[r] = d
            f_nb = max(mins.values())
            rows.append((b, f_nb))
            found_ge1 = found_ge1 or f_nb >= 1
        all_ok = all_ok and found_ge1
        table = ', '.join(f'B={b}:{f}' for b, f in rows)
        print(f'  [{"ok" if found_ge1 else "FAIL"}] n = {n} per-block '
              f'F(n, B) = max over >= 2-member classes of min block '
              f'depth: {table}')

    print('LEG D: ' + ('PASS' if all_ok else 'FAIL'))
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
