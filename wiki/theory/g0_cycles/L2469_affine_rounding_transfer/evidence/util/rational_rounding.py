"""Cyclic rounding with a numerator, a repair of reciprocal-only rounding."""
from checking import need
from math import gcd
from fractions import Fraction
from pathlib import Path
import json
from residue_rounding import numerator

def edges(t, d, r):
    b = (t - r) % 2
    n = 3 * r + t - d * b
    for e in (1, 2):
        if n % 2 ** e:
            continue
        z = n // 2 ** e
        if not 0 <= z < d:
            continue
        if e == 1 and (t - z) % 2 != b:
            continue
        yield (z, e)

def search(limit):
    counts = dict(parameters=0, cycles=0, mixed=0, positive_mixed=0, positive_mixed_unit=0, sector_unit=0, minimum_33_unit=0)
    witnesses = []
    relevant = []
    largest_minimum = Fraction(0)
    for d in range(3, limit + 1, 2):
        for t in range(1, d):
            if gcd(t, d) != 1:
                continue
            counts['parameters'] += 1
            graph = [tuple(edges(t, d, r)) for r in range(d)]
            for root in range(d):
                path = [root]
                used = {root}
                word = []

                def visit(r):
                    nonlocal largest_minimum
                    for z, e in graph[r]:
                        if z == root:
                            counts['cycles'] += 1
                            bs = tuple(((t - u) % 2 for u in path))
                            if len(set(bs)) != 2:
                                continue
                            counts['mixed'] += 1
                            w = tuple(word + [e])
                            n, delta = numerator(w)
                            if delta <= 0:
                                continue
                            counts['positive_mixed'] += 1
                            unit = gcd(d, delta) == 1
                            counts['positive_mixed_unit'] += unit
                            phase = Fraction(n, delta)
                            values = []
                            for f in w:
                                values.append(phase)
                                phase = (3 * phase + 1) / 2 ** f
                            minimum = min(values)
                            sector = 3 * len(w) < 2 * sum(w) and 5 * sum(w) < 8 * len(w)
                            counts['sector_unit'] += unit and sector
                            counts['minimum_33_unit'] += unit and minimum >= 33
                            if unit:
                                largest_minimum = max(largest_minimum, minimum)
                            nb = a = 0
                            for f, b in zip(w, bs):
                                nb = 3 * nb + b * 2 ** a
                                a += f
                            need(t * n - d * nb == delta * path[0], 't * n - d * nb == delta * path[0]')
                            target = tuple((f + bs[(i + 1) % len(w)] - bs[i] for i, f in enumerate(w)))
                            need(min(target) >= 1, 'min(target) >= 1')
                            need(sum((f > 1 for f in target)) < sum((f > 1 for f in w)), 'sum((f > 1 for f in target)) < sum((f > 1 for f in w))')
                            nt, dt = numerator(target)
                            need(dt == delta, 'dt == delta')
                            need(2 ** bs[0] * d * nt == (d + t) * n - path[0] * delta, '2 ** bs[0] * d * nt == (d + t) * n - path[0] * delta')
                            if len(witnesses) < 12:
                                witnesses.append(dict(t=t, d=d, word=w, bits=bs, residues=path[:], N=n, Delta=delta, unit=unit, target=target, N_target=nt))
                            if unit and sector and (len(relevant) < 10):
                                relevant.append(dict(t=t, d=d, word=w, bits=bs, residues=path[:], N=n, Delta=delta, minimum=str(minimum), target=target, N_target=nt))
                        elif z > root and z not in used:
                            used.add(z)
                            path.append(z)
                            word.append(e)
                            visit(z)
                            word.pop()
                            path.pop()
                            used.remove(z)
                visit(root)
    return dict(limit=limit, counts=counts, witnesses=witnesses, relevant=relevant, largest_minimum=str(largest_minimum))

def native_controls(limit=101):
    rows = []
    for q, c, start, w in [(3, -1, 5, (1, 2)), (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)), (5, 1, 13, (1, 1, 5)), (5, 1, 17, (1, 3, 3)), (3, 1, 1, (2, 2))]:
        x = start
        xs = []
        for e in w:
            xs.append(x)
            need((q * x + c) % 2 ** e == 0, '(q * x + c) % 2 ** e == 0')
            x = (q * x + c) // 2 ** e
            need(x % 2 == 1, 'x % 2 == 1')
        need(x == start, 'x == start')
        admissible = proper = 0
        for d in range(3, limit + 1, 2):
            for t in range(1, d):
                if gcd(t, d) != 1:
                    continue
                vs = [t * x // d for x in xs]
                bs = [(2 ** e * vs[(i + 1) % len(w)] - q * vs[i]) // c for i, e in enumerate(w)]
                if not all((b in (0, 1) for b in bs)):
                    continue
                if not all((bs[i] == bs[(i + 1) % len(w)] for i, e in enumerate(w) if e == 1)):
                    continue
                admissible += 1
                proper += len(set(bs)) == 2
                rs = [t * x % d for x in xs]
                for i, e in enumerate(w):
                    need(2 ** e * rs[(i + 1) % len(w)] == q * rs[i] + c * (t - d * bs[i]), '2 ** e * rs[(i + 1) % len(w)] == q * rs[i] + c * (t - d * bs[i])')
        need(proper == 0, 'proper == 0')
        rows.append(dict(q=q, c=c, start=start, word=w, parameters=2106, admitted=admissible, proper=proper))
    return rows
