from math import gcd
from .checks import require


def run(n, E, B):
    D = 2**E - 3**n
    p3 = [3**k for k in range(n + 1)]
    p2 = [2**k for k in range(E + 1)]
    results = []
    visits = 0

    def rec(k, A, N, lo_num, lo_den, w):
        nonlocal visits
        visits += 1
        r = n - k
        if p3[r] * N + p2[A] * (p3[r] - p2[r]) > B:
            return
        if k == n:
            if A == E and N * lo_den >= D * lo_num:
                results.append((N, gcd(N, D), w))
            return
        rem = n - k - 1
        choices = (E - A,) if rem == 0 else range(1, E - A - rem + 1)
        NN = 3 * N + p2[A]
        for a in choices:
            AA = A + a
            dd = p2[AA] - p3[k + 1]
            if dd <= 0 or D * NN > B * dd:
                continue
            ln, ld = (NN, dd) if NN * lo_den > lo_num * dd else (lo_num, lo_den)
            rec(k + 1, AA, NN, ln, ld, w + (a,))

    rec(0, 0, 0, 0, 1, ())
    results.sort()
    for N, g, w in results:
        NN = 0
        A = 0
        for a in w:
            NN = 3 * NN + 2**A
            A += a
        require(NN == N and A == E, 'required: NN == N and A == E')
        u = N
        mx = u
        for a in w:
            require((3 * u + D) % 2**a == 0, 'required: (3 * u + D) % 2 ** a == 0')
            v = (3 * u + D) // 2**a
            require(v % 2 == 1, 'required: v % 2 == 1')
            u = v
            mx = max(mx, u)
        require(
            u == N and mx == N and (N <= B), 'required: u == N and mx == N and (N <= B)'
        )
    return (D, visits, results)
