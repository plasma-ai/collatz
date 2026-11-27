from math import isqrt


def tri(N):
    e = [0] * N
    i = 0
    while i * (i + 1) // 2 < N:
        e[i * (i + 1) // 2] = 1
        i += 1
    return e


def beatty(N):
    Phi = lambda n: (n + isqrt(4 * n + 4)) // 2
    return [Phi(n + 1) - Phi(n) for n in range(N)]
