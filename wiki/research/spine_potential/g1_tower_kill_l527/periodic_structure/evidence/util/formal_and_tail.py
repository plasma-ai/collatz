"""Finite falsification tests for formal equality and exact proof-tail anchors."""
from __future__ import annotations

import json
from itertools import product
from pathlib import Path

from checks import check


def multiply(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def divide(a, b):
    r = list(a)
    q = [0] * max(0, len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        x = r[i + len(b) - 1]
        q[i] = x
        for j, y in enumerate(b):
            r[i + j] -= x * y
    return (q, r)


def cyclotomic(n):
    P = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            P, r = divide(P, cyclotomic(d))
            check(not any(r), 'not any(r)')
    return P


def main():
    cases = 0
    sharp = 0
    degenerate = 0
    for G in range(2, 9):
        es = [e for e in range(2, G + 1) if G % e == 0]
        for bits in product((0, 1), repeat=len(es)):
            P = [1]
            for e, b in zip(es, bits):
                if b:
                    P = multiply(P, cyclotomic(e))
            k = len(P) - 1
            repetition_P = []
            for p in range(1, G + 1):
                if G % p == 0:
                    coeff = [0] * (G - p + 1)
                    for j in range(0, G - p + 1, p):
                        coeff[j] = 1
                    repetition_P.append(coeff)
            for D in ((1,), (1, 2), (5, 11), (5, 7, 11)):
                count = 0
                for C in product(D, repeat=G):
                    _, r = divide(C, P)
                    count += not any(r)
                bound = len(D) ** (G - k)
                check(count <= bound, 'count <= bound')
                if len(D) > 1:
                    check(
                        (count == bound) == (P in repetition_P),
                        '(count == bound) == (P in repetition_P)',
                    )
                    sharp += count == bound
                else:
                    check(count == bound == 1, 'count == bound == 1')
                    degenerate += P not in repetition_P
                cases += 1
    check(2**64 > 1296 * 128**2, '2 ** 64 > 1296 * 128 ** 2')
    check(2 * 128**4 > 129**4, '2 * 128 ** 4 > 129 ** 4')
    check(2**30 > 4608 * 6 * 22 * 34**2, '2 ** 30 > 4608 * 6 * 22 * 34 ** 2')
    check(2**24 * 5 > 4608 * 30**2 * 6, '2 ** 24 * 5 > 4608 * 30 ** 2 * 6')
    traces = 0
    for v in range(1, 257):
        for s2 in (-1, 1):
            check((s2 - 4 * v) % (2 * v) != 0, '(s2 - 4 * v) % (2 * v) != 0')
            traces += 1
    result = dict(
        formal_cases=cases,
        nondegenerate_equalities=sharp,
        singleton_equalities_outside_repetition_forms=degenerate,
        nonintegral_trace_checks=traces,
        split_tail_base=128,
        polynomial_quotient_tail_base=2**30,
        logarithmic_quotient_bound_base=2**24,
    )
    (
        Path(__file__).resolve().parent.parent / 'output' / 'formal_and_tail.json'
    ).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
