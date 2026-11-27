"""Exact bounded signed-product first tests; no claim of exhaustive arity."""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'output'


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def odd_part(n):
    e = 0
    while n % 2 == 0:
        n //= 2
        e += 1
    return n, e


def literal(start, m=3, c=1, length=None):
    n = start
    rows = []
    seen = set()
    while n not in seen and (length is None or len(rows) < length):
        need(len(rows) < 10000, 'literal fixture termination limit')
        seen.add(n)
        y, e = odd_part(m * n + c)
        rows.append((n, e, y))
        n = y
    return rows


def support(vs):
    # All factor inputs here are small source/candidate states.
    from sympy import factorint

    out = set()
    for v in vs:
        v = Fraction(v)
        out.update(factorint(abs(v.numerator)))
        out.update(factorint(v.denominator))
    return sorted(int(p) for p in out)


def scan(name, rows, m=3, c=1, bound=2):
    rs = [Fraction(m * n + c, m * n) for n, _, _ in rows]
    source = {Fraction(n) for n, _, _ in rows}
    source_support = support([z for n, e, y in rows for z in (m, 2, n, y)])
    k = len(rows)
    powers = [[r**h for h in range(-bound, bound + 1)] for r in rs]
    found = {}
    eligible = 0
    checked = 0

    def visit(i, weight, E, R, h):
        nonlocal checked, eligible
        if i == k:
            if weight != 1:
                return
            checked += 1
            if E <= 0 or R == 1:
                return
            n = Fraction(c, m) / (R - 1)
            if n <= 0 or n.denominator != 1 or int(n) % 2 == 0 or gcd(int(n), m) != 1:
                return
            nn = int(n)
            y, ee = odd_part(m * nn + c)
            need(E == ee, (name, h, E, ee))
            need(R == Fraction(2**E * y, m * nn), (name, h, nn, y))
            need(set(support([nn, y])) <= set(source_support), (name, nn, y))
            eligible += 1
            key = str(nn)
            found.setdefault(
                key,
                {
                    'input': nn,
                    'e': E,
                    'output': y,
                    'h': h,
                    'new': n not in source,
                    'representations': 0,
                },
            )
            found[key]['representations'] += 1
            return
        remain = k - i - 1
        for z in range(-bound, bound + 1):
            w = weight + z
            if not w - bound * remain <= 1 <= w + bound * remain:
                continue
            visit(i + 1, w, E + z * rows[i][1], R * powers[i][z + bound], h + [z])

    visit(0, 0, 0, Fraction(1), [])
    result = dict(
        rows=[[str(n), e, str(y)] for n, e, y in rows],
        m=m,
        c=c,
        support=source_support,
        box=bound,
        checked=checked,
        accepted_vectors=eligible,
        distinct=len(found),
        new=[v for v in found.values() if v['new']],
        all_rows=list(found.values()),
    )
    print(
        name,
        'states',
        k,
        'vectors',
        checked,
        'rows',
        len(found),
        'new',
        len(result['new']),
        flush=True,
    )
    return result


def all_tests():
    out = {}
    for name, n, m, c in [
        ('T1', 1, 3, 1),
        ('M5', 5, 3, -1),
        ('M17', 17, 3, -1),
        ('F13', 13, 5, 1),
        ('F17', 17, 5, 1),
        ('F1', 1, 5, 1),
    ]:
        rows = literal(n, m, c)
        need(rows[-1][2] == n, name)
        out[name] = scan(name, rows, m, c)
    for name, n, k in [
        ('path7', 7, None),
        ('path31', 31, 8),
        ('path55', 55, 8),
        ('path95', 95, 8),
        ('path143', 143, 5),
        ('path2375', 2375, 7),
    ]:
        out[name] = scan(name, literal(n, length=k))
    rows = [(Fraction(n, 47), e, Fraction(y, 47)) for n, e, y in literal(65, 3, 47)]
    out['R47'] = scan('R47', rows)
    # The cleared integer source has offset 47; its normalized unit ratios
    # coincide exactly with the R47 ratios. Never treat its original rows as unit rows.
    cleared = literal(65, 3, 47)
    need(
        [Fraction(3 * n + 47, 3 * n) for n, _, _ in cleared]
        == [Fraction(3 * n + 1, 3 * n) for n, _, _ in rows],
        'clearing ratio equality',
    )
    out['Q47_normalization'] = dict(rows=cleared, unit_ratios_equal=True)
    (ROOT / 'first_tests.json').write_text(json.dumps(out, indent=2))


if __name__ == '__main__':
    all_tests()
