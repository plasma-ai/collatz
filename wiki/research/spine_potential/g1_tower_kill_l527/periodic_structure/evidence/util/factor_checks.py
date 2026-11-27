"""Exact counterexample tests and clock-targeted checks. Author-recorded finite evidence."""
from __future__ import annotations

import json
from itertools import combinations, product
from math import comb
from pathlib import Path

from checks import check

OUT = Path(__file__).resolve().parent.parent / 'output'


def v2(n):
    check(n, 'n')
    n = abs(n)
    return (n & -n).bit_length() - 1


def numerator(w, Q):
    S, a = (0, 0)
    for i, k in enumerate(w):
        S += Q ** (len(w) - 1 - i) * 2**a
        a += k
    return S


def compositions(N, t):
    for cuts in combinations(range(1, N), t - 1):
        marks = (0,) + cuts + (N,)
        yield tuple(marks[i + 1] - marks[i] for i in range(t))


def minbank_bound(Q, s, t, N):
    X = 2**N

    def admissible(m):
        if s == 1:
            return (Q * m + 1) ** t >= X * m**t
        return (Q * m - 1) ** t <= X * m**t

    lo, hi = (0, 1)
    while admissible(hi):
        lo, hi = (hi, 2 * hi)
    while hi - lo > 1:
        m = (hi + lo) // 2
        if admissible(m):
            lo = m
        else:
            hi = m
    return lo


def at_clock(q, d, s, t, N, h=1):
    Q = q**d
    cap = minbank_bound(Q, s, t, N)
    cycles = []
    for m0 in range(1, cap + 1, 2):
        if m0 % q == 0:
            continue
        m = m0
        word = []
        banks = []
        for i in range(t):
            banks.append(m)
            n = Q * m + s
            k = v2(n)
            m = n >> k
            word.append(k)
            if k < h or sum(word) + h * (t - i - 1) > N or m < m0:
                break
        else:
            if m == m0 and sum(word) == N:
                S = numerator(word, Q)
                D = 2**N - Q**t
                check(s * S == m0 * D, 's * S == m0 * D')
                cycles.append(dict(source=m0, word=word, banks=banks))
    if comb(N - 1, t - 1) < 20000:
        direct = sorted(
            {
                s * numerator(w, Q) // (2**N - Q**t)
                for w in compositions(N, t)
                if numerator(w, Q) % (2**N - Q**t) == 0
            }
        )
        check(
            sorted({m for c in cycles for m in c['banks']}) == direct,
            "sorted({m for c in cycles for m in c['banks']}) == direct",
        )
    return dict(
        q=q,
        d=d,
        s=s,
        t=t,
        N=N,
        minbank_upper=cap,
        word_count=comb(N - 1, t - 1),
        cycles=cycles,
    )


def inverse_identity():
    count = 0
    classes = {}
    examples = {}
    for E0 in range(1, 7):
        H0 = 2**E0
        H = H0 * H0
        for Y1, Y2 in product(range(3, 32, 2), repeat=2):
            for s1, s2 in product((-1, 1), repeat=2):
                z1 = s1 * pow(Y1, -1, H0) % H0
                z2 = s2 * pow(Y2, -1, H0) % H0
                w1 = (Y1 * z1 - s1) // H0
                w2 = (Y2 * z2 - s2) // H0
                L = s2 * w1 + s1 * w2
                q = L + H0 * w1 * w2
                defect = Y1 * Y2 * z1 * z2 - s1 * s2
                check(defect == H0 * q and defect, 'defect == H0 * q and defect')
                exact = v2(defect) == 2 * E0
                check(
                    exact == ((L + H0 * w1 * w2) % (2 * H0) == H0),
                    'exact == ((L + H0 * w1 * w2) % (2 * H0) == H0)',
                )
                key = f'{w1 % 2}{w2 % 2}'
                classes[key] = classes.get(key, 0) + 1
                if w1 % 2 and w2 % 2:
                    check(exact == (L % (2 * H0) == 0), 'exact == (L % (2 * H0) == 0)')
                elif (w1 + w2) % 2:
                    check(v2(defect) == E0, 'v2(defect) == E0')
                else:
                    check(
                        exact == (L % (2 * H0) == H0), 'exact == (L % (2 * H0) == H0)'
                    )
                if exact:
                    check(
                        z1 * z2 == s1 * s2 * pow(Y1 * Y2, -1, H) % H,
                        'z1 * z2 == s1 * s2 * pow(Y1 * Y2, -1, H) % H',
                    )
                    examples.setdefault(key, [E0, Y1, Y2, s1, s2, z1, z2, w1, w2])
                count += 1
    return dict(cases=count, quotient_parities=classes, exact_examples=examples)


def specializations():
    Q = 3
    blocks = ((1, 3), (1, 3), (3, 1), (3, 1))
    cs = [numerator(w, Q) for w in blocks]
    check(cs[0] - cs[1] + cs[2] - cs[3] == 0, 'cs[0] - cs[1] + cs[2] - cs[3] == 0')
    X, Y = (16, 9)
    w = sum(blocks, ())
    S = numerator(w, Q)
    D = X**4 - Y**4
    check(
        S % (X + Y) == 0 and w != w[4:] + w[:4] and S % D,
        'S % (X + Y) == 0 and w != w[4:] + w[:4] and S % D',
    )
    check(3 * 1 + 1 == 2**2 * 1, '3 * 1 + 1 == 2 ** 2 * 1')
    return dict(
        nonperiodic_formal=dict(
            Q=Q,
            blocks=blocks,
            numerators=cs,
            S=S,
            Delta=D,
            formal_factor=X + Y,
            residual_numerator=S // (X + Y),
            residual_denominator=D // (X + Y),
        ),
        sharpness_degenerate=dict(G=4, W0=1, P=[1, 1], count=1, bound=1),
    )


def main():
    cells = [
        (3, 3, 1, 5, 24),
        (3, 4, 1, 14, 89),
        (3, 3, -1, 4, 19),
        (3, 4, -1, 3, 19),
        (5, 3, 1, 30, 209),
        (5, 4, 1, 38, 353),
    ]
    controls = [
        (3, 1, 1, 1, 2),
        (3, 1, -1, 2, 3),
        (3, 2, -1, 1, 3),
        (5, 1, 1, 2, 5),
        (5, 1, 1, 3, 7),
    ]
    res = dict(
        inverse_identity=inverse_identity(),
        specializations=specializations(),
        cells=[at_clock(*x) for x in cells],
        controls=[at_clock(*x) for x in controls],
    )
    check(
        all(row['cycles'] for row in res['controls']),
        "all((row['cycles'] for row in res['controls']))",
    )
    (OUT / 'factor_checks.json').write_text(json.dumps(res, indent=2) + '\n')
    print(json.dumps(res, indent=2))


if __name__ == '__main__':
    main()
