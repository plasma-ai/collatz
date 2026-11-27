"""Exact first tests of supported seed selection, graph in-trees and short arcs.

All height bounds are explicit. No S-unit completeness theorem is used.
"""

from .guards import need
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1] / 'output'
BOUND = 10**12


def factors(n):
    need(n > 0, 'exact obligation at source line 18')
    out, p = ({}, 2)
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def smooth(n, ps):
    if n <= 0:
        return False
    for p in ps:
        while n % p == 0:
            n //= p
    return n == 1


def units(ps, bound):
    out = [1]
    for p in ps:
        new = []
        for x in out:
            while x <= bound:
                new.append(x)
                x *= p
        out = new
    return sorted(out)


def step(n, m, c):
    v, a = (m * n + c, 0)
    if v <= 0:
        return None
    while v % 2 == 0:
        a += 1
        v //= 2
    return (v, a)


def fixture(start, m=3, c=1, length=None):
    ns, aa, n = ([], [], start)
    while n not in ns and (length is None or len(ns) < length):
        ns.append(n)
        n, a = step(n, m, c)
        aa.append(a)
    cyclic = n == start
    return dict(states=ns, word=aa, endpoint=n, cyclic=cyclic, m=m, c=c)


def inverse(t, word, m, c):
    out = []
    for a in reversed(word):
        t = (2**a * t - c) / m if isinstance(t, Fraction) else Fraction(2**a * t - c, m)
        out.append(t)
    return out


def edges(ps, m, c):
    out = {}
    for u in units(ps, BOUND):
        if u % m == 0:
            continue
        row = step(u, m, c)
        if row and smooth(row[0], ps):
            v, a = row
            need(m * u + c == 2**a * v and v % 2, 'exact obligation at source line 87')
            out[u] = (v, a)
    return out


def residue_lifts(data, ps, accepted):
    ns, aa, m, c = (data[q] for q in ('states', 'word', 'm', 'c'))
    k, A = (len(ns), sum(aa))
    modulus = m**k
    us = units(ps, BOUND)
    summaries = []
    for j, n in enumerate(ns):
        word = aa[j:] + aa[:j]
        candidates = [t for t in us if t != n and (t - n) % modulus == 0]
        accepted_candidates, supported, survive = ([], [], [0] * (k + 1))
        failures = Counter()
        examples = {}
        for t in candidates:
            vals = inverse(t, word, m, c)
            need(
                all((v.denominator == 1 for v in vals)),
                'exact obligation at source line 106',
            )
            z = (t - n) // modulus
            B = 0
            for ell, v in enumerate(vals, 1):
                B += word[-ell]
                need(
                    v == ns[(j - ell) % k] + 2**B * m ** (k - ell) * z,
                    'exact obligation at source line 111',
                )
                need(v.numerator % 2, 'exact obligation at source line 112')
                if abs(c) == 1:
                    need(v > 0, 'exact obligation at source line 114')
            need(vals[-1] == n + 2**A * z, 'exact obligation at source line 115')
            survive[0] += 1
            why = None
            for ell, v in enumerate(vals, 1):
                if v <= 0:
                    why = f'nonpositive_step_{ell}'
                    break
                if not smooth(v.numerator, ps):
                    why = f'unsupported_step_{ell}'
                    break
                survive[ell] += 1
            if t in accepted:
                accepted_candidates.append(t)
            record = dict(
                seed=t,
                z=z,
                inverse_states=[str(v) for v in vals],
                accepted_seed=t in accepted,
            )
            if why:
                failures[why] += 1
                if why not in examples:
                    examples[why] = record
            else:
                supported.append(record)
        summaries.append(
            dict(
                phase=j,
                n=n,
                residue_candidates=len(candidates),
                accepted_candidates=accepted_candidates,
                prefix_survivors=survive,
                supported=supported,
                failures=dict(failures),
                examples=examples,
            )
        )
    return summaries


def basin_summary(data, es):
    ns = data['states']
    direct = {
        n: [[u, a] for u, (v, a) in es.items() if v == n and u not in ns] for n in ns
    }
    basins, cycles = ({}, set())
    for u in es:
        seen, x = ([], u)
        while x in es and x not in seen:
            seen.append(x)
            x = es[x][0]
        if x in seen:
            cyc = tuple(sorted(seen[seen.index(x) :]))
            cycles.add(cyc)
            basins[u] = dict(cycle=cyc, depth=seen.index(x))
    return dict(
        external_inedges=direct,
        cycles=sorted(cycles),
        basins=basins,
        rows=[[u, a, v] for u, (v, a) in es.items()],
    )


