"""Reconstruct every retained bank and verify exact witnesses at one source."""

from fractions import Fraction
from functools import reduce
from itertools import combinations
import json
from math import gcd
from pathlib import Path

from sympy import Matrix

import arithmetic as ar
import fixed_values
import kernels as ker
import lattices as lat
import precision_cost as cost
import smith
import three_exit_prices


ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def inputs(name):
    return json.loads((ASSETS / name).read_text())


def lattice_banks():
    """Check saturation, all maximal-minor formulas, and individual contents."""
    cache = {}
    histories = {}
    count = 0
    for case in inputs('lattice_cases.json'):
        z, r, k = (case[key] for key in ('z', 'r', 'k'))
        if z not in histories:
            histories[z] = ar.history(z, 20000)
        history = histories[z]
        bank = ar.exits(z, history)[k : k + r + 4]
        rows = [ker.rows(z, bank, history, j) for j in range(r + 2)]
        constraints = lat.independent(
            [[e['a'] ** 2 for e in bank]]
            + [[ker.val(row, z) for row in rr] for rr in rows[:-1]]
        )
        basis, delta, _ = ker.kernel_Z(constraints)
        ker.check(len(basis) == 2, 'retained two-dimensional kernel')
        ker.check(delta == ker.divisor(constraints), 'saturated kernel index')
        image = [ker.mix(w, rows[-1]) for w in basis]
        f = [row[0] for row in rows[-1]]
        g = [row[1] for row in rows[-1]]
        df, dg = (ker.divisor(constraints + [row]) for row in (f, g))
        determinant = abs(image[0][0] * image[1][1] - image[0][1] * image[1][0])
        ker.check(
            ker.divisor(constraints + [f, g]) == delta * determinant,
            'full output-lattice index',
        )
        ker.check(df == delta * gcd(*(row[0] for row in image)), 'leading ideal')
        ker.check(dg == delta * gcd(*(row[1] for row in image)), 'constant ideal')
        ker.check(
            gcd(df, dg) == delta * reduce(gcd, (v for row in image for v in row)),
            'full lattice content',
        )
        matrix = [list(col) for col in zip(*image)]
        diagonal, _, q = smith.smith2(matrix)
        inverse = smith.inverse(q)
        d1, d2 = diagonal[0][0], diagonal[1][1]
        for s, t in ((1, 0), (0, 1), (3, 5), (14, -21), (-11, 13)):
            c = gcd(s, t)
            u = [sum(x * y for x, y in zip(row, (s // c, t // c))) for row in inverse]
            full = tuple(s * x + t * y for x, y in zip(*image))
            ker.check(
                gcd(*full) == c * d1 * gcd(u[0], d2 // d1),
                'individual full Smith content',
            )
            count += 1

        old_constraints = lat.independent([row[:-1] for row in constraints])
        old_w, old_delta, _ = ker.maximal_kernel(old_constraints)
        old_rows = [rr[:-1] for rr in rows]
        old_first = ker.mix(old_w, old_rows[-1])
        determinants = tuple(
            int(Matrix(old_constraints + [[v[i] for v in old_rows[-1]]]).det())
            for i in (0, 1)
        )
        ker.check(
            determinants
            == tuple((-1) ** len(old_constraints) * old_delta * v for v in old_first),
            'codimension-one full row',
        )
        ker.check(
            gcd(*determinants) == old_delta * gcd(*old_first),
            'codimension-one full content',
        )
        prices = [sum(map(abs, ker.coeff(e, z))) for e in bank]
        basis = lat.gauss(basis, prices)
        cache[z, r, k] = dict(
            history=history,
            bank=bank,
            rows=rows,
            basis=basis,
            prices=prices,
            old_weights=old_w,
            old_cost=ker.price(old_w, z, bank[:-1]),
            old_Q=ar.Qfrac(old_first, z),
        )
    ker.check(len(cache) == 160 and count == 800, 'complete retained bank list')
    return cache, dict(banks=len(cache), individual_contents=count)


def double_banks():
    """Replay the formal double root, all common zero shifts and first failure."""
    histories = {}
    unique = 0
    tested = 0
    for case in inputs('double_cases.json'):
        z = case['z']
        if z not in histories:
            histories[z] = ar.history(z, 20000)
        history = histories[z]
        by_time = {e['T']: e for e in ar.exits(z, history)}
        bank = [by_time[t] for t in case['times']]
        w, a, _ = ker.double_kernel(z, bank)
        initial = (-a * z, a * z * z)
        ker.check(
            ker.mix(w, ker.rows(z, bank, history, 0)) == initial,
            'genuine initial double root',
        )
        ker.check(a % 2 == 1, 'odd quadratic multiplier')
        us = [e['u'] for e in bank]
        ker.check(
            [ar.v2(x) for x in w] == [us[1] + us[2] - 2 * us[0], us[2] - us[1], 0],
            'exact double-root weight valuations',
        )
        lengths = [e['u'] - e['T'] for e in bank]
        first = min(lengths)
        for j in range(first):
            ker.check(
                ker.mix(w, ker.rows(z, bank, history, j)) == initial,
                'unchanged common zero shifts',
            )
        affected = [i for i in range(3) if lengths[i] == first]
        predicted = list(initial)
        for i in affected:
            e = bank[i]
            c = ker.coeff(e, z)[1]
            predicted[0] += w[i] * c * 2 * e['a']
            predicted[1] += w[i] * c * (2 * e['b'] + 2 ** e['u'])
        row = ker.mix(w, ker.rows(z, bank, history, first))
        ker.check(tuple(predicted) == row, 'complete first changed-branch row')
        content = gcd(*row)
        ker.check(ar.v2(content) == ar.v2(z), 'complete dyadic content')
        value = ker.val(row, z)
        ker.check(value != 0, 'retained finite first-failure witness')
        if len(affected) == 1:
            expected = us[1] + us[2] - us[0] if affected[0] == 0 else us[2]
            ker.check(ar.v2(value // content) == expected, 'unique-minimum precision')
            unique += 1
        ker.check(ker.price(w, z, bank) > 0, 'charged original representation')
        tested += 1
    ker.check(tested == 196 and unique == 73, 'double-root finite scope')
    return dict(banks=tested, unique_minimum=unique)


def map_controls():
    """Positive and signed zero cycles, and the changed quinary correction."""
    for z, beta, steps in ((2, 1, 20), (4, -1, 25)):
        history = ker.generalized_history(z, steps, 3, beta, False)
        bank = ker.generalized_exits(z, history, beta)[:3]
        w, a, _ = ker.double_kernel(z, bank)
        ker.check(
            ker.mix(w, ker.rows(z, bank, history, 0, beta)) == (-a * z, a * z * z),
            'cycle has genuine initial polynomial',
        )
        for j in range(10):
            ker.check(
                ker.val(ker.mix(w, ker.rows(z, bank, history, j, beta)), z) == 0,
                'cycle is not a nonzero failure supplier',
            )
        if z == 2:
            ker.check(w == (192, -28, 1) and a == 189, 'positive-cycle exact weights')
    quinary = 0
    for z in (4, 7, 10, 16, 31):
        history = ker.generalized_history(z, 140, 5, 1, False)
        ker.check(
            all(y % 3 == 1 for y, *_ in history), 'quinary shifted integer lattice'
        )
        bank = ker.generalized_exits(z, history)[:3]
        w, a, _ = ker.double_kernel(z, bank)
        lengths = [e['u'] - e['T'] for e in bank]
        first = min(lengths)
        initial = (-a * z, a * z * z)
        for j in range(first):
            ker.check(
                ker.mix(w, ker.rows(z, bank, history, j)) == initial,
                'quinary common zero shifts',
            )
        predicted = list(initial)
        for i, e in enumerate(bank):
            if lengths[i] == first:
                c = ker.coeff(e, z)[1]
                predicted[0] += w[i] * c * 4 * e['a']
                predicted[1] += w[i] * c * (4 * e['b'] + 3 * 2 ** e['u'])
        ker.check(
            ker.mix(w, ker.rows(z, bank, history, first)) == tuple(predicted),
            'quinary branch correction is different',
        )
        quinary += 1
    return dict(zero_cycles=2, quinary_banks=quinary)


def neighbouring_prices():
    """Finite optimized height need not decrease as the base odd suffix grows."""
    expected = [
        (
            77032,
            6,
            2**65,
            [26, 33, 36],
            250151,
            (0, -81, 1),
            Fraction(8589934592, 1952302269163),
            20278661067785423120,
        ),
        (
            77032,
            7,
            2**65,
            [33, 36, 39],
            422131,
            (0, -9, 1),
            Fraction(137438953472, 6123194779841),
            24624758951531410432,
        ),
    ]
    out = []
    for z, k, budget, times, q, weights, ratio, price in expected:
        result = three_exit_prices.original_price_scan(z, k, budget)
        ker.check(
            result['times'] == times and result['q'] == q, 'neighbouring actual bank'
        )
        ker.check(
            tuple(result['winner']['weights']) == weights, 'complete budget optimizer'
        )
        ker.check(
            Fraction(*result['best_Q']) == ratio, 'exact optimized primitive ratio'
        )
        ker.check(
            result['winner']['original_cost'] == price, 'unchanged original budget'
        )
        history = ar.history(z, 20000)
        anchor = 24 if k == 6 else 30
        depth = ar.v2(history[anchor][0])
        ker.check(depth == (2 if k == 6 else 3), 'shallow preceding anchor')
        ker.check(
            all(
                3 * ar.v2(history[t][0]) - 2 * (t - anchor) <= 3 * depth
                for t in range(anchor, len(history))
            ),
            'pd inequality through complete finite orbit',
        )
        ker.check(
            history[-1][0] in (2, 3)
            and 3 - 2 * (len(history) - 1 - anchor) <= 3 * depth,
            'remaining cycle also satisfies pd inequality',
        )
        out.append(result)
    ker.check(
        Fraction(*out[1]['best_Q']) > Fraction(*out[0]['best_Q']),
        'optimized height increases with q in this same-source example',
    )
    return out


def price_frontiers(cache):
    """Verify all witnesses, exact feasible endpoints and first infeasible prices."""
    checked = 0
    for witness in inputs('precision_frontiers.json'):
        z, r, k = (witness[key] for key in ('z', 'r', 'k'))
        item = cache[z, r, k]
        bank, rows, basis, prices = (
            item[key] for key in ('bank', 'rows', 'basis', 'prices')
        )
        ker.check(witness['times'] == [e['T'] for e in bank], 'actual exit times')
        budget = witness['budget']
        ker.check(item['old_cost'] == budget, 'exact embedded minor budget')
        ker.check(
            item['old_Q'] == Fraction(*witness['old']['Q']), 'embedded minor ratio'
        )
        best = witness['best']
        w = best['weights']
        ker.check(
            sum(x * e['a'] ** 2 for x, e in zip(w, bank)) == 0,
            'same leading constraint',
        )
        initial = ker.mix(w, rows[0])
        ker.check(
            initial[0] == best['initial_multiplier'] and initial[0] != 0,
            'genuine original polynomial',
        )
        for rr in rows[:-1]:
            ker.check(
                ker.val(ker.mix(w, rr), z) == 0, 'prescribed evaluated zero shifts'
            )
        row = ker.mix(w, rows[-1])
        content = gcd(*row)
        value = ker.val(row, z)
        ker.check(value != 0 and list(row) == best['row'], 'nonzero full first failure')
        ker.check(content == best['content'], 'complete numerical gcd')
        ker.check(
            [x // content for x in row] == best['primitive'],
            'primitive full coordinates',
        )
        ker.check(
            ar.v2(value) == best['raw_precision']
            and ar.v2(value // content) == best['primitive_precision'],
            'raw and primitive precision distinguished',
        )
        ker.check(
            ar.Qfrac(row, z) == Fraction(*best['Q']) > item['old_Q'],
            'same-budget primitive improvement',
        )
        ker.check(
            cost.price(w, prices) == best['cost'] <= budget, 'original prefix price'
        )
        requested = best['K']
        minimum, _ = cost.cheapest(z, rows, basis, prices, requested)
        ker.check(
            minimum['cost'] == best['cost'], 'exact least price at witness precision'
        )
        last = witness['last_feasible_raw_precision']
        feasible, _ = cost.cheapest(z, rows, basis, prices, last)
        infeasible, _ = cost.cheapest(z, rows, basis, prices, last + 1)
        ker.check(
            feasible['cost'] <= budget < infeasible['cost'],
            'complete precision frontier',
        )
        ker.check(
            witness['first_infeasible']
            == dict(K=last + 1, minimum_cost=infeasible['cost']),
            'first infeasible minimum matches retained input',
        )
        fixed = fixed_values.optimize(z, bank, rows, basis, budget)
        ker.check(
            fixed['complete'] and fixed['winner'] is None,
            'prescribed pure-value progression fails this budget',
        )
        checked += 1
    ker.check(checked == 45, 'all retained price witnesses')
    return dict(improved_witnesses=checked, pure_value_failures=checked)


def exhaustive_prices(cache):
    """Separate enumeration in original saturated coordinates checks minima."""
    report = []
    for z in (28, 704):
        for r in (1, 2, 3):
            item = cache[z, r, 0]
            rows, basis, prices = (item[key] for key in ('rows', 'basis', 'prices'))
            image = [ker.mix(w, rows[-1]) for w in basis]
            base = ar.v2(gcd(*(ker.val(row, z) for row in image)))
            for precision in (base, base + 3, base + 6):
                winner, _ = cost.cheapest(z, rows, basis, prices, precision)
                budget = winner['cost']
                u, v = basis
                sb, tb = [], []
                for i, j in combinations(range(len(u)), 2):
                    d = abs(u[i] * v[j] - u[j] * v[i])
                    if d:
                        sb.append(
                            int(
                                budget
                                * (
                                    Fraction(abs(v[j]), prices[i])
                                    + Fraction(abs(v[i]), prices[j])
                                )
                                // d
                            )
                        )
                        tb.append(
                            int(
                                budget
                                * (
                                    Fraction(abs(u[j]), prices[i])
                                    + Fraction(abs(u[i]), prices[j])
                                )
                                // d
                            )
                        )
                smax, tmax = min(sb), min(tb)
                ker.check(
                    (2 * smax + 1) * (2 * tmax + 1) < 200000,
                    'explicit finite check size',
                )
                smallest = None
                for s in range(-smax, smax + 1):
                    for t in range(-tmax, tmax + 1):
                        w = cost.add(u, v, s, t)
                        price = cost.price(w, prices)
                        if price > budget:
                            continue
                        f0 = ker.mix(w, rows[0])
                        value = ker.val(ker.mix(w, rows[-1]), z)
                        if not f0[0] or not value or value % 2**precision:
                            continue
                        smallest = price if smallest is None else min(price, smallest)
                ker.check(
                    smallest == budget, 'independent complete coordinate enumeration'
                )
                report.append(
                    dict(
                        z=z,
                        r=r,
                        precision=precision,
                        smax=smax,
                        tmax=tmax,
                        minimum=budget,
                    )
                )
    item = cache[28, 1, 0]
    rows, basis, prices = (item[key] for key in ('rows', 'basis', 'prices'))
    eu, ev = [ker.val(ker.mix(w, rows[-1]), 28) for w in basis]
    h, s, t = ar.egcd(eu, ev)
    w = cost.add(*basis, s, t)
    zero = cost.add(*basis, ev // h, -eu // h)
    if not ker.mix(w, rows[0])[0]:
        w = tuple(a + b for a, b in zip(w, zero))
    budget = cost.price(w, prices)
    positive = fixed_values.optimize(28, item['bank'], rows, basis, budget)
    ker.check(
        positive['complete'] and positive['winner'] is not None,
        'known pure-value Bezout witness survives the optimizer',
    )
    ker.check(len(report) == 18, 'all separate exact price checks')
    return dict(exhaustive=report, pure_value_positive_budget=budget)
