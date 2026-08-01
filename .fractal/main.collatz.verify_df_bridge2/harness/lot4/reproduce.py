#!/usr/bin/env python3
"""Independent direct-orbit audit of THEOREM N2.

The frozen driver evaluates the closed toll formulas on author-generated
orbits.  This leg instead constructs each requested parity cylinder by
one-bit direct T-lifting, then reads valuations from the resulting integer
orbit.  Its index check exhausts the odd-state ambient space, including the
oddness of the next quotient (the bit which distinguishes exact from merely
at-least run length).
"""

from __future__ import annotations

import argparse
from itertools import product


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def parity_word(seed: int, n: int) -> list[int]:
    out: list[int] = []
    x = seed
    for _ in range(n):
        out.append(x & 1)
        x = T(x)
    return out


def cylinder_by_direct_lifts(word: list[int]) -> int:
    """Find the unique residue by testing the two next binary lifts."""
    r = 0
    for n, bit in enumerate(word):
        candidates = (r, r + (1 << n))
        accepted = [q for q in candidates if parity_word(q, n + 1)[-1] == bit]
        if len(accepted) != 1:
            raise AssertionError((n, bit, candidates, accepted))
        r = accepted[0]
    return r


def v2(x: int) -> int:
    if x == 0:
        return 10**9
    return (x & -x).bit_length() - 1


def runs(word: list[int]) -> list[tuple[int, int, int]]:
    out: list[tuple[int, int, int]] = []
    i = 0
    while i < len(word):
        j = i + 1
        while j < len(word) and word[j] == word[i]:
            j += 1
        out.append((word[i], i, j - i))
        i = j
    return out


def audit_word(word: list[int], mutate: bool) -> tuple[int, int]:
    seed = cylinder_by_direct_lifts(word)
    xs = [seed]
    for _ in word:
        xs.append(T(xs[-1]))
    bad = 0
    triples = 0
    rs = runs(word)
    for q in range(len(rs) - 2):
        b, p, d = rs[q]
        b0, _p0, g = rs[q + 1]
        b1, p1, dn = rs[q + 2]
        if (b, b0, b1) != (1, 0, 1):
            continue
        triples += 1
        z = xs[p] + 1
        if v2(z) != d:
            bad += 1
            continue
        a = z >> d
        k = g + dn
        modulus = 1 << k
        plus = 0 if mutate else (1 << g)
        numerator = 3**d * a - 1 + plus
        rhs = (pow(3**d, -1, modulus) * (1 - plus)) % modulus
        z_next = xs[p1] + 1
        if not (
            a & 1
            and a % modulus == rhs
            and numerator % modulus == 0
            and z_next == (numerator // modulus) << dn
            and v2(z_next) == dn
            and (numerator // modulus) & 1
        ):
            bad += 1
    return triples, bad


def make_word(ds: tuple[int, ...], gs: tuple[int, ...]) -> list[int]:
    w: list[int] = []
    for i, d in enumerate(ds):
        w.extend([1] * d)
        if i < len(gs):
            w.extend([0] * gs[i])
    w.append(0)  # visible exit of the final one-run
    return w


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--delete-two-power", action="store_true")
    args = ap.parse_args()

    words: list[list[int]] = []
    index_bad = 0
    index_cases = 0
    congruence_only_lifts = 0
    exact_toll_lifts = 0
    for d, g, dn in product(range(1, 6), repeat=3):
        words.append(make_word((d, dn), (g,)))
        k = g + dn
        modulus = 1 << k
        exact = 0
        weak = 0
        for a in range(1, 1 << (k + 1), 2):
            numerator = 3**d * a - 1 + (1 << g)
            weak += int(numerator % modulus == 0)
            exact += int(v2(numerator) == k)
        congruence_only_lifts += weak
        exact_toll_lifts += exact
        index_cases += 1
        index_bad += int(weak != 2 or exact != 1)

    # Alternating-extreme schedules, outside the frozen driver's named random
    # and tower/rent families.
    extreme = [
        ((1, 6, 1), (5, 1)),
        ((6, 1, 5), (1, 4)),
        ((1, 5, 2, 4), (4, 1, 3)),
        ((5, 1, 4, 1), (1, 4, 1)),
    ]
    words.extend(make_word(ds, gs) for ds, gs in extreme)

    total_triples = 0
    recurrence_bad = 0
    for word in words:
        seen, bad = audit_word(word, args.delete_two_power)
        total_triples += seen
        recurrence_bad += bad

    precision_bad = 0
    precision_rows: list[tuple[int, int, int]] = []
    for ds, gs in extreme:
        word = make_word(ds, gs)
        K = sum(gs[i] + ds[i + 1] for i in range(len(gs)))
        accepted = 0
        for a1 in range(1, 1 << (K + 1), 2):
            m = (1 << ds[0]) * a1 - 1
            accepted += int(parity_word(m, len(word)) == word)
        precision_rows.append((K, 1 << K, accepted))
        precision_bad += int(accepted != 1)

    total_bad = recurrence_bad + index_bad + precision_bad
    print(f"DIRECT_LIFT_WORDS={len(words)} RUN_TRIPLES={total_triples}")
    print(f"RECURRENCE_BAD={recurrence_bad}")
    print(
        f"INDEX_CASES={index_cases} CONGRUENCE_ONLY_LIFTS={congruence_only_lifts} "
        f"EXACT_TOLL_LIFTS={exact_toll_lifts} INDEX_BAD={index_bad}"
    )
    print(f"PRECISION_ROWS={precision_rows} PRECISION_BAD={precision_bad}")
    print("AMBIENT=odd_a_mod_2^(g+d_next+1); exact quotient oddness included")
    print(f"TOTAL_BAD={total_bad}")
    print("FAIL_INPUT=--delete-two-power")
    return 1 if total_bad else 0


if __name__ == "__main__":
    raise SystemExit(main())

