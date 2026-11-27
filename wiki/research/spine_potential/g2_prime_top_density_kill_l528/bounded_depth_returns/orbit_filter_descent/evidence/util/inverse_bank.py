"""Exact bounded-odd-budget inverse banks, retaining expensive excursions.

For fixed A odd inverse steps, affordable words have at most Z even steps,
where initial_price * 2^(A+Z) / 3^A <= theta. This bounds total even
steps, NOT the peak price or intermediate endpoint. Each generated node
passes the stronger necessary future-price test. Exhaustion is scoped to
the stated odd budget; reaching node_cap is an error, never nonexistence.
"""
from fractions import Fraction as Q

def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2

def initial():
    n = 1339440543
    x, a, b, prefix = (n, Q(1), Q(0), [])
    for _ in range(9):
        e = x % 2
        prefix.append(e)
        x = T(x)
        a, b = (3 ** e * a / 2, (3 ** e * b + e) / 2)
    a, b = (17 * a / 32, (17 * b - 75) / 32)
    y = a * n + b
    if not (y.denominator == 1 and y == 3039493405):
        raise RuntimeError('Exact obligation failed: y.denominator == 1 and y == 3039493405')
    return (n, int(y), a, b, prefix)

def bank(A, theta=Q(9, 10), node_cap=2000000):
    n, y, a0, b0, prefix = initial()
    Z = -1
    while a0 * Q(2 ** (A + Z + 1), 3 ** A) <= theta:
        Z += 1
    stack = [(y, a0, b0, 0, 0, '', a0)]
    nodes = 0
    paid = []
    while stack:
        z, a, b, odds, evens, reverse, peak = stack.pop()
        nodes += 1
        if nodes > node_cap:
            raise RuntimeError('node cap, incomplete bank')
        if not a * n + b == z:
            raise RuntimeError('Exact obligation failed: a * n + b == z')
        if a <= theta:
            forward = reverse[::-1]
            v = z
            for e in forward:
                if not v % 2 == int(e):
                    raise RuntimeError('Exact obligation failed: v % 2 == int(e)')
                v = T(v)
            if not v == y:
                raise RuntimeError('Exact obligation failed: v == y')
            paid.append({'source': z, 'price': str(a), 'offset': str(b), 'forward_word': forward, 'peak_price': str(peak), 'odd_steps': odds, 'even_steps': evens})
        if a * Q(2, 3) ** (A - odds) > theta:
            continue
        if evens < Z:
            aa, bb = (2 * a, 2 * b)
            stack.append((2 * z, aa, bb, odds, evens + 1, reverse + '0', max(peak, aa)))
        if odds < A and z % 3 == 2:
            aa, bb = (2 * a / 3, (2 * b - 1) / 3)
            stack.append(((2 * z - 1) // 3, aa, bb, odds + 1, evens, reverse + '1', max(peak, aa)))
    paid.sort(key=lambda r: Q(r['price']))
    if not len({r['source'] for r in paid}) == len(paid):
        raise RuntimeError("Exact obligation failed: len({r['source'] for r in paid}) == len(paid)")
    return {'original': n, 'endpoint': y, 'input_prefix': prefix, 'initial_price': str(a0), 'initial_offset': str(b0), 'theta': str(theta), 'odd_budget': A, 'even_bound': Z, 'visited': nodes, 'paid_count': len(paid), 'paid': paid}
