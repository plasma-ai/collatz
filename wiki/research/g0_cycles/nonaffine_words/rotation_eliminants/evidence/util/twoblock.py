from rotation_tests import need
import random
from math import gcd

def C(W, m=3):
    K = len(W)
    P = 0
    c = 0
    for i, e in enumerate(W):
        c += m ** (K - 1 - i) * 2 ** P
        P += e
    return c

def cnt(B):
    return (len(B), sum(B))

def christoffel(n0, n1):
    n = n0 + n1
    return [0 if j * n1 % n < n0 else 1 for j in range(n)]

def run():
    rng = random.Random(5)
    ok_id = 0
    ok_mech = 0
    gcd_fail = 0
    nonco = 0
    nonco_fail = 0
    for trial in range(6000):
        m = rng.choice([3, 3, 5])
        B = [[rng.choice([1, 1, 2, 2, 3, 4]) for _ in range(rng.randint(1, 5))] for _ in range(2)]
        (k0, a0), (k1, a1) = (cnt(B[0]), cnt(B[1]))
        if k1 * a0 - k0 * a1 == 0:
            continue
        D0, D1 = (2 ** a0 - m ** k0, 2 ** a1 - m ** k1)
        C0, C1 = (C(B[0], m), C(B[1], m))
        Delta = C1 * D0 - C0 * D1
        n0, n1 = (rng.randint(1, 12), rng.randint(1, 12))
        sig = [0] * n0 + [1] * n1
        rng.shuffle(sig)
        W = sum((B[s] for s in sig), [])
        K, A = cnt(W)
        D = 2 ** A - m ** K
        if D == 0:
            continue
        T1 = 0
        k = a = 0
        for s in sig:
            kb, ab = cnt(B[s])
            if s == 1:
                T1 += m ** (K - k - kb) * 2 ** a
            k += kb
            a += ab
        need(D0 * C(W, m) == C0 * D + Delta * T1, 'exact auxiliary obligation')
        ok_id += 1
        while True:
            n0, n1 = (rng.randint(1, 40), rng.randint(1, 40))
            if gcd(n0, n1) == 1:
                break
        W = sum((B[s] for s in christoffel(n0, n1)), [])
        K, A = cnt(W)
        D = 2 ** A - m ** K
        if D == 0:
            continue
        gc = gcd(abs(D), C(W, m))
        if gcd(K, A) == 1:
            ok_mech += 1
            if Delta % gc != 0:
                gcd_fail += 1
                print('FAIL', m, B, n0, n1)
        else:
            nonco += 1
            if Delta % gc != 0:
                nonco_fail += 1
    print('exact identity D0*C(W)=C0*D+Delta*T1 on arbitrary arrangements:', ok_id)
    print('mechanical, gcd(K,A)=1: gcd(D,C(W)) divides Delta in', ok_mech - gcd_fail, 'of', ok_mech)
    print('mechanical, gcd(K,A)>1: divides in', nonco - nonco_fail, 'of', nonco)
    for name, (m, d, x0) in {'3x-1 17': (3, -1, 17), '5x+1 13': (5, 1, 13), '5x+1 17': (5, 1, 17), '5x+1 1': (5, 1, 1)}.items():
        W = []
        x = x0
        while True:
            y = m * x + d
            e = (y & -y).bit_length() - 1
            x = y >> e
            W.append(e)
            if x == x0:
                break
        K, A = cnt(W)
        print(name, W, '|D|=', abs(2 ** A - m ** K))
    need(ok_id == 5480 and ok_mech == 3843 and (nonco == 1637) and (gcd_fail == 0) and (nonco_fail == 0), 'complete two-block domain')
    return {'completed': True}
