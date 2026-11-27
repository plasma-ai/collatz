from rotation_tests import need
import random, sys
from math import gcd, comb
from theta import C, theta

def run():
    rng = random.Random(11)
    n = 0
    for trial in range(3000):
        m = rng.choice([3, 5])
        K = rng.randint(2, 30)
        W = [rng.choice([1, 1, 2, 2, 3]) for _ in range(K)]
        A = sum(W)
        if gcd(K, A) != 1 or 2 ** A == m ** K:
            continue
        D = abs(2 ** A - m ** K)
        if D == 1:
            continue
        for Kp in range(1, K + 1):
            if (Kp * A - 1) % K == 0:
                break
        Ap = (Kp * A - 1) // K
        Dp = 2 ** Ap - m ** Kp
        P = [0]
        for e in W[:-1]:
            P.append(P[-1] + e)
        h = [(K * P[i] - A * i + A * i % K) // K for i in range(K)]
        r = [A * i % K for i in range(K)]
        lo = min(h)
        eta = [0] * K
        for i in range(K):
            eta[r[i]] = h[i] - lo
        M = [sum((comb(rr, k) * 2 ** eta[rr] for rr in range(K))) for k in range(K)]
        lhs = sum((Dp ** k * m ** (Kp * (K - 1 - k)) * M[k] for k in range(K)))
        D_, t = theta(K, A, m)
        Y = pow(t, -1, D)
        G = sum((pow(2, eta[rr], D) * pow(Y, rr, D) for rr in range(K))) % D
        need((lhs - m ** (Kp * (K - 1)) * G) % D == 0, 'exact auxiliary obligation')
        need((C(W, m) % D == 0) == (lhs % D == 0), 'exact auxiliary obligation')
        n += 1
    print('moment identity and admission equivalence:', n, 'words passed')
    need(n == 1766, 'complete eligible moment domain')
    return {'completed': True}
