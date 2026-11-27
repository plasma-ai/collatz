"""Exact phase valuations, balanced split images and scoped counterexamples.

All orbit examples are finite and convergent; no divergent seed is asserted.
The polynomial term counts concern the stated expansion, not minimal S-unit
representations. Run from the repository root; the two path arguments select
the retained relation and fixed-seed evidence packages.
"""

import importlib
import importlib.util
import itertools
import json
import sys
from collections import defaultdict
from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path

from sympy import Matrix, Poly, symbols

sys.path.insert(0, sys.argv[1])
from util.checks import require
from util.relations import history, v2, first_failure
from util.cosets import image
from coupled_shifts import setup

pkg_name = 'attack_fixed_seed'
spec = importlib.util.spec_from_file_location(
    pkg_name,
    Path(sys.argv[2]) / '__init__.py',
    submodule_search_locations=[sys.argv[2]],
)
pkg = importlib.util.module_from_spec(spec)
sys.modules[pkg_name] = pkg
spec.loader.exec_module(pkg)
growing = importlib.import_module(pkg_name + '.growing_span_probe')
contact = importlib.import_module(pkg_name + '.contact_avoiding_selector')


def add(a, b, sign=1):
    out = defaultdict(int, a)
    for k, v in b.items():
        out[k] += sign * v
    return {k: v for k, v in out.items() if v}


def mul(a, b):
    out = defaultdict(int)
    for (x, y), c in a.items():
        for (u, v), d in b.items():
            out[x + u, y + v] += c * d
    return {k: v for k, v in out.items() if v}


def pdata(word):
    odds = word.count('1')
    after = odds
    e = {}
    for i, bit in enumerate(word):
        if bit == '1':
            after -= 1
        else:
            e[after, i] = 1
    return {(odds, 0): 1, (0, len(word)): -1}, e


def evaluate(p):
    coefficients = defaultdict(int)
    for (x, y), c in p.items():
        coefficients[x] += c << y
    powers = sorted(coefficients, reverse=True)
    value = coefficients[powers[0]]
    last = powers[0]
    for x in powers[1:]:
        value = value * 3 ** (last - x) + coefficients[x]
        last = x
    return value * 3**last


def pdata_numeric(word):
    power, e = 1, 0
    for t, bit in enumerate(word):
        if bit == '1':
            power *= 3
            e *= 3
        else:
            e += 1 << t
    return power - (1 << len(word)), e


def sparse_record(u, v):
    au, eu = pdata(u)
    av, ev = pdata(v)
    h = add(mul(au, ev), mul(av, eu), -1)
    # Clear the two geometric series in each stage without changing v2.
    clearing = mul({(0, 1): 1, (0, 0): -1}, {(2, 0): 1, (0, 3): -1})
    hc = mul(h, clearing)
    a, e = pdata_numeric(u)
    b, f = pdata_numeric(v)
    exact = a * f - b * e
    require(evaluate(h) == exact, 'phase_and_split: evaluate(h) == exact')
    require(
        evaluate(hc) == exact, 'phase_and_split: evaluate(hc) == exact'
    )  # (2-1)*(9-8)=1
    du, dv = u.index('0'), v.index('0')
    require(du != dv, 'phase_and_split: du != dv')
    require(v2(exact) == min(du, dv), 'phase_and_split: v2(exact) == min(du, dv)')
    minimum = min(y + v2(c) for (_, y), c in h.items())
    minimum_cleared = min(y + v2(c) for (_, y), c in hc.items())
    require(
        minimum == minimum_cleared == v2(exact),
        'phase_and_split: minimum == minimum_cleared == v2(exact)',
    )
    return dict(
        lengths=[len(u), len(v)],
        depths=[du, dv],
        terms=len(h),
        cleared_terms=len(hc),
        max_coefficient=max(map(abs, hc.values())),
        valuation=v2(exact),
        termwise_floor=minimum,
        excess=0,
        height_bits=abs(exact).bit_length(),
    )


