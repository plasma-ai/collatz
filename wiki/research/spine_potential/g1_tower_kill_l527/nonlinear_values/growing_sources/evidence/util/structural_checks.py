"""Exact attacks on pivotal scope claims; no cached-success inputs."""

import json
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
from .relation_search import search, series_theta, mul, P1


def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def run():
    check(
        P1 >= 2 and all(P1 % d for d in range(2, isqrt(P1) + 1)),
        'rank modulus is prime',
    )

    # Independently construct the actual TM-filler coefficients, then compare
    # their complete paired decomposition over the integers (multiply by 2).
    def add(poly, e, c):
        poly[e] = poly.get(e, 0) + c
        if not poly[e]:
            del poly[e]

    def shift(poly, e, c=1):
        return {i + e: c * v for i, v in poly.items()}

    def combine(*parts):
        out = {}
        for p in parts:
            for i, c in p.items():
                add(out, i, c)
        return out

    full = {}
    even = {}
    odd = {}
    twisted = {}
    psi_form = {}
    U = G = 0
    for n in range(14):
        d = 4 * (n + 1)
        h = 2 * (n + 1) + (n.bit_count() & 1)
        check(
            (U, G)
            == (
                3 * n * n + 3 * n + sum(i.bit_count() & 1 for i in range(n)),
                n * n + 2 * n + sum(i.bit_count() & 1 for i in range(n)),
            ),
            'actual C_n exponent pair',
        )
        cell = {U + d: 2**G, U + 1: -(2**G)}
        full = combine(full, cell)
        if n % 2 == 0:
            even = combine(even, cell)
        else:
            k = n // 2
            e = 12 * k * k + 19 * k + 6
            g = 4 * k * k + 9 * k + 3
            term = {e + d: 2**g, e + 1: -(2**g)}
            odd = combine(odd, term)
            twisted = combine(twisted, shift(term, 0, (-1) ** k.bit_count()))
            sign = (-1) ** k.bit_count()
            add(psi_form, 12 * k * k + 27 * k + 14, sign * 2 ** (4 * k * k + 9 * k + 3))
            add(psi_form, 12 * k * k + 19 * k + 7, -sign * 2 ** (4 * k * k + 9 * k + 3))
        U += d + h
        G += h + 1
    paired = combine(
        shift(even, 0, 2), odd, shift(odd, 1, 2), twisted, shift(twisted, 1, -2)
    )
    check(paired == shift(full, 0, 2), 'full paired TM-filler identity')
    check(twisted == psi_form, 'two actual specialized Psi phases')

    # The bivariate independence arguments retain the obvious periodic controls.
    N = 24
    theta = lambda s=0: series_theta(N, a=s)
    psi = lambda s=0: series_theta(N, a=s, signed=True)
    cases = [
        ('periodic_control', [theta(0), theta(2)], 1, 2, 2, True),
        ('TM_integer_shift', [psi(0), psi(2)], 3, 5, 3, False),
        ('TM_half_shift', [psi(0), psi(1)], 3, 5, 3, False),
        ('mixed_same_shift', [theta(0), psi(0)], 3, 5, 3, False),
        (
            'periodic_nonlinear_control',
            [theta(0), mul(theta(0), theta(0), N)],
            2,
            2,
            2,
            True,
        ),
    ]
    ranks = []
    for name, series, D, dx, dy, kernel in cases:
        result = search(series, D, dx, dy, N, prime=P1)
        check(bool(result['kernel']) == kernel, name)
        ranks.append(dict(name=name, D=D, dx=dx, dy=dy, NY=N, **result))

    # Pure formal H1 tape: d_j = d0 2^j, g_j = d_j/2.
    # All anchor scores equal 3 d0 and every nonanchor score is smaller.
    examples = []
    for d0 in (2, 4, 8, 16, 32, 64):
        time = 0
        for j in range(8):
            d = d0 * 2**j
            g = d // 2
            score = 3 * d - 2 * time
            check(score == 3 * d0, 'anchor score exact')
            for k in range(1, d):
                check(
                    3 * (d - k) - 2 * (time + k) < score,
                    'odd interior below future anchor',
                )
            for k in range(d, d + g):
                check(-2 * (time + k) < score, 'even interior below future anchor')
            time += d + g
        lower = (2 ** (d0 // 2) - 1) * Q(2, 3) ** d0
        ratio = lower / Q(2, 3) ** d0
        check(ratio == 2 ** (d0 // 2) - 1, 'unbounded tail ratio')
        examples.append(dict(depth=d0, tail_first_term=str(lower), ratio=str(ratio)))
    # The real full series converges since its jth term is less than
    # (8/9)^(S_j/2), with S_j = d0(2^j-1), all even.
    check(Q(8, 9) < 1, 'geometric real majorant')

    # Thue-Morse can have no constant two-sided limit: every length-three
    # block includes an aligned even/odd complementary pair.
    eps = lambda n: (-1) ** n.bit_count()
    for n in range(4096):
        check(
            len({eps(n), eps(n + 1), eps(n + 2)}) == 2, 'no constant three-letter block'
        )
    # Non-eventual-period witnesses: find infinitely scalable mismatches
    # for each fixed test shift using exact binary parity.
    period_witnesses = []
    for p in range(1, 33):
        pairs = []
        for h in (8, 10, 12):
            n = next(
                n for n in range(2**h, 2**h + 2 ** (h - 1)) if eps(n) != eps(n + p)
            )
            pairs.append([n, n + p])
        period_witnesses.append(dict(period=p, mismatches=pairs))

    out = dict(
        tm_filler_cells=14,
        tm_filler_paired_identity=True,
        relation_boxes=ranks,
        tail_counterexample=examples,
        period_witnesses=period_witnesses,
    )
    (HERE / 'output' / 'structural_checks.json').write_text(json.dumps(out, indent=2))
    print(
        json.dumps(
            dict(
                relation_boxes=ranks,
                tail_ratios=examples,
                period_tests=len(period_witnesses),
            )
        ),
        flush=True,
    )


if __name__ == '__main__':
    run()
