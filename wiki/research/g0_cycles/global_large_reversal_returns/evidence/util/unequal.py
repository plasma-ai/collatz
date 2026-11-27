"""Unequal lengths/totals with a common low-bit residue: exact first tests."""
from fractions import Fraction as F
from random import Random
from pathlib import Path
import sys
import json
from words import rho, v2q

def signed_cycle(Ns, Cs, qs):
    a = F(1)
    b = F(0)
    for N, C, q in zip(Ns, Cs, qs):
        a = -N * a / q
        b = (C - N * b) / q
    u = b / (1 - a)
    out = []
    for N, C, q in zip(Ns, Cs, qs):
        out.append(u)
        u = (C - N * u) / q
    if not u == out[0]:
        raise AssertionError('u == out[0]')
    return out

def residue_test(Ns, Cs, qs, Q):
    T = max((F(C, q) for C, q in zip(Cs, qs)))
    bounds = [(1 + F(N, q)) * T - F(C, q) for N, C, q in zip(Ns, Cs, qs)]
    same_res = len({C * pow(N, -1, Q) % Q for N, C in zip(Ns, Cs)}) == 1
    trap = same_res and T < Q and (max(bounds) < Q)
    if trap:
        us = signed_cycle(Ns, Cs, qs)
        if all((u.denominator == 1 for u in us)):
            if not len(set(us)) == 1:
                raise AssertionError('len(set(us)) == 1')
            if not len({F(C, N + q) for N, C, q in zip(Ns, Cs, qs)}) == 1:
                raise AssertionError('len({F(C, N + q) for N, C, q in zip(Ns, Cs, qs)}) == 1')
    return (trap, T, max(bounds))

def main():
    rng = Random(2064)
    rows = []
    count = 0
    for H in [5, 11, 21, 37]:
        B = 2 ** H
        c = B - 1
        j = 2 * H
        alphabet = []
        for index in range(3):
            n = 4 * H + index
            prefix = [1] * (n - 1)
            prefix[j + index % 2] = 2
            N = 3 ** n
            A = N.bit_length() - 1 if index == 0 else N.bit_length() + index
            rh = A - sum(prefix)
            if not rh >= H + 1:
                raise AssertionError('rh >= H + 1')
            R = rho(prefix + [rh])
            q = 2 ** A
            alphabet.append((N, c * R, q, n, A))
        Q = 2 ** (j + 1)
        Ns, Cs, qs, _, _ = zip(*alphabet)
        ok, T, bound = residue_test(Ns, Cs, qs, Q)
        if not (ok and len({F(C, N + q) for N, C, q in zip(Ns, Cs, qs)}) == 3):
            raise AssertionError('ok and len({F(C, N + q) for N, C, q in zip(Ns, Cs, qs)}) == 3')
        rows.append(dict(H=H, ns=[a[3] for a in alphabet], As=[a[4] for a in alphabet], Q_bits=Q.bit_length(), T_lt_Q=T < Q, bound_lt_Q=bound < Q, one_expanding=Ns[0] > qs[0]))
        for k in [3, 5, 19, 41, 101]:
            pattern = [0, 1, 2] + [rng.randrange(3) for _ in range(k - 3)]
            parts = [alphabet[a] for a in pattern]
            Ns, Cs, qs, _, _ = zip(*parts)
            ok, _, _ = residue_test(Ns, Cs, qs, Q)
            if not ok:
                raise AssertionError('ok')
            if not any((u.denominator != 1 for u in signed_cycle(Ns, Cs, qs))):
                raise AssertionError('any((u.denominator != 1 for u in signed_cycle(Ns, Cs, qs)))')
            count += 1
    print(json.dumps(dict(unequal_actual_alphabets=rows, arbitrary_order_checks=count)))
    rows = []
    for H in [5, 11, 21, 37]:
        n = 4 * H
        c = 2 ** H - 1
        j = 1
        N = 3 ** n
        A = N.bit_length() + 1
        q = 2 ** A
        Rs = []
        for p in [j, j + 1]:
            prefix = [1] * (n - 1)
            prefix[p] = 2
            Rs.append(rho(prefix + [A - sum(prefix)]))
        ok, T, bound = residue_test([N] * 3, [c * Rs[0], c * Rs[1], c * Rs[0]], [q] * 3, 4)
        if not (not ok and T > 4):
            raise AssertionError('not ok and T > 4')
        rows.append(dict(H=H, n=n, common_modulus=4, T_gt_Q=T > 4))
    print(json.dumps(dict(short_prefix_obstruction=rows)))
if __name__ == '__main__':
    main()