def sparse_tests():
    assets = Path(sys.argv[2]).parents[1] / 'cross_level/evidence/assets'
    fixtures = json.loads((assets / 'crosslevel_slow.json').read_text())
    rows = []
    for selector, inputs in fixtures.items():
        stages = growing.make_slow(max(x['end'] for x in inputs) + 1, selector)
        for row in inputs:
            j, mid, end = (row[k] for k in ('start', 'mid', 'end'))
            u = ''.join(x[3] for x in stages[j:mid])
            v = ''.join(x[3] for x in stages[mid:end])
            rows.append(dict(selector=selector, **row, **sparse_record(u, v)))
        print('Completed sparse fixture:', selector, flush=True)
    inputs = json.loads((assets / 'crosslevel_distinct.json').read_text())[
        'distinct_tail'
    ]
    params = contact.prefix_test(4)['parameters']
    stages = [
        growing.local_stage([j + 8, j + 9, j + 10, j + 8 + c], e)
        for j, (c, e) in enumerate(params)
    ]
    for row in inputs:
        j, mid, end = (row[k] for k in ('start', 'mid', 'end'))
        u = ''.join(x[3] for x in stages[j:mid])
        v = ''.join(x[3] for x in stages[mid:end])
        rows.append(dict(selector='distinct_tail', **row, **sparse_record(u, v)))
    return rows


def leading_term_tests():
    words = [''.join(w) for n in range(1, 7) for w in itertools.product('01', repeat=n)]
    cache = {w: pdata(w) for w in words}
    nonzero = zero = 0
    largest_contact = 0
    for u in words:
        au, eu = cache[u]
        for v in words:
            av, ev = cache[v]
            h = add(mul(au, ev), mul(av, eu), -1)
            contact = next(
                (i for i in range(len(u) + len(v)) if u[i % len(u)] != v[i % len(v)]),
                None,
            )
            if not h:
                require(contact is None, 'phase_and_split: contact is None')
                zero += 1
                continue
            k = min(y for x, y in h)
            leading = [(x, c) for (x, y), c in h.items() if y == k]
            require(
                len(leading) == 1 and abs(leading[0][1]) == 1,
                'phase_and_split: len(leading) == 1 and abs(leading[0][1]) == 1',
            )
            require(
                k == contact and v2(evaluate(h)) == k,
                'phase_and_split: k == contact and v2(evaluate(h)) == k',
            )
            largest_contact = max(largest_contact, k)
            nonzero += 1
    return dict(
        words=len(words),
        pairs=len(words) ** 2,
        zero=zero,
        nonzero=nonzero,
        largest_contact=largest_contact,
    )


def global_pd(hist, depth=4):
    zs = hist[0]
    require(zs[-1] in (2, 3), 'phase_and_split: zs[-1] in (2, 3)')
    ds = [v2(x) for x in zs]
    return [
        t
        for t in range(len(zs) - 3)
        if ds[t] <= depth
        and all(3 * ds[s] - 2 * (s - t) <= 3 * ds[t] for s in range(t, len(zs)))
    ]


