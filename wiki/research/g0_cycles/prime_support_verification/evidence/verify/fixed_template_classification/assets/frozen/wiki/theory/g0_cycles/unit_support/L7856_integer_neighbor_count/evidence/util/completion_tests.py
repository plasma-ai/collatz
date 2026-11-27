"""Exact first tests of two-sided integral ratio completion. No count theorem used."""

from __future__ import annotations

import itertools
from fractions import Fraction

from sympy import Matrix, factorint

from .checks import require
from .common import FIX, odd_part, support

SEEDS = {1, 2, 3, 8}


def phi(a, b):
    a, b = sorted((a, b))
    return None if a == b else Fraction(a * (b + 1), b - a)


def psi(a, b):
    return Fraction(a * b, a + b + 1)


def closure(init, product=True, cap=2000):
    vals = sorted(set(init))
    have = set(vals)
    parents = {}
    i = 0
    while i < len(vals):
        a = vals[i]
        for b in vals[:i]:
            for name, op in [('phi', phi)] + ([('psi', psi)] if product else []):
                q = op(a, b)
                if q is not None and q.denominator == 1 and (q > 0):
                    c = int(q)
                    if c not in have:
                        have.add(c)
                        vals.append(c)
                        parents[c] = (name, a, b)
                        if len(vals) > cap:
                            raise RuntimeError('count guard: no closure claim')
        i += 1
    for a, b in itertools.combinations(vals, 2):
        for op in [phi] + ([psi] if product else []):
            q = op(a, b)
            require(
                q.denominator != 1 or int(q) in have,
                'Exact obligation failed: q.denominator != 1 or int(q) in have',
            )
    return (sorted(vals), parents)


def literal(vals, m=3, c=1):
    result = []
    for t in vals:
        numerator = t if c == 1 else t + 1
        other = t + 1 if c == 1 else t
        if numerator % m:
            continue
        n = numerator // m
        if n % 2 != 1:
            continue
        y, e = odd_part(other)
        require(
            m * n + c == 2**e * y, 'Exact obligation failed: m * n + c == 2 ** e * y'
        )
        result.append((n, e, y, n % m != 0))
    return result


def rank(vals, primes):
    vectors = []
    for t in vals:
        for n in (t, t + 1):
            f = factorint(n)
            require(
                set(f) <= set(primes), 'Exact obligation failed: set(f) <= set(primes)'
            )
            vectors.append([int(f.get(p, 0)) for p in primes])
    return Matrix(vectors).rank()


def run(data):
    out = {}
    source = [81, 82, 6723]
    C, _ = closure(source, product=False)
    require(
        C == source and phi(81, 82) == 6723,
        'Exact obligation failed: C == source and phi(81, 82) == 6723',
    )
    out['Biii_counterexample'] = dict(source=source, closure=C)
    out['controls'] = {}
    for name, F in FIX.items():
        q = Fraction(abs(F['c']), F['denom'])
        params = [
            Fraction(min(F['mult'] * n, 2**e * y), F['denom']) / q
            for n, e, y in F['rows']
        ]
        for n, e, y in F['rows']:
            require(
                F['mult'] * n + F['c'] == 2**e * y,
                "Exact obligation failed: F['mult'] * n + F['c'] == 2 ** e * y",
            )
        if q != 1 or any((p.denominator != 1 for p in params)):
            direct = [
                (str(a), str(b), str(psi(a, b)))
                for a, b in itertools.combinations(params, 2)
            ]
            out['controls'][name] = dict(
                normalized=list(map(str, params)),
                psi=direct,
                literal=F['rows'],
                offset=str(q),
            )
            continue
        vals0 = {int(p) for p in params} | SEEDS
        S = support([Fraction(t) for p in vals0 for t in (p, p + 1)])
        C0, _ = closure(vals0, product=False)
        C1, parents = closure(vals0)
        R = rank(C1, S)
        out['controls'][name] = dict(
            source=sorted(vals0),
            phi=C0,
            both=C1,
            new=sorted(set(C1) - set(C0)),
            support=S,
            rank=R,
            count=6 * len(C1) - 3,
            threshold_exponent=16 * R + 8,
            parents=parents,
            literal=literal(C1, F['mult'], F['c']),
        )
    out['paths'] = {}
    for name, states in [
        ('35_53', [35, 53]),
        ('path7', [7, 11, 17, 13, 5, 1]),
        ('path65', [65, 49, 37, 7, 11, 17, 13]),
        ('big_example', [391757527, 587636291]),
    ]:
        vals0 = {3 * n for n in states} | SEEDS
        S = support([Fraction(t) for p in vals0 for t in (p, p + 1)])
        C0, _ = closure(vals0, product=False)
        C1, parents = closure(vals0)
        R = rank(C1, S)
        out['paths'][name] = dict(
            states=states,
            phi=C0,
            both=C1,
            new=sorted(set(C1) - set(C0)),
            support=S,
            rank=R,
            count=6 * len(C1) - 3,
            threshold_exponent=16 * R + 8,
            parents=parents,
            literal=literal(C1),
        )
    witnesses = []
    total = 0
    for n in range(1, 20000, 2):
        if n % 3 == 0:
            continue
        y, e = odd_part(3 * n + 1)
        z, f = odd_part(3 * y + 1)
        D = 2**e + 3
        v = psi(3 * n, 3 * y)
        require(
            v == Fraction(9 * n, D), 'Exact obligation failed: v == Fraction(9 * n, D)'
        )
        require(
            (v.denominator == 1) == (n % D == 0) == (z % D == 0),
            'Exact obligation failed: (v.denominator == 1) == (n % D == 0) == (z % D == 0)',
        )
        if v.denominator == 1:
            nn = 3 * n // D
            zz = z // D
            require(
                3 * nn + 1 == 2 ** (e + f) * zz,
                'Exact obligation failed: 3 * nn + 1 == 2 ** (e + f) * zz',
            )
            require(nn % 3 == 0, 'Exact obligation failed: nn % 3 == 0')
            total += 1
            if len(witnesses) < 20:
                witnesses.append((n, e, y, f, z, D, nn, e + f, zz))
    out['adjacent'] = dict(
        domain='odd n < 20000, 3 does not divide n', count=total, witnesses=witnesses
    )
    return out
