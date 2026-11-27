"""Exact finite controls for the stated representations, not H1 realizers."""
from __future__ import annotations
import json
import math
from pathlib import Path
from common import require
from paths import OUT, WORD_ASSET
HERE = OUT
ASSET = WORD_ASSET

def lg(n):
    q = max(n.bit_length() - 53, 0)
    return q + math.log2(n >> q)

def run():
    height_rows = []
    for r in json.loads(ASSET.read_text()):
        es = r['edges']
        N = sum((e['K'] for e in es))
        S = sum((e['D'] for e in es))
        M = es[0]['m']
        m = es[-1]['m2']
        B = (m << N) - 3 ** S * M
        require(B > 0 and math.gcd(B, 6) == 1, 'B > 0 and math.gcd(B, 6) == 1')
        g = math.gcd(math.gcd(m, M), B)
        require(g == math.gcd(m, M) and M % g == 0, 'g == math.gcd(m, M) and M % g == 0')
        require(B >= 3 ** (S - es[0]['D']) * es[0]['C'], "B >= 3 ** (S - es[0]['D']) * es[0]['C']")
        hc = lg(max(m, M, B) // g)
        hp = max(N, math.log2(3) * S)
        height_rows.append(dict(name=r['name'], N=N, S=S, primitive_coefficient_gcd=str(g), coefficient_height=hc, point_height=hp, ratio=hc / hp))
    structured = []
    for d, k in [(2, 300), (2, 402), (4, 540)]:
        m = ((1 << k) - 1) // 3 ** d
        require(3 ** d * m + 1 == 1 << k and math.gcd(m, 6) == 1, '3 ** d * m + 1 == 1 << k and math.gcd(m, 6) == 1')
        x = (1 << d) * m - 1
        y = x
        for _ in range(d):
            require(y % 2 == 1, 'y % 2 == 1')
            y = (3 * y + 1) // 2
        require(y == (1 << k) - 2 and y % 2 == 0, 'y == (1 << k) - 2 and y % 2 == 0')
        y //= 2
        require(y == (1 << k - 1) - 1, 'y == (1 << k - 1) - 1')
        structured.append(dict(D=d, K=k, C=1, M=str(m), original_integer=str(x), next_bank=1, initial_depth=d, next_depth=k - 1, full_excess=k - lg(m)))
    budget = []
    for ell in (3, 7, 31):
        n = s = 0
        m = 1
        for _ in range(ell):
            require((9 * m + 7) // 16 == 1 and (9 * m + 7) % 16 == 0, '(9 * m + 7) // 16 == 1 and (9 * m + 7) % 16 == 0')
            n += 4
            s += 2
            require(s <= n and m << n <= 3 ** n, 's <= n and m << n <= 3 ** n')
        d = 2 * ell + 4
        k = 4
        require((3 ** d * m + 7) % 16 == 0, '(3 ** d * m + 7) % 16 == 0')
        m = (3 ** d * m + 7) // 16
        n += 4
        s += d
        require(s == n and math.gcd(m, 6) == 1 and (7 ** 1000 <= 1 << 3804), 's == n and math.gcd(m, 6) == 1 and (7 ** 1000 <= 1 << 3804)')
        require(m << n > 3 ** n, 'm << n > 3 ** n')
        budget.append(dict(cycles=ell, N=n, S=s, bank=str(m), required_c=lg(m) - (math.log2(3) - 1) * n))
    for n in (20, 100, 1000):
        z = (1, -1, 1 << n)
        require(sum(z) == 1 << n and math.gcd(*z) == 1 and (sum(z[:2]) == 0), 'sum(z) == 1 << n and math.gcd(*z) == 1 and (sum(z[:2]) == 0)')
        require(math.gcd(*z[2:]) == 1 << n, 'math.gcd(*z[2:]) == 1 << n')
    (HERE / 'prefix_form_heights.json').write_text(json.dumps(height_rows, indent=2) + '\n')
    (HERE / 'structured_controls.json').write_text(json.dumps(structured, indent=2) + '\n')
    (HERE / 'envelope_budget.json').write_text(json.dumps(budget, indent=2) + '\n')
    print('PASS: ten primitive prefix forms, three actual long-reset words, three paid-budget counterexamples, and three degenerate tuples')
