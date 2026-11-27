"""Actual unit-source paid families with a four-clock reserve barrier.

n=1 mod 3**v and n=3 mod16 has literal word 1100, first forward
descent at four. The boundary proof with L11812 excludes all smaller
ancestors with extra odd count <=v at every earlier clock. An explicit
ordinary smaller source nevertheless already reaches n at clock zero.
"""
from fractions import Fraction
from pathlib import Path
import json

def step(n, q=3, c=1):
    return (q * n + c) // 2 if n % 2 else n // 2

def valuation(n, q):
    k = 0
    while n % q == 0:
        n //= q
        k += 1
    return k

def no_bounded_payment(n, t, Amax, q=3, c=1):
    r = n
    O = 0
    for _ in range(t):
        O += r % 2
        r = step(r, q, c)
    stack = [(r, 0)]
    seen = set()
    while stack:
        y, A = stack.pop()
        if (y, A) in seen:
            continue
        seen.add((y, A))
        require(y >= n, ('bounded payment exists', n, t, Amax, y, A))
        rem = Amax - A
        optimistic = Fraction(2 ** rem * ((q - 2) * y + c), q ** rem * (q - 2)) - Fraction(c, q - 2)
        if optimistic >= n:
            continue
        stack.append((2 * y, A))
        if A < Amax and (2 * y - c) % q == 0:
            z = (2 * y - c) // q
            if z > 0:
                stack.append((z, A + 1))
    return dict(t=t, O=O, Amax=Amax, nodes=len(seen), paid=False)

def family(v):
    B = 3 ** (v - 1)
    a = 1
    while 3 ** a <= 2 ** (a + B):
        a += 1
    require(a > v, 'Failed obligation: a > v')
    modulus = 2 ** (B + 4)
    u = (3 * 2 ** B + 1) * pow(3 ** a, -1, modulus) % modulus
    require(u % 2, 'Failed obligation: u % 2')
    n = (3 ** a * u - 1) // 2 ** B
    m = 2 ** a * u - 1
    require(n % 16 == 3 and valuation(n - 1, 3) == v and (n % 3 == 1) and (0 < m < n), 'Failed obligation: n % 16 == 3 and valuation(n - 1, 3) == v and (n % 3 == 1) and (0 < m < n)')
    y = m
    word = '1' * a + '0' * B
    for bit in word:
        require(y % 2 == int(bit), 'Failed obligation: y % 2 == int(bit)')
        y = step(y)
    require(y == n, 'Failed obligation: y == n')
    guards = []
    y = 2 ** B * n
    require(y == 3 ** a * u - 1, 'Failed obligation: y == 3 ** a * u - 1')
    for j in range(1, a + 1):
        require(y % 3 == 2, 'Failed obligation: y % 3 == 2')
        y = (2 * y - 1) // 3
        require(y == 2 ** j * 3 ** (a - j) * u - 1 > 0, 'Failed obligation: y == 2 ** j * 3 ** (a - j) * u - 1 > 0')
        residue = -pow(2 ** B, -1, 3 ** j) % 3 ** j
        require(n % 3 ** j == residue, 'Failed obligation: n % 3 ** j == residue')
        guards.append(dict(extra=j, residue=residue, modulus=3 ** j))
    require(y == m, 'Failed obligation: y == m')
    lam = Fraction(2 ** (a + B), 3 ** a)
    offset = Fraction(2 ** a, 3 ** a) - 1
    require(m == lam * n + offset and 0 < lam < 1 and (offset < 0), 'Failed obligation: m == lam * n + offset and 0 < lam < 1 and (offset < 0)')
    path = []
    visited = set()
    x = n
    for _ in range(100000):
        if x in visited:
            break
        visited.add(x)
        path.append(x)
        x = step(x)
    else:
        raise RuntimeError('complete-tail check hit its runtime ceiling')
    require(x in [1, 2] and set(path[-2:]) == {1, 2}, 'Failed obligation: x in [1, 2] and set(path[-2:]) == {1, 2}')
    require(''.join((str(y % 2) for y in path[:4])) == '1100', "Failed obligation: ''.join((str(y % 2) for y in path[:4])) == '1100'")
    require(all((y > n for y in path[1:4])) and path[4] < n, 'Failed obligation: all((y > n for y in path[1:4])) and path[4] < n')
    tests = []
    O = 0
    for t in range(4):
        tests.append(no_bounded_payment(n, t, O + v))
        O += path[t] % 2
    depth = lambda z: (z + 1 & -(z + 1)).bit_length() - 1
    pd = []
    for t in range(4):
        D = max((3 * depth(z) - 2 * (i - t) for i, z in enumerate(path) if i >= t))
        pd.append(dict(t=t, depth=depth(path[t]), D=D, pd=D == 3 * depth(path[t])))
    return dict(v=v, B=B, a=a, u=u, n=n, m=m, word=word, source_time=0, output_time=len(word), extra=a, slope=str(lam), offset=str(offset), guards=guards, first_descent=4, blocked_tests=tests, trajectory=path, pd_checks=pd)

def boundary():
    layer = [(Fraction(9, 8), Fraction(7, 4), 0, '')]
    layers = []
    for s in range(4):
        layers.append([dict(alpha=str(a), beta=str(b), odds=A, word=w) for a, b, A, w in layer])
        nxt = []
        for a, b, A, w in layer:
            nxt.append((2 * a, 2 * b, A, w + 'E'))
            d = (2 * b - 1) / 3
            if d.denominator & d.denominator - 1 == 0:
                nxt.append((2 * a / 3, d, A + 1, w + 'I'))
        layer = nxt
    final = {(Fraction(r['alpha']), Fraction(r['beta']), r['odds']) for r in layers[-1]}
    require(final == {(Fraction(9), Fraction(14), 0), (Fraction(3), Fraction(4), 1), (Fraction(1), Fraction(1), 2)}, 'Failed obligation: final == {(Fraction(9), Fraction(14), 0), (Fraction(3), Fraction(4), 1), (Fraction(1), Fraction(1), 2)}')
    for b in [1, 4, 14]:
        x = b
        while x != 1:
            x = step(x)
    return layers

def finite_shadow_thresholds():
    rows = []
    for J in range(0, 11):
        cap = Fraction(7, 3) * Fraction(3, 2) ** J
        B = (cap.numerator - 1) // cap.denominator
        shadows = []
        for b in range(1, B + 1):
            x, L, A = (b, 0, 0)
            seen = set()
            while x != 1:
                require(x not in seen, ('new shadow cycle', b, x))
                seen.add(x)
                A += x % 2
                L += 1
                x = step(x)
            shadows.append(dict(b=b, L=L, A=A, coefficient=str(Fraction(2) ** (L - 2 * A))))
        tau = max((r['A'] for r in shadows))
        cmin = min((Fraction(r['coefficient']) for r in shadows))
        v = tau + 1
        while cmin * Fraction(4, 3) ** v < Fraction(3, 2) ** (J + 1):
            v += 1
        rows.append(dict(J=J, B=B, tau=tau, cmin=str(cmin), sufficient_v=v, shadows=shadows))
    return rows

def require(condition, message):
    if not condition:
        raise RuntimeError(message)
