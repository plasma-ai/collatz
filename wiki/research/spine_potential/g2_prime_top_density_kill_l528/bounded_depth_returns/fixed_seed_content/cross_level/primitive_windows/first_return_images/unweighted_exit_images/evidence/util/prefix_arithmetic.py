"""Elementary shifted-prefix arithmetic and retained family definitions."""
from math import gcd

def orbit_pairs(y, n, p=3, beta=1):
    a, E, z = 1, 0, y
    out = [(a, E, z)]
    for j in range(n):
        if z % 2 == 0:
            a, E, z = p * a, p * E, p * z // 2
        else:
            E, z = E + beta * 2**j, (z + beta) // 2
        out.append((a, E, z))
    return out

def v2(n):
    if not n:
        raise ValueError("valuation of zero")
    n = abs(n); c = 0
    while n % 2 == 0:
        n //= 2; c += 1
    return c

def oddpart(n):
    n = abs(n)
    while n and n % 2 == 0:
        n //= 2
    return n

def evaluate(c, y, pr):
    n = len(c)
    s = sum(c[j] * pr[j][0] for j in range(n))
    F0 = (s, sum(c[j] * pr[j][1] for j in range(n)))
    if not (F0[0] * y + F0[1] == 0):
        raise AssertionError('Failed obligation: F0[0] * y + F0[1] == 0')
    A = sum(c[j] * pr[j + 1][0] for j in range(n))
    Bc = sum(c[j] * pr[j + 1][1] for j in range(n))
    val = A * y + Bc
    if s % 2 == 0 or val == 0:
        return None
    g = oddpart(gcd(A, Bc))
    Q = 2**v2(val) * g / (abs(A) + abs(Bc))
    return dict(B=sum(abs(x) for x in c), Q=Q, prec=v2(val), g=g, s=s)

def image(c, pr):
    n = len(c)
    s = sum(c[j] * pr[j][0] for j in range(n))
    A = sum(c[j] * pr[j + 1][0] for j in range(n))
    Bc = sum(c[j] * pr[j + 1][1] for j in range(n))
    return s, A, Bc

def family(K, w):
    if not (w % 2 == 0 and (2 ** K * (w - 1) + 1) % 9 == 0):
        raise AssertionError('Failed obligation: w % 2 == 0 and (2 ** K * (w - 1) + 1) % 9 == 0')
    y = (2**(K + 4) * (w - 1) - 2) // 9
    zs = [t[2] for t in orbit_pairs(y, K + 4)]
    word = ''.join('E' if z % 2 == 0 else 'C' for z in zs[:K + 4])
    if not (word == 'ECCE' + 'C' * K):
        raise AssertionError("Failed obligation: word == 'ECCE' + 'C' * K")
    if not (zs[K + 4] == w):
        raise AssertionError('Failed obligation: zs[K + 4] == w')
    return y
