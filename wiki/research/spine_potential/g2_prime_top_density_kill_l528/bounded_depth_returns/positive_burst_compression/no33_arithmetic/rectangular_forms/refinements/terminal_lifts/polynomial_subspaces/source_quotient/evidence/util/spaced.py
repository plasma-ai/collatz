import json
from itertools import product

import flint
from common import data, det_poly, pair, require, setup, v

"""First tests of the uniformly priced rank-two quotient area.

Even columns are separated by two. The discrete curvature of u is
nonnegative, and two consecutive curvatures cannot both vanish. This
makes the maximum-degree assignment strictly reverse-ordered.
"""
flint.ctx.threads = 1


def test_word(word, n, exact):
    M, C, u, _ = setup(word, n)
    cols = list(range(0, 2 * n + 1, 2))
    degrees = []
    polys = []
    for missing in range(n + 1):
        use = [k for j, k in enumerate(cols) if j != missing]
        U = [[u(i - k) for k in use] for i in range(1, n + 1)]
        top = sum((U[i][n - 1 - i] for i in range(n)))
        degrees.append(top)
        if exact:
            P = det_poly(U)
            require(
                P.degree() == top and abs(int(P[top])) == 1,
                "P.degree() == top and abs(int(P[top])) == 1",
            )
            polys.append((-1) ** missing * P)
    for j in range(n + 1):
        t = n - j
        expected = (
            4 * n * t
            - 3 * t * t
            - sum(
                (
                    word[M + 3 * i - 2 * n - 2] + word[M + 3 * i - 2 * n - 1]
                    for i in range(1, t + 1)
                )
            )
        )
        require(
            degrees[j] - degrees[-1] == expected, "degrees[j] - degrees[-1] == expected"
        )
    Dmax = max(degrees)
    Dlast = degrees[-1]
    Daug = u(-2 * n) + Dlast
    require(
        2 * (Dmax - Dlast) <= 8 * n * n // 3, "2 * (Dmax - Dlast) <= 8 * n * n // 3"
    )
    require(
        max((degrees[j] + u(-cols[j]) for j in range(n + 1))) == Daug,
        "max((degrees[j] + u(-cols[j]) for j in range(n + 1))) == Daug",
    )
    require(
        [j for j in range(n + 1) if degrees[j] + u(-cols[j]) == Daug] == [n],
        "[j for j in range(n + 1) if degrees[j] + u(-cols[j]) == Daug] == [n]",
    )
    if exact:
        q = flint.fmpq(8, 9)
        r = [int(9**Dmax * P(q)) for P in polys]
        for i in range(1, n + 1):
            require(
                sum((x * q ** u(i - k) for x, k in zip(r, cols))) == 0,
                "sum((x * q ** u(i - k) for x, k in zip(r, cols))) == 0",
            )
        m0 = sum((x * q ** u(-k) for x, k in zip(r, cols)))
        require(
            v(m0.p, 3) - v(m0.q, 3) == 2 * (Dmax - Daug),
            "v(m0.p, 3) - v(m0.q, 3) == 2 * (Dmax - Daug)",
        )
        a = 2 ** (3 * M + 7)
        b = 3 ** (2 * M + 5)
        Q = sum((x * flint.fmpq(a, b) ** k for x, k in zip(r, cols)))
        require(
            Q and v(Q.p, 3) - v(Q.q, 3) == -(2 * n) * (2 * M + 5) + 2 * (Dmax - Dlast),
            "Q and v(Q.p, 3) - v(Q.q, 3) == -(2 * n) * (2 * M + 5) + 2 * (Dmax - Dlast)",
        )
        P, QQ = pair(r, cols, M, C, n)
        require(QQ == Q and P, "QQ == Q and P")
        Dlastprefix = (M - 2 * n) ** 2 + 4 * (M - 2 * n) + 2 * C[M - 2 * n]
        require(
            v(P.p, 3) - v(P.q, 3) - v(Q.p, 3) + v(Q.q, 3) == -Dlastprefix,
            "v(P.p, 3) - v(P.q, 3) - v(Q.p, 3) + v(Q.q, 3) == -Dlastprefix",
        )
    return Dmax - Dlast


count = 0
for n in range(2, 5):
    for bits in product((0, 1), repeat=3 * n):
        word = [0] * (25 * n + 20)
        word[16 * n : 19 * n] = bits
        test_word(word, n, False)
        count += 1
print(
    json.dumps(dict(kind="all_local_words", cases=count, orders=[2, 3, 4])), flush=True
)
for n in (2, 3, 6, 9):
    for name in ("tm", "p10", "rnd", "zero", "one"):
        spread = test_word(data(name, n), n, True)
        print(
            json.dumps(
                dict(
                    kind="exact_even_cofactors",
                    n=n,
                    word=name,
                    twice_spread=2 * spread,
                    upper=8 * n * n // 3,
                )
            ),
            flush=True,
        )
for n in (2, 3, 6, 12, 24, 36, 100):
    M = 18 * n
    d = 2 * n
    D0 = 2 * n * n - n
    Tlow = 256 * n * n + 64 * n - 8 * n * n // 3
    a = 2 ** (3 * M + 7)
    b = 3 ** (2 * M + 5)
    numerator = 3 ** (2 * Tlow)
    denominator = (a + b) ** (2 * (n - 1)) * d * 9 ** (2 * D0)
    budget = (2 * n + 1) * (9 ** (n * n + 1) * 2 ** (16 * n * n)) ** 2
    require(
        numerator > denominator * budget**2, "numerator > denominator * budget ** 2"
    )
    print(
        json.dumps(
            dict(
                kind="exact_area_price",
                n=n,
                area_log_lower=(numerator.bit_length() - denominator.bit_length() - 1)
                / 2,
                squared_radius_bits=budget.bit_length(),
                passes=True,
            )
        ),
        flush=True,
    )
