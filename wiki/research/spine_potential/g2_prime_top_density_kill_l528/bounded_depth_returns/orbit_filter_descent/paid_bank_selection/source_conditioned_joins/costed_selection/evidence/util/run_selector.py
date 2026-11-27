"""An exact one-run selector at unchanged actual returns.

Bounds are derived from 0<m<n, not chosen search ceilings. Positive-three
outputs have word 1**a 0**b after removing optional initial even steps.
The native 3x-1 and 5x+1 formulas retain their own constants and guards.
"""
from pathlib import Path
import json

def step(n, q=3, c=1):
    return (q * n + c) // 2 if n % 2 else n // 2

def select(n, r, q=3, c=1):
    if r < n:
        return [dict(m=r, A=0, L=0, word='')]
    require(n >= 3 and r >= n, 'Failed obligation: n >= 3 and r >= n')
    H = (q - 2) * (n - 1) + c
    amax = H.bit_length() - 1
    b = 0
    rows = []
    while 2 ** amax * ((q - 2) * 2 ** b * r + c) <= q ** amax * H:
        P = (q - 2) * 2 ** b * r + c
        u = P
        for a in range(1, amax + 1):
            if u % q:
                break
            u //= q
            numerator = 2 ** a * u - c
            if numerator % (q - 2):
                continue
            m = numerator // (q - 2)
            if not 0 < m < n:
                continue
            x = m
            word = '1' * a + '0' * b
            for bit in word:
                require(x % 2 == int(bit), 'Failed obligation: x % 2 == int(bit)')
                x = step(x, q, c)
            require(x == r, 'Failed obligation: x == r')
            x = 2 ** b * r
            guards = []
            for j in range(a):
                require((2 * x - c) % q == 0, 'Failed obligation: (2 * x - c) % q == 0')
                before = x
                x = (2 * x - c) // q
                require(x > 0, 'Failed obligation: x > 0')
                guards.append(dict(before=before, after=x))
            require(x == m, 'Failed obligation: x == m')
            rows.append(dict(m=m, A=a, L=a + b, b=b, word=word, guards=guards))
        b += 1
    return rows

def actual_test(n):
    x, O = (n, 0)
    cuts = []
    for t in range(100000):
        rows = select(n, x)
        cuts.append(dict(t=t, r=x, O=O, outputs=rows))
        if x < n:
            break
        O += x % 2
        x = step(x)
    else:
        raise RuntimeError('source first-descent runtime ceiling')
    return dict(n=n, first_descent=t, first_one_run=next((c['t'] for c in cuts if c['outputs'])), cuts=cuts)

def require(condition, message):
    if not condition:
        raise RuntimeError(message)
