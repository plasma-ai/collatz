from rotation_tests import need
import random, math, sys
from math import gcd

def C(W, m=3):
    K = len(W)
    P = 0
    c = 0
    for i, e in enumerate(W):
        c += m ** (K - 1 - i) * 2 ** P
        P += e
    return c

def egcd(a, b):
    if b == 0:
        return (a, 1, 0)
    g, x, y = egcd(b, a % b)
    return (g, y, x - a // b * y)

def theta(K, A, m=3):
    D = abs(2 ** A - m ** K)
    g, a, b = egcd(K, A)
    need(g == 1, 'exact auxiliary obligation')
    t = pow(2, a, D) * pow(m, b, D) % D
    return (D, t)

def fwd(W, d, x, m=3):
    out = [x]
    for e in W[:-1]:
        y = m * x + d
        need(y % 2 ** e == 0, 'exact auxiliary obligation')
        x = y >> e
        out.append(x)
    return out

def heights(W):
    K = len(W)
    A = sum(W)
    P = [0]
    for e in W[:-1]:
        P.append(P[-1] + e)
    return [(K * P[i] - A * i + A * i % K) // K for i in range(K)]

def word_of(m, d, x0):
    W = []
    x = x0
    while True:
        y = m * x + d
        e = (y & -y).bit_length() - 1
        x = y >> e
        W.append(e)
        if x == x0 or len(W) > 200:
            return W

def run():
    rng = random.Random(7)
    bad = 0
    nmech = 0
    for trial in range(4000):
        m = rng.choice([3, 3, 3, 5])
        K = rng.randint(2, 40)
        W = [rng.choice([1, 1, 2, 2, 3, 4]) for _ in range(K)]
        A = sum(W)
        if gcd(K, A) != 1 or 2 ** A == m ** K:
            continue
        D, t = theta(K, A, m)
        if D == 1:
            continue
        need(pow(t, K, D) == 2 % D and pow(t, A, D) == m % D, 'exact auxiliary obligation')
        P = [0]
        for e in W[:-1]:
            P.append(P[-1] + e)
        s = [A * (K - 1 - i) + K * P[i] for i in range(K)]
        need(sum((pow(t, x, D) for x in s)) % D == C(W, m) % D, 'exact auxiliary obligation')
        for Kp in range(1, K):
            if (Kp * A - 1) % K == 0 or (Kp * A + 1) % K == 0:
                eps = 1 if (Kp * A - 1) % K == 0 else -1
                Ap = (Kp * A - eps) // K
                need(t == pow(pow(m, Kp, D) * pow(2, -Ap, D) % D, eps, D), 'exact auxiliary obligation')
                break
    for m in (3, 5):
        for K in range(2, 60):
            for A in range(K + 1, 2 * K + K // 2 + 3):
                if gcd(K, A) != 1 or 2 ** A == m ** K:
                    continue
                D = abs(2 ** A - m ** K)
                for rho in range(K):
                    P = [(i * A + rho) // K - rho // K for i in range(K + 1)]
                    W = [P[i + 1] - P[i] for i in range(K)]
                    nmech += 1
                    if gcd(C(W, m), D) != 1:
                        bad += 1
                        print('mechanical with q<D', m, K, A, W)
    print('theta-form and Farey identity: 4000 random trials passed')
    print('mechanical words checked:', nmech, 'with conductor below |D|:', bad)
    ctrl = {'3x-1 {5,7}': (3, -1, [1, 2], 5), '3x-1 17-cycle': (3, -1, None, 17), '5x+1 {1,3}': (5, 1, [1, 4], 1), '5x+1 {13,33,83}': (5, 1, None, 13), '5x+1 {17,43,27}': (5, 1, [1, 3, 3], 17), '-1 for 3x+1 (3x-1 conj)': (3, -1, [1], 1)}
    for name, (m, d, W, x0) in ctrl.items():
        W = word_of(m, d, x0)
        K = len(W)
        A = sum(W)
        D = 2 ** A - m ** K
        c = C(W, m)
        print(name, 'W=', W, 'K,A=', K, A, 'D=', D, 'C=', c, 'q=', abs(D) // gcd(abs(D), c), 'heights', heights(W))
    need(bad == 0 and nmech == 134548, 'complete mechanical-word domain')
    return {'completed': True}