def split_record(z0, ts):
    hist, C, d = setup(z0, list(ts), 15)
    zs, bs, aa, ee = hist
    k = next(k for k in range(len(bs) - max(ts)) if len({bs[t + k] for t in ts}) > 1)
    groups = [[i for i, t in enumerate(ts) if bs[t + k] == bit] for bit in (0, 1)]
    require(
        all((len(g) >= 2 for g in groups)),
        'phase_and_split: all((len(g) >= 2 for g in groups))',
    )
    values = [zs[t + k] for t in ts]
    hs = [
        min(v2(values[i] - values[j]) for i, j in itertools.combinations(g, 2))
        for g in groups
    ]
    forced = min(hs) - 1
    nexts = [zs[t + k + 1] for t in ts]
    gdiff = gcd(*(values[i] - values[0] for i in range(1, len(ts))))
    minors = [
        int(
            Matrix(
                [[1, 1, 1], [values[i] for i in inds], [nexts[i] for i in inds]]
            ).det()
        )
        for inds in itertools.combinations(range(len(ts)), 3)
    ]
    delta = gcd(*minors)
    ideal = gcd(*(sum(ci * z for ci, z in zip(c, nexts)) for c in C))
    require(ideal == delta // gdiff, 'phase_and_split: ideal == delta // gdiff')
    require(v2(ideal) == forced, 'phase_and_split: v2(ideal) == forced')
    samples = []
    K0 = C[1:]
    for pars in itertools.product(range(-2, 3), repeat=len(K0)):
        c = [C[0][i] + sum(a * b[i] for a, b in zip(pars, K0)) for i in range(len(ts))]
        initial = image(hist, ts, c, 0)
        require(initial == [d, -d * z0], 'phase_and_split: initial == [d, -d * z0]')
        Y = sum(c[i] for i in groups[1])
        X = sum(c[i] * values[i] for i in groups[1])
        s = sum(ci * z for ci, z in zip(c, nexts))
        require(2 * s == 2 * X - Y, 'phase_and_split: 2 * s == 2 * X - Y')
        a = groups[1][0]
        D = sum(c[i] * (values[i] - values[a]) for i in groups[1])
        require(
            2 * s == (2 * values[a] - 1) * Y + 2 * D,
            'phase_and_split: 2 * s == (2 * values[a] - 1) * Y + 2 * D',
        )
        require(Y % 2 ** min(hs) == 0, 'phase_and_split: Y % 2 ** min(hs) == 0')
        if not s:
            samples.append(dict(parameters=pars, coefficients=c, split_zero=True))
            continue
        require(v2(s) >= forced, 'phase_and_split: v2(s) >= forced')
        F = image(hist, ts, c, k + 1)
        content = gcd(*F)
        primitive = [x // content for x in F]
        ev = primitive[0] * z0 + primitive[1]
        require(
            ev == 2 ** (max(ts) + k + 1) * s // content,
            'phase_and_split: ev == 2 ** (max(ts) + k + 1) * s // content',
        )
        h = sum(map(abs, primitive))
        q = Fraction(2 ** v2(ev), h)
        require(q <= z0, 'phase_and_split: q <= z0')
        samples.append(
            dict(
                parameters=pars,
                coefficients=c,
                split_zero=False,
                group_mass=Y,
                raw_evaluation=s,
                valuation=v2(s),
                forced=forced,
                extra=v2(s) - forced,
                content=content,
                content_v2=v2(content),
                primitive=primitive,
                primitive_precision=v2(ev),
                Q=str(q),
            )
        )
    return dict(
        seed=z0,
        cuts=ts,
        first_split=k,
        current_values=values,
        groups=groups,
        internal_contacts=hs,
        forced=forced,
        evaluation_ideal=ideal,
        minor_gcd=delta,
        initial_d=d,
        formal_image_rank=Matrix.hstack(
            *[Matrix(image(hist, ts, c, k + 1)) for c in K0]
        ).rank(),
        samples=samples,
    )


def split_tests():
    rows = [split_record(28, (5, 6, 7, 9))]
    for z0 in (28, 704):
        hist = history(z0)
        pd = global_pd(hist, 3)
        used = 0
        for ts in itertools.combinations(pd, 4):
            if max(ts) + 8 >= len(hist[1]):
                continue
            k = next(
                (k for k in range(8) if len({hist[1][t + k] for t in ts}) > 1), None
            )
            if k is None or sum(hist[1][t + k] for t in ts) != 2:
                continue
            hs = []
            for bit in (0, 1):
                vv = [hist[0][t + k] for t in ts if hist[1][t + k] == bit]
                hs.append(v2(vv[0] - vv[1]))
            if min(hs) < 2:
                continue
            rows.append(split_record(z0, ts))
            used += 1
            if used == 4:
                break
        # Two groups of three may have a rank-two image of formal identities.
        found = 0
        for ts in itertools.combinations(pd[:18], 6):
            if max(ts) + 8 >= len(hist[1]):
                continue
            k = next(
                (k for k in range(8) if len({hist[1][t + k] for t in ts}) > 1), None
            )
            if k is None or sum(hist[1][t + k] for t in ts) != 3:
                continue
            rows.append(split_record(z0, ts))
            found += 1
            if found == 1:
                break
    return rows


def singleton_eliminant_counterexample():
    Z = symbols('Z')
    for z0 in (28, 704):
        hist = history(z0)
        for ts in itertools.combinations(range(min(32, len(hist[1]) - 3)), 4):
            bits = [hist[1][t] for t in ts]
            if sum(bits) not in (1, 3):
                continue
            special = bits.index(1) if sum(bits) == 1 else bits.index(0)
            rest = [i for i in range(4) if i != special]
            # All remaining cuts share a two-step word, while the isolated
            # cut differs from them at both steps. the stated singleton hypotheses hold.
            if len({tuple(hist[1][ts[i] : ts[i] + 2]) for i in rest}) != 1:
                continue
            if hist[1][ts[special] + 1] == hist[1][ts[rest[0]] + 1]:
                continue
            hist, C, d = setup(z0, list(ts), 3)
            rows = [[image(hist, ts, c, k) for c in C] for k in (1, 2)]
            polys = Matrix([[a * Z + b for a, b in row] for row in rows])
            poly = Poly(polys.det(), Z)
            if poly.is_zero:
                continue
            require(poly.eval(z0) == 0, 'phase_and_split: poly.eval(z0) == 0')
            evs = [[a * z0 + b for a, b in row] for row in rows]
            require(Matrix(evs).det() == 0, 'phase_and_split: Matrix(evs).det() == 0')
            return dict(
                seed=z0,
                cuts=ts,
                initial_d=d,
                basis=C,
                isolated_index=special,
                words=[hist[1][t : t + 2] for t in ts],
                forms=rows,
                eliminant_coefficients=list(map(int, poly.all_coeffs())),
                degree=int(poly.degree()),
                nonzero_polynomial=True,
                vanishes_at_source=True,
            )
    raise AssertionError('No singleton polynomial counterexample found')


if __name__ == '__main__':
    result = dict(
        sparse=sparse_tests(),
        leading_term=leading_term_tests(),
        splits=split_tests(),
        singleton_counterexample=singleton_eliminant_counterexample(),
    )
    # The rational extension Q<=z0 is false, even with z0>2.
    z = Fraction(12, 5)
    F = (1, 4)
    L = F[0] * z + F[1]
    q = Fraction(2 ** (v2(L.numerator) - v2(L.denominator)), sum(map(abs, F)))
    require(q == Fraction(32, 5) > z, 'phase_and_split: q == Fraction(32, 5) > z')
    result['rational_consumer_counterexample'] = dict(
        seed=str(z), form=F, Q=str(q), height=12
    )
    Path(sys.argv[3]).write_text(json.dumps(result, indent=2))
    print('Cross-level cases:', len(result['sparse']))
    for selector in ('de_bruijn', 'thue_morse', 'distinct_tail'):
        rs = [r for r in result['sparse'] if r['selector'] == selector]
        print(
            selector,
            'terms',
            min(r['terms'] for r in rs),
            max(r['terms'] for r in rs),
            'cleared',
            min(r['cleared_terms'] for r in rs),
            max(r['cleared_terms'] for r in rs),
            'excess',
            sorted({r['excess'] for r in rs}),
        )
    for row in result['splits']:
        ss = [r for r in row['samples'] if not r['split_zero']]
        print(
            'Split',
            row['seed'],
            row['cuts'],
            'k',
            row['first_split'],
            'contacts',
            row['internal_contacts'],
            'ideal',
            row['evaluation_ideal'],
            'forced',
            row['forced'],
            'rank',
            row['formal_image_rank'],
            'extras',
            sorted({s['extra'] for s in ss}),
            'zeros',
            len(row['samples']) - len(ss),
        )
    print('Singleton polynomial counterexample:', result['singleton_counterexample'])
    print(
        'Rational consumer counterexample:', result['rational_consumer_counterexample']
    )
