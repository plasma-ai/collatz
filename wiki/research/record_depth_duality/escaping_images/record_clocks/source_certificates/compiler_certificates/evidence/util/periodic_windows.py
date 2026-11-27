"""Finite checks of an explicit repetition-avoidance counting bound.

For a fair binary code, P(some U V^N has (N-1)|V| >=
(|U|+|V|)/16 + K) <= (32K+96)/2^K. At K=9 this is 3/4.
Every code outside these events has bounded original-root periodic bills.
This is not a statement about one ordinary positive-integer orbit.
"""


def test(bits, K=9):
    n = len(bits)
    lcp = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(n - 1, i, -1):
            if bits[i] == bits[j]:
                lcp[i][j] = 1 + lcp[i + 1][j + 1]
    best = None
    witness = None
    bad = []
    for u in range(n):
        for ell in range(1, (n - u) // 2 + 1):
            m = lcp[u][u + ell] // ell
            if m == 0:
                continue
            excess = 16 * m * ell - u - ell
            if best is None or excess > best:
                best = excess
                witness = dict(start=u, period=ell, repetitions=m + 1)
            if excess >= 16 * K:
                bad.append(dict(start=u, period=ell, repetitions=m + 1, excess=excess))
    return dict(length=n, max_sixteenfold_excess=best, witness=witness, violations=bad)
