"""Exact shifted-head tails, incoming reconstruction and correction vectors.

All checks use optimization-immune obligations; no cached output is read.
"""

from util.obligations import require

import json
from collections import Counter
A = 2 ** 22
M = 3 ** 14
K = 339257
C = 10211081
O = (1, 1)

def valuation(n, p):
    require(n > 0, 'heads: n > 0')
    if p == 2:
        e = (n & -n).bit_length() - 1
        return e, n >> e
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return (e, n)

def pi(n):
    k, odd = valuation(n + 1, 2)
    s, v = valuation(odd, 3)
    require(k >= 1, 'heads: k >= 1')
    return (k + s, v)

def qstep(x):
    if x == O:
        return O
    j, v = x
    return pi(valuation(3 ** j * v - 1, 2)[1])

def core(x):
    j, v = x
    return j >= 2 and pow(3, j, 4) * v % 4 == 3

def eligible(x):
    r, v = x
    return core(x) and (pow(2, r + 22, M) * v - C) % M == 0

def pstep(x):
    require(eligible(x), 'heads: eligible(x)')
    r, v = x
    k, u = valuation((1 << r + 18) * v - K, 3)
    require(k >= 14, 'heads: k >= 14')
    p = (k - 10, u)
    require(core(p), 'heads: core(p)')
    y = ((1 << r + 22) * v - C) // M
    require(pi(y) == p and 0 < y < (1 << r) * v - 1, 'heads: pi(y) == p and 0 < y < (1 << r) * v - 1')
    require(M * ((1 << p[0]) * p[1]) < A * ((1 << r) * v), 'heads: M * ((1 << p[0]) * p[1]) < A * ((1 << r) * v)')
    h, u = p
    power, primitive = valuation(K + 3 ** (h + 10) * u, 2)
    require((power - 18, primitive) == x, 'heads: (power - 18, primitive) == x')
    return p

def push(g):
    result = Counter()
    for x, weight in g.items():
        target = qstep(x)
        if target != O:
            result[target] += weight
    return Counter({x: a for x, a in result.items() if a})

def correction(x):
    p = pstep(x)
    b = (x[0] + 1, x[1])
    prefix, z = (Counter(), p)
    for _ in range(5):
        require(z != O, 'heads: z != O')
        prefix[z] += 1
        z = qstep(z)
    require(z == b, 'heads: z == b')
    hb = Counter({b: 1, x: -1})
    if pow(3, x[0], 8) * x[1] % 8 == 3:
        hb[qstep(x)] -= 1
        require(qstep(b) == qstep(qstep(x)), 'heads: qstep(b) == qstep(qstep(x))')
    else:
        require(qstep(b) == qstep(x), 'heads: qstep(b) == qstep(x)')
    g = Counter()
    for z, weight in prefix.items():
        g[z] -= weight
    for z, weight in hb.items():
        g[z] -= weight
    g = Counter({z: weight for z, weight in g.items() if weight})
    lhs = g.copy()
    lhs.subtract(push(g))
    lhs = {z: weight for z, weight in lhs.items() if weight}
    require(lhs == {x: 1, p: -1}, 'heads: lhs == {x: 1, p: -1}')
    require(sum((abs(weight) for weight in g.values())) <= 8, 'heads: sum((abs(weight) for weight in g.values())) <= 8')
    return (p, g)

def main():
    tail_records = []
    for r in range(2, 11):
        for tail in range(13):
            modulus = 3 ** (15 + tail)
            v0 = (K + 3 ** (14 + tail)) * pow(pow(2, r + 18, modulus), -1, modulus) % modulus
            residue = 1 if r % 2 else 3
            v = v0 + modulus * ((residue - v0) * pow(modulus, -1, 4) % 4)
            x = (r, v)
            p, g = correction(x)
            require(p[0] == 4 + tail, 'heads: p[0] == 4 + tail')
            tail_records.append({'source': x, 'tail': tail, 'target': p, 'correction_norm': sum((abs(a) for a in g.values()))})
    chains = []
    for length in range(1, 21):
        modulus = 3 ** (14 * length + 1)
        carry = K * sum((A ** (length - 1 - i) * M ** i for i in range(length)))
        v0 = (carry + M ** length) * pow(pow(A, length, modulus), -1, modulus) % modulus
        v = v0 + modulus * ((3 - v0) * pow(modulus, -1, 4) % 4)
        x, initial = ((4, v), (4, v))
        for _ in range(length):
            x, _ = correction(x)
            require(x[0] == 4, 'heads: x[0] == 4')
        require(x[1] % 3 == 1 and (not eligible(x)), 'heads: x[1] % 3 == 1 and (not eligible(x))')
        require(M ** length * ((1 << x[0]) * x[1]) < A ** length * ((1 << initial[0]) * initial[1]), 'heads: M ** length * ((1 << x[0]) * x[1]) < A ** length * ((1 << initial[0]) * initial[1])')
        chains.append({'length': length, 'initial': initial, 'exit': x})
    first, g = correction((19, 1))
    require(first == (4, 28735), 'heads: first == (4, 28735)')
    require(pow(2, 2 * 3 ** 14, 3 ** 15) == 1, 'heads: pow(2, 2 * 3 ** 14, 3 ** 15) == 1')
    print(json.dumps({'tail_witnesses': len(tail_records), 'chain_lengths': [1, 20], 'first_target': first, 'max_correction_norm': max((r['correction_norm'] for r in tail_records))}, indent=2))
