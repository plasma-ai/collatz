"""Fresh exact checks of nested-support witnesses, without replaying searches.

The fixed-value maxima are exhaustive one-dimensional congruence calculations.
The positive-image tables are finite candidates, not optimum assertions.
"""

import json
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt
from pathlib import Path

from flint import fmpz_mat

from .anchored_precision import integer_rows
from .checks import require as need
from .words import orbit_tape, stage, valuation

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
CASES = {
    'ternary1': (1, 3, 1),
    'ternary3': (3, 3, 1),
    'ternary27': (27, 3, 1),
    'halving': (2**30, 3, 1),
    'shallow_long': ((4**8 - 1) // 3, 3, 1),
    'signed5': (-5, 3, 1),
    'signed17': (-17, 3, 1),
    'minus5': (5, 3, -1),
    'minus17': (17, 3, -1),
    'quinary7': (7, 5, 1),
    'L4901_k1': (3, 3, 1),
    'L4901_k2': (3, 3, 1),
    'L4902': (3, 3, 1),
}


def dot(a, b):
    need(len(a) == len(b), 'equal vector lengths')
    return sum(x * y for x, y in zip(a, b))


def load(name):
    return json.loads((ASSETS / (name + '.json')).read_text())


def data(n, a, b, tape, actual):
    x, p, D = F(n), 1, 0
    zs, forms, ps = [(a - 2) * x + b], [(a - 2, b)], [1]
    for t, v in enumerate(tape):
        if actual:
            need(x.denominator == 1 and x.numerator % 2 == v, 'actual parity')
        x = (a * x + b) / 2 if v else x / 2
        p *= a**v
        D = a**v * D + b * (1 - v) * 2**t
        zs.append((a - 2) * x + b)
        forms.append(((a - 2) * p, b * p + D))
        ps.append(p)
        need(
            forms[-1][0] * n + forms[-1][1] == 2 ** (t + 1) * zs[-1], 'affine identity'
        )
    return zs, forms, ps


def setup(label, length):
    n, a, b = CASES[label]
    formal = label.startswith('L49')
    if formal:
        tape, j = [], 0
        while len(tape) < length:
            tape.extend(stage(j, label))
            j += 1
        tape = tape[:length]
    else:
        tape = orbit_tape(n, length, a, b)[0]
    return data(n, a, b, tape, not formal)


def bank(trace, T, S, columns):
    zs, forms, ps = trace
    need(columns == sorted(set(columns)), 'ordered distinct support')
    need(columns[0] == T and columns[-1] == T + S, 'support endpoints')
    R = [[zs[t + k] for t in columns] for k in (0, 1)]
    E = [zs[t + 2] for t in columns]
    rho = [2 ** (T + S - t) for t in columns]
    Phi = [[w * forms[t + 2][k] for w, t in zip(rho, columns)] for k in (0, 1)]
    return R, E, rho, Phi, ps[T]


def hnf(rows):
    if not rows:
        return []
    H = fmpz_mat(rows).hnf()
    return [
        [int(H[i, j]) for j in range(H.ncols())]
        for i in range(H.nrows())
        if any(H[i, j] for j in range(H.ncols()))
    ]


def zero_step(R, E, Phi):
    rows = integer_rows([r[1:] for r in R] + [E[1:], Phi[0][1:]])
    lifted = hnf(list(map(list, zip(*rows))))
    zeros = [row[3] for row in lifted if not any(row[:3])]
    need(len(zeros) <= 1, 'source-zero image has rank at most one')
    return abs(zeros[0]) if zeros else 0


def witness(n, ctx, w, anchor=1):
    R, E, rho, Phi, _ = ctx
    q = w['q']
    need(len(q) == len(rho) and all(type(x) is int for x in q), 'integer coefficients')
    need(q[0] == anchor and all(dot(r, q) == 0 for r in R), 'anchored cancellations')
    raw = [dot(r, q) for r in Phi]
    price = dot(rho, list(map(abs, q)))
    need(price == w['price'], 'literal original coefficient price')
    if anchor == 0:
        need(dot(E, q) == 0 and raw == w['image'], 'source-zero circuit image')
        need(raw[0] % 2 and raw[1] == -n * raw[0], 'odd source-zero image')
        return raw, price
    g = gcd(*raw)
    need(g > 0 and g == w['full_content'], 'full scalar content')
    pair = [x // g for x in raw]
    need(pair == w['primitive'], 'primitive pair')
    return pair, price


def fixed_values(rows, traces):
    certified = 0
    selected = {}
    for row in rows:
        label, n, T, S = (row[k] for k in ('label', 'n', 'T', 'S'))
        need(n == CASES[label][0], 'fixed original reference')
        ctx = bank(traces[label], T, S, row['columns'])
        R, E, rho, Phi, p = ctx
        w = row['witness']
        pair, price = witness(n, ctx, w)
        y, u, L = row['selected'], row['odd_unit'], T + S + 2
        need(y > 0 and u % 2 == 1 and y // 2 ** valuation(y) == u, 'selected odd unit')
        need(selected.setdefault(label, y) == y, 'same selected value on nested banks')
        need(dot(E, w['q']) == p * y, 'literal selected value')
        h = zero_step(R, E, Phi)
        need(h > 0 and h % p == 0, 'native zero step')
        hb, alpha = h // p, dot(Phi[0], w['q']) // p
        need(
            dot(Phi[0], w['q']) == p * alpha and alpha == w['alpha'],
            'native image coordinate',
        )
        divisors = sorted(
            {g for k in range(1, isqrt(u) + 1) if u % k == 0 for g in (k, u // k)}
        )
        need(divisors == row['odd_divisors_checked'], 'all odd divisors checked')
        candidates = []
        r = valuation(y)
        for g in divisors:
            common = gcd(hb, g)
            if alpha % common:
                continue
            mod = g // common
            k0 = (-alpha // common) * pow(hb // common, -1, mod) % mod if mod > 1 else 0
            base, step = alpha + hb * k0, hb * mod
            center = (F(2**L * y, n) - base) / step
            for k in {floor(center), ceil(center)}:
                aa = base + step * k
                bb = 2**L * y - n * aa
                candidates.append(F(2 ** (L + r) * gcd(aa, u), abs(aa) + abs(bb)))
        optimum = max(candidates)
        M = valuation(pair[0] * n + pair[1])
        need(M == w['precision'], 'primitive valuation')
        need(
            optimum == F(w['quality']) == F(row['unrestricted_quality']),
            'exact fixed-value optimum',
        )
        need(optimum == F(2**M, sum(map(abs, pair))), 'attainment by paid witness')
        need(F(price, 2**S) == F(w['normalized_price']), 'normalized price')
        budgets = [C for C in (4, 16, 64, 256) if price <= C * 2**S]
        need(budgets == row['exact_budget_optima'], 'certified budget maxima')
        certified += len(budgets)
        if label.startswith('L49'):
            A, B = traces[label][1][L]
            residue = -B * pow(A, -1, 2**L) % 2**L
            k = valuation(residue - n)
            need(
                k == 2 and valuation(w['full_content']) >= L - k,
                'phase forces binary content',
            )
            need(M <= k + r, 'imposed-value precision ceiling')
    return certified


def positive_images(rows, traces):
    count, previous = 0, {}
    for row in rows:
        label, n, T, S, L = (row[k] for k in ('label', 'n', 'T', 'S', 'L'))
        need(n == CASES[label][0] and L == T + S + 2, 'same source and endpoint')
        ctx = bank(traces[label], T, S, row['columns'])
        A, B = traces[label][1][L]
        residue = -B * pow(A, -1, 2**L) % 2**L
        need(residue == row['residue'], 'compatible finite residue')
        best = {str(C): None for C in (4, 16, 64, 256)}
        for w in row['witnesses']:
            pair, price = witness(n, ctx, w)
            a, b = pair
            need(a > 0 and b >= 0, 'positive cone')
            M = max(0, L - valuation(w['full_content']))
            quality = F(2**M, a + b)
            need(
                M == w['guaranteed_precision'] and quality == F(w['quality']),
                'guaranteed quality',
            )
            need((a * residue + b) % 2**M == 0, 'tape congruence')
            need(F(price, 2**S) == F(w['normalized_price']), 'full normalized price')
            need(
                dot(ctx[1], w['q']) == F(w['selected']),
                'selected rational value retained',
            )
            value = a * n + b
            need(value == w['original_source_value'], 'original reference evaluation')
            need(bool(value) == w['nonzero_at_original_source'], 'nonvanishing flag')
            if not label.startswith('L49') and value:
                need(
                    value % 2**M == 0 and quality <= max(1, abs(n)),
                    'actual integer source cap',
                )
            for C in best:
                if price <= int(C) * 2**S:
                    best[C] = max(best[C] or F(0), quality)
            count += 1
        need(
            best
            == {
                C: F(q) if q is not None else None
                for C, q in row['tested_budget_best'].items()
            },
            'finite tested budget frontier',
        )
        if label in previous:
            old = previous[label]
            need(
                set(old['columns']) <= set(row['columns']) and old['T'] == T,
                'nested support',
            )
            for C, q in old['tested_budget_best'].items():
                if q is not None:
                    need(
                        best[C] is not None and best[C] >= F(q),
                        'retained earlier budget quality',
                    )
        previous[label] = row
    return count


def integer_columns(rows, traces):
    count = 0
    for row in rows:
        label, n, T = row['label'], row['n'], row['T']
        trace = traces[label]
        changes, columns, previous = [], [], []
        for record in row['source_zero_steps']:
            S, time = record['S'], record['last']
            need(time == T + S, 'column endpoint')
            allowed = [t for t in row['columns'] if t <= time]
            ctx = bank(trace, T, S, allowed)
            R, E, _, Phi, p = ctx
            h = zero_step(R, E, Phi)
            need(h == record['h'], 'complete zero image step')
            need(
                (valuation(h) if h else None) == record['v2h'], 'binary zero image step'
            )
            need(F(h, p) == F(record['hbar']), 'native zero image step')
            if label.startswith('L49'):
                if h:
                    L = T + S + 2
                    A, B = trace[1][L]
                    residue = -B * pow(A, -1, 2**L) % 2**L
                    need(
                        valuation(residue - n) == 2 and valuation(h) >= L - 2,
                        'formal zero-step phase bound',
                    )
            else:
                col = [trace[0][time + k] for k in range(3)]
                need(all(x.denominator == 1 for x in col), 'integral state column')
                columns.append(list(map(int, col)))
                basis = hnf(columns)
                if basis != previous:
                    changes.append(dict(last=time, basis=basis))
                previous = basis
        need(changes == row['module_changes'], 'complete finite column module changes')
        for w in row['odd_circuits']:
            S = w['S']
            need(w['last'] == T + S, 'odd circuit endpoint')
            ctx = bank(trace, T, S, list(range(T, T + S + 1)))
            need(
                all(
                    q == 0 for j, q in enumerate(w['q']) if T + j not in row['columns']
                ),
                'circuit uses allowed columns',
            )
            witness(n, ctx, w, anchor=0)
            count += 1
    rational = data(F(1, 5), 3, 1, [1, 0, 0] * 3, False)
    ctx = bank(rational, 0, 4, list(range(5)))
    q = [0, -1, 0, 0, 1]
    need(
        all(dot(r, q) == 0 for r in ctx[0]) and dot(ctx[1], q) == 0,
        'rational cycle zero circuit',
    )
    need([dot(r, q) for r in ctx[3]] == [-15, 3], 'rational odd image control')
    return count


def run():
    fixed = load('nested_fixed_values')
    columns = load('nested_integer_columns')
    positive = load('nested_positive_images')
    stages = load('stage_positive_images')
    lengths = {}
    for row in fixed + columns + positive + stages:
        lengths[row['label']] = max(
            lengths.get(row['label'], 0), max(row['columns']) + 2
        )
    traces = {label: setup(label, length) for label, length in lengths.items()}
    return dict(
        fixed_value_banks=len(fixed),
        certified_budget_maxima=fixed_values(fixed, traces),
        odd_circuits=integer_columns(columns, traces),
        positive_lifts=positive_images(positive, traces),
        stage_lifts=positive_images(stages, traces),
    )
