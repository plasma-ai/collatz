"""Exact first tests of sparse relations and Pade cofactor rigidity.

Visits all multisets of at most three columns and compares each sum with
its first stored representative. This is not every signed vector of l1
norm <= 6 or every pair in a collision class. Up to 32 distinct resulting
relations are retained, and every retained pair is checked. No source resets.
"""
import itertools
from fractions import Fraction as F

def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return out

def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a

def pade(e, c, h, K):
    need(all((sum((c[j] * e[i + j] for j in range(K + 1))) == 0 for i in range(h))), 'exact sparse/Pade obligation')
    ct = c[::-1]
    P = mul(e[:K], ct)[:K]
    return (ct, P)

def cofactor(e, c1, c2, h, K):
    a, P = pade(e, c1, h, K)
    b, Q = pade(e, c2, h, K)
    u, v = (mul(P, b), mul(Q, a))
    v += [0] * (len(u) - len(v))
    u += [0] * (len(v) - len(u))
    D = [x - y for x, y in zip(u, v)]
    need(all((x == 0 for x in D[:K + h])), 'exact sparse/Pade obligation')
    return trim(D[K + h:])

def words(N):
    fib = '0'
    while len(fib) < N:
        fib = ''.join(('01' if c == '0' else '0' for c in fib))
    pd, pf = ([], [])
    for n in range(1, N + 1):
        j = n
        v = 0
        while j % 2 == 0:
            j //= 2
            v += 1
        pd.append(v % 2)
        pf.append(int(j % 4 == 1))
    return {'fibonacci_sturmian': list(map(int, fib[:N])), 'thue_morse': [n.bit_count() % 2 for n in range(N)], 'period_doubling': pd, 'paperfolding': pf}

def sparse(e, h, K):
    cols = [sum((e[i + j] << 2 * i for i in range(h))) for j in range(K + 1)] + [0]
    table, cs, seen = ({}, [], set())
    collisions = 0
    for t in itertools.combinations_with_replacement(range(K + 2), 3):
        v = sum((cols[j] for j in t))
        if v not in table:
            table[v] = t
            continue
        c = [0] * (K + 1)
        for j in t:
            if j <= K:
                c[j] += 1
        for j in table[v]:
            if j <= K:
                c[j] -= 1
        if not any(c):
            continue
        collisions += 1
        if next((x for x in c if x)) < 0:
            c = [-x for x in c]
        cc = tuple(c)
        if cc not in seen:
            seen.add(cc)
            if len(cs) < 32:
                cs.append(c)
    pairs = []
    for i, j in itertools.combinations(range(len(cs)), 2):
        D = cofactor(e, cs[i], cs[j], h, K)
        ev = sum((F(x) * F(8, 9) ** k for k, x in enumerate(D)))
        height = max(map(abs, D), default=0)
        need(height >= 8 or ev != 0 or (not D), 'exact sparse/Pade obligation')
        pairs.append({'i': i, 'j': j, 'D': D, 'height': height, 'beta_zero': ev == 0})
    q, p, N = (8, 9, len(e))
    A = sum((e[t] * p ** (N - 1 - t) * q ** t for t in range(N)))
    z0 = -A * pow(p, -N, q ** N) % q ** N
    if z0 == 0:
        z0 = q ** N
    Z = [z0]
    for digit in e:
        numerator = p * Z[-1] + digit
        need(numerator % q == 0, 'exact sparse/Pade obligation')
        Z.append(numerator // q)
    source_vectors = []
    for c in cs:
        S0 = sum((c[j] * Z[j] for j in range(K + 1)))
        need(S0 % q ** h == 0, 'exact sparse/Pade obligation')
        price = F((K + 1) * max(map(abs, c)) * (z0 + 1)) * F(p, q) ** K / q ** h
        need(not (S0 and price < 1), 'exact sparse/Pade obligation')
        source_vectors.append({'S0': S0, 's': S0 // q ** h, 'price': str(price), 'price_lt_one': price < 1})
    return {'h': h, 'K': K, 'digits': e, 'Z0': z0, 'source_vectors': source_vectors, 'multisets': (K + 4) * (K + 3) * (K + 2) // 6, 'collision_relations': collisions, 'unique_relations': len(seen), 'retained': cs, 'pairs': pairs, 'D_zero': sum((not r['D'] for r in pairs)), 'D_nonzero': sum((bool(r['D']) for r in pairs)), 'D_nonzero_beta_zero': sum((bool(r['D']) and r['beta_zero'] for r in pairs)), 'max_D_height': max((r['height'] for r in pairs), default=0)}

def need(condition, label):
    if not condition:
        raise RuntimeError(label)
