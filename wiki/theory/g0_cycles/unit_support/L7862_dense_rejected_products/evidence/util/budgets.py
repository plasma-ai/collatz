"""Per-class counts conditional on the retained integer-neighbor reduction."""

from collections import Counter
from fractions import Fraction
from sympy import factorint
from .common import CONTROLS, ratio, eligible, require, enumerate_support


def sqclass(x, S):
    x = Fraction(x)
    f = factorint(x.numerator)
    g = factorint(x.denominator)
    return tuple((f.get(p, 0) - g.get(p, 0)) % 2 for p in S)


def f2rank(vs):
    rows = [int(''.join(map(str, v)), 2) for v in vs]
    r = 0
    basis = []
    for x in rows:
        for b in basis:
            x = min(x, x ^ b)
        if x:
            basis.append(x)
    return len(basis), basis


def span(basis):
    out = {0}
    for b in basis:
        out |= {x ^ b for x in out}
    return out


def cycles(graph):
    found = set()
    for s in graph:
        seen = []
        x = s
        while x in graph and x not in seen:
            seen.append(x)
            x = graph[x]
        if x in seen:
            cyc = seen[seen.index(x) :]
            found.add(tuple(sorted(cyc)))
    return sorted(found)


def run():
    SUPPORTS = {
        'M5': [2, 3, 5, 7],
        'F17': [2, 3, 5, 17, 43],
        'F13': [2, 3, 5, 11, 13, 83],
        'P7': [2, 3, 5, 7, 11, 13, 17],
        'P13': [2, 3, 5, 7, 11, 13],
    }
    res = {}
    for name, S in SUPPORTS.items():
        E = enumerate_support(S)
        X = E['values']
        cls = Counter(sqclass(Fraction(t + 1, t), S) for t in X)
        s = len(S)
        require(tuple([0] * s) not in cls, 'zero class absent')
        for cc, number in cls.items():
            bound = 2 ** (s - sum(cc) - int(cc[S.index(2)] == 0))
            require(number <= bound, 'square-class budget')
        row = dict(
            S=S,
            size=len(X),
            classes_hit=len(cls),
            classes_total=2**s - 1,
            M=max(cls.values()),
            per_class_hist=dict(Counter(cls.values())),
        )
        # cycles of each control map inside the support
        maps = {'3x+1': (3, 1), '3x-1': (3, -1), '5x+1': (5, 1)}
        cyc = {}
        for mn, (m, c) in maps.items():
            g = {}
            for t in X:
                r = eligible(t, m, c)
                if r:
                    g[r[0]] = r[2]
            cyc[mn] = dict(rows=len(g), cycles=cycles(g))
        row['cycles'] = cyc
        res[name] = row
        print(name, {k: v for k, v in row.items() if k != 'cycles'})
        print(
            '   cycles',
            {k: v['cycles'] for k, v in cyc.items()},
            'rows',
            {k: v['rows'] for k, v in cyc.items()},
        )

    # budget law on each control source group whose support is complete
    law = {}
    for name, sup in [
        ('M5', 'M5'),
        ('F17', 'F17'),
        ('F13', 'F13'),
        ('F1', 'M5'),
        ('T1', 'M5'),
    ]:
        m, c, st = CONTROLS[name]
        S = SUPPORTS[sup]
        X = enumerate_support(S)['values']
        rho = [ratio(n, m, c)[0] for n in st]
        for label, gens in [
            ('source', rho),
            ('source+2,3', rho + [Fraction(2), Fraction(3)]),
        ]:
            d, basis = f2rank([sqclass(r, S) for r in gens])
            im = span(basis)
            hits = [
                t
                for t in X
                if int(''.join(map(str, sqclass(Fraction(t + 1, t), S))), 2) in im
            ]
            law[f'{name}:{label}'] = dict(
                dim=d, budget_rows_in_classes=len(hits), k=len(st)
            )
            print(
                name,
                label,
                'dim',
                d,
                'rows of X_S in image classes',
                len(hits),
                'k',
                len(st),
            )
    # cycle square-class dimension: [rho_i] mod <[2],[3]> = [n_i]+[n_{i+1}]
    return dict(supports=res, law=law)