def arc_counts(data, coefficient_bound=31):
    ns, aa, m, c = (data[q] for q in ('states', 'word', 'm', 'c'))
    k = len(aa)
    rs = [Fraction(m * n + c, m * n) for n in ns]
    candidates = set()
    if data['cyclic']:
        for ell in range(1, k):
            for d in range(-coefficient_bound, coefficient_bound + 1):
                if (1 - ell * d) % k:
                    continue
                b = (1 - ell * d) // k
                for start in range(k):
                    h = [b] * k
                    for i in range(ell):
                        h[(start + i) % k] += d
                    candidates.add(tuple(h))
    else:
        for i in range(k):
            candidates.add(tuple((int(j == i) for j in range(k))))
    hits = {}
    for h in sorted(candidates):
        need(sum(h) == 1, 'exact obligation at source line 183')
        E = sum((a * x for a, x in zip(aa, h)))
        if E <= 0:
            continue
        r = prod((s**x for s, x in zip(rs, h)), start=Fraction(1))
        if abs(r.numerator - r.denominator) == 1:
            hits.setdefault(
                str(r),
                dict(
                    h=h, gap=r.numerator - r.denominator, input=r.denominator // m, E=E
                ),
            )
    pairs, promoted, promoted_vectors = ({}, {}, set())
    for ell in range(1, k):
        starts = range(k) if data['cyclic'] else range(k - ell + 1)
        for i, j in combinations(starts, 2):
            h = [0] * k
            for q in range(ell):
                h[(i + q) % k] += 1
                h[(j + q) % k] -= 1
            need(sum(h) == 0, 'exact obligation at source line 201')
            r = prod((s**x for s, x in zip(rs, h)), start=Fraction(1))
            if abs(r.numerator - r.denominator) == 1:
                pairs.setdefault(str(r), []).append([i, j, ell, h])
            for sign in (-1, 1):
                for anchor in range(k):
                    hh = [sign * v + int(q == anchor) for q, v in enumerate(h)]
                    promoted_vectors.add(tuple(hh))
                    E = sum((a * x for a, x in zip(aa, hh)))
                    if E <= 0:
                        continue
                    R = r**sign * rs[anchor]
                    if abs(R.numerator - R.denominator) == 1:
                        promoted.setdefault(
                            str(R),
                            dict(
                                h=hh,
                                gap=R.numerator - R.denominator,
                                E=E,
                                input=R.denominator // m,
                                intermediate_accepted=abs(r.numerator - r.denominator)
                                == 1,
                            ),
                        )
    return dict(
        coefficient_bound=coefficient_bound,
        tested=len(candidates),
        eligible_two_jump=list(hits.values()),
        weight_zero_arc_pairs=pairs,
        promoted_tested=len(promoted_vectors),
        promoted=list(promoted.values()),
    )


def multiplicative_order(p, modulus):
    r, order = (p % modulus, 1)
    while r != 1:
        r = r * p % modulus
        order += 1
    return order


def power_selector(data, ps):
    ns, aa, m, c = (data[q] for q in ('states', 'word', 'm', 'c'))
    k = len(ns)
    out, failures = ([], Counter())
    for j, n in enumerate(ns):
        word = aa[j:] + aa[:j]
        for p in ps:
            order = multiplicative_order(p, m**k)
            for multiple in (1, 2, 3):
                exponent = order * multiple
                t = n * p**exponent
                need(
                    (t - n) % m**k == 0 and smooth(t, ps),
                    'exact obligation at source line 245',
                )
                vals = inverse(t, word, m, c)
                need(
                    all((v.denominator == 1 for v in vals)),
                    'exact obligation at source line 247',
                )
                failure = next(
                    (
                        ell
                        for ell, v in enumerate(vals, 1)
                        if v <= 0 or not smooth(v.numerator, ps)
                    ),
                    None,
                )
                failures[str(failure)] += 1
                out.append(
                    dict(
                        phase=j,
                        prime=p,
                        exponent=exponent,
                        first_failure=failure,
                        seed_bits=t.bit_length(),
                        above_height=t > BOUND,
                    )
                )
    return dict(trials=out, failures=dict(failures))


def run():
    fixtures = dict(
        T1=fixture(1),
        M5=fixture(5, 3, -1),
        M17=fixture(17, 3, -1),
        F13=fixture(13, 5, 1),
        F17=fixture(17, 5, 1),
        R47=fixture(65, 3, 47),
        P7=fixture(7),
        P143=fixture(143, length=5),
        P31=fixture(31, length=3),
    )
    out = {}
    for name, data in fixtures.items():
        all_states = set(data['states']) | {data['endpoint']}
        ps = sorted(set().union(*(factors(n) for n in all_states)))
        ps = [p for p in ps if p not in (2, data['m'])]
        es = edges(ps, data['m'], data['c'])
        accepted = set(es)
        if abs(data['c']) == 1:
            accepted |= set(edges(ps, data['m'], -data['c']))
        lifts = residue_lifts(data, ps, accepted) if data['cyclic'] else None
        out[name] = dict(
            fixture=data,
            support=ps,
            height=BOUND,
            graph=basin_summary(data, es),
            lifts=lifts,
            arcs=arc_counts(data),
            power_selector=power_selector(data, ps) if data['cyclic'] else None,
        )
        print(
            name,
            'S',
            ps,
            'rows',
            len(es),
            'residue',
            None if lifts is None else sum((s['residue_candidates'] for s in lifts)),
            'accepted residue',
            None
            if lifts is None
            else sum((len(s['accepted_candidates']) for s in lifts)),
            'full lifts',
            None if lifts is None else sum((len(s['supported']) for s in lifts)),
            '2-jump hits',
            len(out[name]['arcs']['eligible_two_jump']),
            flush=True,
        )
    enlarged = {}
    for name, source, support_owner in [
        ('T1_in_P7', 'T1', 'P7'),
        ('M5_in_M17', 'M5', 'M17'),
    ]:
        data, ps = (fixtures[source], out[support_owner]['support'])
        es = edges(ps, data['m'], data['c'])
        lifts = residue_lifts(data, ps, set(es))
        transitions = []
        for s in lifts:
            for record in s['supported']:
                if record['accepted_seed']:
                    transitions.append(dict(phase=s['phase'], **record))
        enlarged[name] = dict(
            support_owner=support_owner, support=ps, accepted_transitions=transitions
        )
    out['enlarged_support_diagnostics'] = enlarged
    (ROOT / 'selection.json').write_text(json.dumps(out, indent=2) + '\n')


if __name__ == '__main__':
    run()
