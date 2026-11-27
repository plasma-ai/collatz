"""Exact gcd contractions, their matching failures, and full-support repairs."""

from fractions import Fraction as F
from math import prod, gcd
from sympy import factorint
from .common import CONTROLS, require, support, valuation, eligible, enumerate_support


def odd(n):
    e = 0
    while n % 2 == 0:
        n //= 2
        e += 1
    return n, e


def cycle(word, m=3, c=1):
    C = 0
    A = 0
    for a in word:
        C = m * C + c * 2**A
        A += a
    D = 2**A - m ** len(word)
    x = F(C, D)
    states = []
    for a in word:
        states.append(x)
        x = (m * x + c) / 2**a
    require(x == states[0], 'rational cycle equation')
    return states, D


def support_walk(x, S, m=3, c=1):
    seen = []
    rows = []
    while x not in seen:
        seen.append(x)
        y, e = odd(m * x + c)
        outside = sorted(set(factorint(y)) - set(S))
        rows.append(dict(x=x, e=e, y=y, escaping_primes=outside))
        if outside:
            return dict(rows=rows, escape=True)
        x = y
    return dict(rows=rows, escape=False, cycle=seen[seen.index(x) :])


def run():
    # A closed raw endpoint loop with five distinct normalized ordinary rows.
    raw = [143, 215, 323, 485, 91]
    gg = [1, 1, 1, 1, 13]
    word = [1, 1, 1, 4, 1]
    normalized = []
    for n, t, g, e in zip(raw, raw[1:] + raw[:1], gg, word):
        require(gcd(n, t) == g, 'endpoint gcd')
        require(3 * n + g == 2**e * t, 'raw variable-offset equation')
        x, y = n // g, t // g
        require(3 * x + 1 == 2**e * y, 'normalized unit equation')
        normalized.append((x, e, y))
    require(len({x for x, e, y in normalized}) == 5, 'distinct inputs')
    require(
        prod(x for x, e, y in normalized) == prod(y for x, e, y in normalized),
        'exact product balance',
    )
    require(
        {x for x, e, y in normalized} != {y for x, e, y in normalized},
        'failed literal matching',
    )
    new, D = cycle(word)
    S = support([F(2), F(3)] + list(map(F, raw)))
    Snew = support([F(2), F(3)] + new)
    require(all(0 < x < n for x, n in zip(new, raw)), 'strict rational descent')
    require(
        [str(x) for x in new] == ['323/13', '491/13', '743/13', '1121/13', '211/13'],
        'homogenized witness',
    )
    leak = sorted(set(Snew) - set(S))
    require(leak == [59, 211, 491, 743], 'new numerator primes')

    # Source-group successor obstruction for the actual five-row path.
    st = [143, 215, 323, 485, 91, 137]
    rs = [F(3 * x + 1, 3 * x) for x in st[:-1]]
    require(
        all(valuation(r, 17) == valuation(r, 19) for r in rs + [F(2), F(3)]),
        'source character identity',
    )
    next_ratio = F(34, 33)
    require(
        valuation(next_ratio, 17) - valuation(next_ratio, 19) == 1,
        'excluded successor ratio',
    )
    S143 = support(rs)
    walk143 = support_walk(7, S143)
    require(walk143['cycle'] == [1], 'full-support contraction trajectory')

    # A fully forward-closed actual ordinary source set, the orbit of 7.
    S7 = [2, 3, 5, 7, 11, 13, 17]
    original = [7, 11, 17, 13, 5, 1]
    require(
        [odd(3 * x + 1)[0] for x in original] == original[1:] + [1],
        'closed source orbit',
    )
    E = enumerate_support(S7)
    rows = []
    for t in E['values']:
        r = eligible(t, 3, 1)
        if r:
            rows.append(r)
    require((121, 2, 91) in rows, 'completed ordinary row 121 to 91')
    walk7 = support_walk(121, S7)
    require(
        walk7['escape'] and walk7['rows'][-1]['escaping_primes'] == [137],
        'forward support leakage',
    )

    # Completely enumerate raw cyclic shifts and check natural gcd matching on controls.
    shifts = {}
    for name in ['M5', 'M17', 'F13', 'F17']:
        m, c, states = CONTROLS[name]
        k = len(states)
        data = []
        for d in range(1, k):
            gs = [gcd(states[i], states[(i + d) % k]) for i in range(k)]
            es = []
            accepted = True
            for i, n in enumerate(states):
                x = n // gs[i]
                y = states[(i + d) % k] // gs[i]
                yy, e = odd(m * x + c)
                es.append(e)
                accepted &= yy == y
            matching = all(gs[i] == gs[(i + d) % k] for i in range(k))
            data.append(
                dict(d=d, gcds=gs, accepted=accepted, matching=matching, exponents=es)
            )
            if accepted and matching:
                require(
                    d == 1 and all(g == 1 for g in gs),
                    'no new shifted cycle on the controls',
                )
        shifts[name] = data

    out = dict(
        balanced_witness=dict(
            raw_states=raw,
            normalizers=gg,
            word=word,
            rows=normalized,
            product_inputs=prod(x for x, e, y in normalized),
            conductor=D,
            rational_states=list(map(str, new)),
            source_support=S,
            new_support=Snew,
            escaping_primes=leak,
        ),
        group_character=dict(
            primes=[17, 19],
            source_states=st,
            source_ratios=list(map(str, rs)),
            excluded_ratio=str(next_ratio),
        ),
        saturated_walk_143=walk143,
        closed_source_7=dict(
            states=original,
            S=S7,
            all_neighbor_count=len(E['values']),
            eligible_rows=rows,
            completed_walk=walk7,
        ),
        natural_shift_tests=shifts,
    )
    return out
