"""Literal original-pd q=3 completion, both coefficients and full content."""

from math import gcd

from util.finite_shadows import complete, need, v2
from util.selected_images import bank
from util.completion_phase import phase


def run():
    ob = complete(27)
    old = [3, 4, 5, 6, 7, 9, 11, 14]
    selected = bank(ob, old, 1, 0)
    need(int(selected['d']) == 1, 'unit original odd class')
    coeff = {t: 3 * int(g) for t, g in zip(old, selected['image_lifts'][0])}
    j, T, m = 27, 46, 1
    k = [o - e for o, e in zip(ob['O'], ob['ell'])]
    code = lambda t: [
        (ob['z'][t + s] // 3 ** ob['ell'][t + s], k[t + s] - k[t]) for s in range(m + 2)
    ]
    need(code(j) == code(T), 'later actual normalized repeat')
    coeff[j] = coeff.get(j, 0) - 1
    coeff[T] = coeff.get(T, 0) + 1
    starts = sorted(t for t in ob['pd'] if old[0] <= t <= T)
    gamma = [coeff.get(t, 0) for t in starts]
    need(set(coeff) <= set(starts), 'all support is original global pd')
    rows = [
        [
            3 ** (phase(s)[0] - k[t + s] + k[t])
            * (ob['z'][t + s] // 3 ** ob['ell'][t + s])
            for t in starts
        ]
        for s in range(m + 2)
    ]
    N = [sum(g * v for g, v in zip(gamma, row)) for row in rows]
    delta = [
        2 * N[s + 1] - 3 ** (phase(s + 1)[0] - phase(s)[0]) * N[s] for s in range(m + 1)
    ]
    need(sum(gamma) == 0 and delta[0] == 0 and delta[1] % 2, 'same selected class')
    need(N[0] == 3 * 2**m, 'fixed nonzero q=3')
    A = B = 0
    for t, g in zip(starts, gamma):
        M = 3 ** ob['ell'][t]
        residue = ob['z'][t] % M
        const = (ob['E'][t] - 2**t * residue) // M
        need(const * M == ob['E'][t] - 2**t * residue, 'complete residue constant')
        A += g * 3 ** k[t] * 2 ** (T - t)
        B += g * const * 2 ** (T - t)
    need(
        A % 2 and A * 28 + B == 3 * 2 ** (T + m), 'odd source, full nonzero evaluation'
    )
    G = gcd(A, B)
    need(G == 3, 'complete content is exactly three')
    a, b = A // G, B // G
    need(
        a * 28 + b == 2 ** (T + m) and v2(a * 28 + b) == T + m,
        'same-index primitive precision',
    )
    need(2 ** (T + m) <= 28 * (abs(a) + abs(b)), 'fixed positive integer consumer')
    out = dict(
        seed=27,
        starts=starts,
        gamma=gamma,
        m=m,
        h=0,
        T=T,
        A=A,
        B=B,
        N0=N[0],
        content=G,
        primitive=[a, b],
        precision=T + m,
        companion_code=code(j),
        original_words=['110', '001'],
    )
    return out
