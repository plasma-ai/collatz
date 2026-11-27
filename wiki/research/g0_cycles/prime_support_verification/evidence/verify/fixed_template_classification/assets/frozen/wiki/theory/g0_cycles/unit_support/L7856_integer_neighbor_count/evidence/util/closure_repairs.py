"""Continue the successful five-factor repair and test the next odd arity."""

from __future__ import annotations

import itertools
from fractions import Fraction
from math import prod

from .checks import require
from .quintic_tests import quintics
from .ternary_tests import literal, odd_part, support, triples


def larger_odd(vals, positive_count):
    vals = sorted(vals)
    valset = set(vals)
    exponents = {t: odd_part(t + 1)[1] for t in vals}

    def records(k):
        return [
            (cs, prod((t + 1 for t in cs)), prod(cs), sum((exponents[t] for t in cs)))
            for cs in itertools.combinations_with_replacement(vals, k)
        ]

    positives = records(positive_count)
    negatives = records(positive_count - 1)
    new = {}
    tested = 0
    for cs, P, Q, E in positives:
        csset = set(cs)
        for ds, p, q, e in negatives:
            if E <= e or not csset.isdisjoint(ds):
                continue
            top, bottom = (P * q, Q * p)
            difference = top - bottom
            tested += 1
            if difference <= 0 or bottom % difference:
                continue
            t = bottom // difference
            require(
                t % 2 and t % 3 == 0 and t % 9,
                'Exact obligation failed: t % 2 and t % 3 == 0 and t % 9',
            )
            if t not in valset:
                new.setdefault(t, dict(positive=cs, negative=ds))
    return (new, tested)


def close_five(vals, cap=85):
    vals = set(vals)
    stages = [len(vals)]
    parents = {}
    previously_tested = set()
    while True:
        direct = triples(vals)
        eligible = {
            t: par for t, par in direct.items() if any((r[3] for r in literal([t])))
        }
        if eligible:
            vals.update(eligible)
            parents.update(
                {t: dict(arity=3, parents=par) for t, par in eligible.items()}
            )
            stages.append(len(vals))
        if len(vals) > cap:
            return dict(
                complete=False, stages=stages, values=sorted(vals), parents=parents
            )
        new, tested = quintics(vals, active=vals - previously_tested)
        previously_tested = set(vals)
        if not new and (not eligible):
            return dict(
                complete=True, stages=stages, values=sorted(vals), parents=parents
            )
        vals.update(new)
        parents.update({t: dict(arity=5, parents=par) for t, par in new.items()})
        if new:
            stages.append(len(vals))
        if len(vals) > cap:
            return dict(
                complete=False, stages=stages, values=sorted(vals), parents=parents
            )


def audit(initial, result):
    S = support([Fraction(x) for t in initial for x in (t, t + 1)])
    got = support([Fraction(x) for t in result['values'] for x in (t, t + 1)])
    require(set(got) <= set(S), 'Exact obligation failed: set(got) <= set(S)')
    rows = literal(result['values'])
    require(
        len(rows) == len(result['values']) and all((r[3] for r in rows)),
        "Exact obligation failed: len(rows) == len(result['values']) and all((r[3] for r in rows))",
    )
    graph = {n: y for n, e, y, _ in rows}
    cycles = set()
    for n in graph:
        seen = []
        while n in graph and n not in seen:
            seen.append(n)
            n = graph[n]
        if n in seen:
            cycles.add(tuple(sorted(seen[seen.index(n) :])))
    result.update(support=S, literal=rows, cycles=sorted(cycles))


def verify_final(result):
    vals = result['values']
    eligible = {t for t in triples(vals) if any((row[3] for row in literal([t])))}
    new, tested = quintics(vals)
    require(
        not eligible and (not new),
        'Exact obligation failed: not eligible and (not new)',
    )
    result['full_final_check'] = dict(triples=True, quintic_candidates_tested=tested)


def run(data):
    old = data['quintic_tests']
    witness = data['template_tests']
    out = {}
    for name, init in [
        ('path55', old['path55']['ternary']),
        ('path95', old['path95']['ternary']),
        ('seven_rows', witness['triple_fixed']),
    ]:
        r = close_five(init)
        audit(init, r)
        if r['complete']:
            verify_final(r)
        out[name] = r
    vals = out['seven_rows']['values']
    seventh, tested = larger_odd(vals, 4)
    out['seventh_test'] = dict(
        initial=vals, outputs=seventh, tested=tested, literal=literal(sorted(seventh))
    )
    return out
