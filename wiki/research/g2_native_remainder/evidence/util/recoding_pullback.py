"""Exact ternary first test of short-clock recoded-tail pullbacks.

For every source word of three binary blocks and each of the three known
recodings, examine output times 0..20 that have a contracting leading slope.
Backward ternary cylinders test the valuation of the endpoint difference.
No search for arbitrary inverse words and no assertion of an infinite source.
"""

from __future__ import annotations

import itertools
from fractions import Fraction as Q

from .native import source, step
from .obligations import require

WORDS = {
    17: ('1100111', '0111110'),
    26: ('1101011', '1011110'),
    32: ('1101101', '1101110'),
}


def v3(q):
    q = Q(q)
    if not q:
        return None
    num, den = (abs(q.numerator), q.denominator)
    out = 0
    while num % 3 == 0:
        out += 1
        num //= 3
    while den % 3 == 0:
        out -= 1
        den //= 3
    return out


def valuation_bound(A, B, cap=300):
    """Bound v3(A*v+B) once v has enough binary predecessors."""
    if A == B == 0:
        return dict(kind='identity')
    if A == 0:
        return dict(kind='bounded', bound=v3(B), history=0, digits=[])
    a, b = (v3(A), v3(B))
    if b is not None and b < a:
        return dict(kind='bounded', bound=b, history=0, digits=[])
    root = Q(-B, A)
    seen = {}
    digits = []
    for j in range(cap):
        if root in seen:
            return dict(
                kind='cycle',
                preperiod=seen[root],
                period=j - seen[root],
                root=str(root),
                digits=digits,
            )
        seen[root] = j
        nxt = [(d, 128 * root + d) for d in (8, 9)]
        legal = [(d, w) for d, w in nxt if w == 0 or v3(w) >= 5]
        if not legal:
            m = max((v3(w) for _, w in nxt))
            return dict(
                kind='bounded',
                bound=a + 5 * j + m,
                history=j + 1,
                digits=digits,
                terminal_root=str(root),
                terminal_valuations=[v3(w) for _, w in nxt],
            )
        require(len(legal) == 1, 'len(legal) == 1')
        d, w = legal[0]
        digits.append(d)
        root = w / 243
    return dict(kind='open', digits=digits)


def catalog():
    unique = {}
    crossings = []
    for delta, pair in WORDS.items():
        for bits in itertools.product((0, 1), repeat=3):
            word = ''.join((pair[b] for b in bits))
            mult, dep = (1, 0)
            for t in range(21):
                A = 36 * 2**t - delta * mult
                B = -4 * 2**t + 4 * mult - dep
                if A < 0:
                    crossings.append(Q(B, -A))
                if A >= 0:
                    key = (A, B, t, delta)
                    if key not in unique:
                        unique[key] = dict(
                            delta=delta,
                            bits=bits,
                            t=t,
                            A=A,
                            B=B,
                            result=valuation_bound(A, B),
                        )
                if word[t] == '1':
                    mult *= 3
                    dep *= 3
                else:
                    dep += 2**t
    require(max(crossings) == Q(153, 35) < 19, 'max(crossings) == Q(153, 35) < 19')
    rows = list(unique.values())
    for row in rows:
        A, B = (row['A'], row['B'])
        if A == B == 0:
            continue
        vv = [v3(128 * B - A * d) for d in (8, 9)]
        require(
            all((v is not None and v <= 5 and (v < 5 + v3(A)) for v in vv)),
            'all((v is not None and v <= 5 and (v < 5 + v3(A)) for v in vv))',
        )
        row['direct_constant_valuations'] = vv
    lam = Q(243, 128)
    require(
        17 * lam**3 / 2 > 36 and 13 * lam**3 / 2 > 32,
        '17 * lam ** 3 / 2 > 36 and 13 * lam ** 3 / 2 > 32',
    )
    for pair in WORDS.values():
        for word in pair:
            mu = Q(1)
            for e in word:
                mu *= Q(3, 2) if e == '1' else Q(1, 2)
                require(mu >= Q(1, 2), 'mu >= Q(1, 2)')
    return rows


def replay(rows):
    count = 0
    for history in itertools.product((0, 1), repeat=5):
        for future in itertools.product((0, 1), repeat=3):
            bits = history + future + (0,)
            zs, _ = source(bits)
            v = (zs[5] + 4) // 36
            require(36 * v == zs[5] + 4, '36 * v == zs[5] + 4')
            for delta in WORDS:
                z = delta * v - 4
                for t in range(21):
                    for row in rows:
                        if row['delta'] != delta or row['t'] != t:
                            continue
                        if Q(row['A'] * v + row['B'], 2**t) != zs[5] - z:
                            continue
                        res = row['result']
                        if res['kind'] == 'bounded' and res['history'] <= 5:
                            diff = zs[5] - z
                            require(diff and v3(diff) <= res['bound'], '(row, v, diff)')
                            count += 1
                    z = step(z)
    return count
