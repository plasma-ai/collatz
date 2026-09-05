#!/usr/bin/env python3
"""Leg 1 -- statement (i): affine collapse, attacked by a stepwise route.

STRUCTURAL DISJOINTNESS FROM THE AUTHOR'S ROUTE: the author's evidence
checks Lemma 1's closed form (q^i n_0 + C_i with the full C_i sum) and
transports labels through inv_M(2^(A_i)) -- one big closed-form
evaluation per depth. This leg never forms q^i or C_i: it reconstructs
the label sequence by the one-step recurrence
    l_{i+1} = (q l_i + c) * inv_M(2^(a_i))  mod M
from (n_0 mod M, exact word, c) alone, never seeing n_0, and compares
against the true orbit labels; the closed form is then cross-checked
against the SAME orbits as a reproduction. Stepwise recurrence vs
closed-form sum is a different algorithmic primitive; agreement of the
two routes with the true orbit is the attack evidence.

WOULD-FAIL INPUTS: a wrong C_i exponent (q^(i-j) for q^(i-1-j)) fails at
(q, c, n_0, depth) = (3, 1, 7, 3); a label sequence depending on more
than (n_0 mod M, word) fails the reconstruction at the paired starts
below; dropping either-sign coverage fails at n_0 = -(2^61 - 1).

Exact integer arithmetic throughout; no floats, no sampling.
Rerun: python3 leg1_affine_stepwise.py   (exit 0 iff the leg passes)
"""

import sys

GRID_QC = tuple((q, c) for q in (3, 5, 9) for c in (-1, 1))
ODD_MODULI = (3, 5, 7, 9, 15)
STARTS = (7, -7, 2 ** 190 + 3, -(2 ** 61 - 1), 3 ** 40 + 2, 2 ** 180 + 1)
DEPTH = 12


def v2(n: int) -> int:
    n = abs(n)
    return (n & -n).bit_length() - 1


def orbit(n0: int, k: int, q: int, c: int) -> tuple[list[int], list[int]]:
    terms, vals = [n0], []
    n = n0
    for _ in range(k):
        a = v2(q * n + c)
        vals.append(a)
        n = (q * n + c) // 2 ** a
        terms.append(n)
    return terms, vals


def stepwise_labels(l0: int, word: list[int], q: int, c: int, m: int) -> list[int]:
    """Reconstruct labels from (initial label, word, c) one step at a time."""
    labels = [l0 % m]
    for a in word:
        labels.append((q * labels[-1] + c) * pow(2, -a, m) % m)
    return labels


def closed_form_ok(terms: list[int], vals: list[int], q: int, c: int) -> bool:
    """Reproduce Lemma 1's closed form on the same orbit (reproduction)."""
    partial = [0]
    for a in vals:
        partial.append(partial[-1] + a)
    for i, n_i in enumerate(terms):
        c_i = c * sum(q ** (i - 1 - j) * 2 ** partial[j] for j in range(i))
        if n_i * 2 ** partial[i] != q ** i * terms[0] + c_i:
            return False
    return True


def main() -> int:
    for q, c in GRID_QC:
        for n0 in STARTS:
            terms, vals = orbit(n0, DEPTH, q, c)
            if any(t % 2 == 0 for t in terms):
                print(f'FAIL: even Syracuse term at {(q, c, n0)}')
                return 1
            if not closed_form_ok(terms, vals, q, c):
                print(f'FAIL: closed form at {(q, c, n0)}')
                return 1
            for m in ODD_MODULI:
                got = stepwise_labels(n0 % m, vals, q, c, m)
                true = [t % m for t in terms]
                if got != true:
                    print(f'FAIL: stepwise labels at {(q, c, n0, m)}')
                    return 1
    # two starts sharing (label mod m, exact word) share the whole label
    # sequence: reconstruction never used n_0, so this is forced -- verify
    # it against a fresh pair anyway (the set-equality face of Cor. 3).
    for q, c in GRID_QC:
        for m in (3, 5):
            seen: dict[tuple[int, tuple[int, ...]], list[int]] = {}
            for n0 in range(1, 2 ** 11, 2):
                terms, vals = orbit(n0, 5, q, c)
                key = (n0 % m, tuple(vals))
                joint = [t % m for t in terms]
                if seen.setdefault(key, joint) != joint:
                    print(f'FAIL: joint sequence not (label, word)-determined '
                          f'at {(q, c, n0, m)}')
                    return 1
    print('leg1 PASS: stepwise transport == true orbit labels == closed form; '
          'joint data (label, word)-determined; both signs, six (q, c), '
          'M in {3,5,7,9,15}, depth 12')
    return 0


if __name__ == '__main__':
    sys.exit(main())
