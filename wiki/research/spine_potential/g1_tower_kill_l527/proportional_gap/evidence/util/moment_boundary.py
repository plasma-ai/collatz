"""Exact inhomogeneous completion of the three-moment recurrence."""

import sys, json
from util.asymmetric_windows import (
    ONE,
    ZERO,
    mul,
    power,
    inv,
    monomial,
    polymul,
    require,
)


def run(h, a):
    m = 18 * h // 5
    D = h // 6
    ms = [m + D, m + D + 1]
    Ms = [m + h, m + h]
    q = monomial(26, a)
    zs = [monomial(295, a**11), monomial(275, a**10)]
    H = [ONE]
    for s in range(2):
        for K in range(ms[s] + 1, Ms[s] + 1):
            H = polymul(H, [-mul(power(q, -K), inv(zs[s])), ONE])
    N = len(H) - 1
    us = [mul(power(q, -ms[s]), inv(zs[s])) for s in range(2)]
    ws = [mul(power(q, -(Ms[s] + 1)), inv(zs[s])) for s in range(2)]
    Em = polymul([-us[0], ONE], [-us[1], ONE])
    Ep = polymul([-ws[0], ONE], [-ws[1], ONE])
    partial = []
    for s in range(2):
        pp = [ZERO]
        for k in range(ms[s] + 1):
            pp.append(pp[-1] + mul(power(q, k * (k - 1) // 2), power(zs[s], k)))
        partial.append(pp)

    def source(P):
        av = [mul(c, power(q, -i * (i + 1) // 2)) for i, c in enumerate(P)]
        return [sum(av, ZERO)] + [
            sum(
                (
                    mul(av[i], partial[s][ms[s] - i + 1])
                    for i in range(min(ms[s] + 1, len(av)))
                ),
                ZERO,
            )
            for s in range(2)
        ]

    checks = 0
    first = []
    for j in range(max(ms) - N + 3):
        V = [ZERO] * j + polymul(H, Em)
        tail = [ZERO] * (j + 1) + polymul(H, Ep)
        P = [
            (V[i] if i < len(V) else ZERO)
            - mul(power(q, N + j + 3), tail[i] if i < len(tail) else ZERO)
            for i in range(max(len(V), len(tail)))
        ]
        F = source(P)
        require(not F[0], 'A recurrence is homogeneous for every tested j')
        for s in range(2):
            k = ms[s]
            forcing = mul(power(q, k * (k - 1) // 2), power(zs[s], k))
            forcing = mul(
                forcing,
                sum(
                    (mul(V[i], power(us[s], i)) for i in range(min(k + 1, len(V)))),
                    ZERO,
                ),
            )
            require(F[s + 1] == forcing, 'complete boundary forcing identity')
            if j <= k - N - 2:
                require(not forcing, 'precise homogeneous range')
            if j == k - N - 1:
                expected = -mul(power(q, -k * (k + 3) // 2), inv(zs[s]))
                require(
                    forcing == expected and forcing,
                    'first forced moment is the nonzero monomial',
                )
                first.append(dict(source=s, j=j, cutoff=k))
            checks += 1
    print(
        json.dumps(dict(h=h, a=a, common_degree=N, checks=checks, first_forcing=first)),
        flush=True,
    )


if __name__ == '__main__':
    for a, h in [(3, 6), (3, 12), (5, 6)]:
        run(h, a)
