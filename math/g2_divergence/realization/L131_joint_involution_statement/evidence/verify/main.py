#!/usr/bin/env python3
"""V8 independent attack on L131 (joint involution statement).

Method: direct ORBIT ITERATION with numpy over every class s in
[0, 2^l), both signs -- the method the filed evidence deliberately
avoids above l = 12 (it derives state sets through the mixed
congruence / prefix recursion). If the filed 12-cell table, count
identity, count prefix, or set-level involution were artifacts of
the congruence bookkeeping, this fourth, formalism-free route would
diverge.

Legs:
  A. m = 3, l = 1..22, j = 1..8: full deviation table by brute
     force == the 12 pinned cells, all Delta = +1; count identity
     at every l; count prefix 2 4 7 12 21 38; set-level involution
     S_- = phi(S_+ - {(1,0)}) + {(1,0)}.
  B. m = 5, l = 1..12, j = 1..4: first column-1 cell is (1,1) with
     Delta = -1; no (1,2) cell; general-m support law
     l >= ord_{2^j}(5) at every nonzero cell (untested region:
     the evidence stops at l = 10).
Exit 0 iff all legs hold.
"""

import sys

import numpy as np


def ord2j(m, j):
    modulus, order, power = 1 << j, 1, m % (1 << j)
    while power != 1:
        power = power * m % modulus
        order += 1
    return order


def orbit_states(l, m, eps):
    """Unique states (a, u) of T_eps^l over s in [0, 2^l), by orbit."""
    values = np.arange(1 << l, dtype=np.int64)
    odd_count = np.zeros(1 << l, dtype=np.int64)
    for _ in range(l):
        odd = (values & 1).astype(bool)
        odd_count += odd
        values = np.where(odd, (m * values + eps) >> 1, values >> 1)
    key = odd_count << 40 | values  # a <= l <= 22, u < 3^22 < 2^36
    unique = np.unique(key)
    return unique >> 40, unique & ((1 << 40) - 1)


def reduced_count(a_arr, u_arr, m, j):
    """|pi_j(S)| -- componentwise reduction (m^a mod 2^j, u mod 2^j)."""
    mask = (1 << j) - 1
    mods = np.array([pow(m, int(a), 1 << j) for a in range(23)],
                    dtype=np.int64)
    key = mods[a_arr] << 10 | (u_arr & mask)
    return len(np.unique(key))


def main():
    failures = []

    def check(label, ok):
        print(("[ok] " if ok else "[FAIL] ") + label)
        if not ok:
            failures.append(label)

    # ---- Leg A: m = 3 full range
    cells_expected = {(1, 1), (2, 2), (2, 3), (3, 2), (3, 3), (4, 4),
                      (5, 4), (6, 4), (8, 5), (9, 5), (16, 6), (17, 6)}
    count_prefix = {1: 2, 2: 4, 3: 7, 4: 12, 5: 21, 6: 38}
    table = {}
    ok_counts = ok_prefix = ok_involution = True
    for l in range(1, 23):
        ap, up = orbit_states(l, 3, +1)
        am, um = orbit_states(l, 3, -1)
        ok_counts &= len(ap) == len(am)
        if l in count_prefix:
            ok_prefix &= len(ap) == count_prefix[l]
        # set-level involution via keys
        keep = ~((ap == 0) & (up == 0))
        phi_key = ap[keep] << 40 | (3 ** ap[keep] - up[keep])
        minus_key = np.sort(am << 40 | um)
        expect = np.sort(np.concatenate([phi_key,
                                         np.array([0], dtype=np.int64)]))
        ok_involution &= (len(minus_key) == len(expect)
                          and bool(np.all(minus_key == expect)))
        for j in range(1, 9):
            delta = reduced_count(am, um, 3, j) - reduced_count(ap, up, 3, j)
            if delta:
                table[(l, j)] = delta
    check("m=3 count identity at every l <= 22", ok_counts)
    check("m=3 count prefix 2 4 7 12 21 38", ok_prefix)
    check("m=3 set involution S_- = phi(S_+ - fp) + fp, l <= 22",
          ok_involution)
    check("m=3 brute-force table == 12 pinned cells",
          set(table) == cells_expected)
    check("m=3 all Delta = +1", all(v == 1 for v in table.values()))

    # ---- Leg B: m = 5 beyond the evidence range
    table5 = {}
    for l in range(1, 13):
        ap, up = orbit_states(l, 5, +1)
        am, um = orbit_states(l, 5, -1)
        for j in range(1, 5):
            delta = reduced_count(am, um, 5, j) - reduced_count(ap, up, 5, j)
            if delta:
                table5[(l, j)] = delta
    col1 = sorted(l for l, j in table5 if j == 1)
    check("m=5 first column-1 cell is (1,1) with Delta = -1",
          bool(col1) and col1[0] == 1 and table5[(1, 1)] == -1)
    check("m=5 no (1,2) cell (silent branch)", (1, 2) not in table5)
    check("m=5 support law l >= ord_{2^j}(5) at every cell (l <= 12)",
          all(l >= ord2j(5, j) for l, j in table5))
    print("m=5 nonzero cells l<=12, j<=4:", sorted(table5.items()))

    print("ALL LEGS PASS" if not failures else f"{len(failures)} FAILURES")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
