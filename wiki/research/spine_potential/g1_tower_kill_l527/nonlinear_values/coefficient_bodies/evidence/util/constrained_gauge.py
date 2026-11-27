"""Exact rational quotient norms, retaining the full quadratic section kernel."""

from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import sys, types, importlib, math, json
import flint

flint.ctx.threads = 1
from .shared import lin, env, c, b, OUT


def solve_square(A, rhs):
    a = flint.fmpq_mat(A)
    if not a.det():
        return None
    ans = a.solve(flint.fmpq_mat([[int(v)] for v in rhs]))
    return [Q(str(row[0])) for row in ans.tolist()]


def minimum(Y, V, weights, z):
    """All vertices of the l1 arrangement on E^{-1}(z), for small fibers."""
    r = len(Y)
    n = len(weights)
    if not r >= 2:
        raise AssertionError('Exact obligation failed: r >= 2')
    if not flint.fmpz_mat(V).rank() == r:
        raise AssertionError('Exact obligation failed: flint.fmpz_mat(V).rank() == r')
    best = None
    bestcoef = None
    tried = 0
    for zeros in combinations(range(n), r - 2):
        A = [[Y[k][i] for k in range(r)] for i in range(2)]
        A += [[V[k][i] for k in range(r)] for i in zeros]
        coef = solve_square(A, list(z) + [0] * (r - 2))
        if coef is None:
            continue
        tried += 1
        lift = [sum((coef[k] * V[k][i] for k in range(r))) for i in range(n)]
        val = sum((abs(v) * w for v, w in zip(lift, weights)))
        if best is None or val < best:
            best = val
            bestcoef = coef
    if not best is not None:
        raise AssertionError('Exact obligation failed: best is not None')
    lift = [sum((bestcoef[k] * V[k][i] for k in range(r))) for i in range(n)]
    if not [sum((bestcoef[k] * Y[k][i] for k in range(r))) for i in range(2)] == list(
        z
    ):
        raise AssertionError(
            'Exact obligation failed: [sum((bestcoef[k] * Y[k][i] for k in range(r))) for i in range(2)] == list(z)'
        )
    den = math.lcm(*(v.denominator for v in lift))
    return (
        best,
        {
            'basis_coordinates': [str(v) for v in bestcoef],
            'lift': [str(v) for v in lift],
            'denominator': den,
            'integer_lift': [int(v * den) for v in lift],
            'vertices': tried,
        },
    )


def case(f, L, M, label, p=3, alpha=None, direction=None):
    K = lin.kernel(f, L, M, p)
    V = []
    Y = []
    for v in K.tolist():
        v = list(map(int, v))
        A1 = c.sparse(v[: L + 1])
        A2 = c.sparse(v[L + 1 :])
        C = lin.quotient(A2, L, p)
        V.append(v[: L + 1] + [C.get(i, 0) for i in range(L)])
        full = c.add(
            c.multiply(A1, f, M + 1), c.multiply(A2, c.multiply(f, f, M + 1), M + 1)
        )
        if not all((n <= L for n in full)):
            raise AssertionError('Exact obligation failed: all((n <= L for n in full))')
        Y.append([c.evaluate(A1, L, p), c.evaluate(full, L, p)])
    rank = flint.fmpz_mat(Y).rank()
    print(label, L, M, 'rank', K.nrows(), 'image', rank, flush=True)
    if rank != 2:
        return {'label': label, 'L': L, 'M': M, 'rank': K.nrows(), 'image_rank': rank}
    if K.nrows() > 4:
        return {
            'label': label,
            'L': L,
            'M': M,
            'rank': K.nrows(),
            'image_rank': rank,
            'not_optimized': 'fiber dimension above enumeration ceiling',
        }
    basis = c.hnf(Y)
    sat = c.odd_saturation(basis)
    g = math.gcd(*(v for row in sat for v in row))
    sat = [[v // g for v in row] for row in sat]
    if not (sat[0][0] == 1 and sat[1][0] == 0):
        raise AssertionError(
            'Exact obligation failed: sat[0][0] == 1 and sat[1][0] == 0'
        )
    nu = c.v2(sat[1][1])
    res = -sat[0][1] % (1 << nu)
    if not sat[1][1] == 1 << nu:
        raise AssertionError('Exact obligation failed: sat[1][1] == 1 << nu')
    size, z = env.rootfree_min(res, nu)
    if direction is not None:
        z = tuple(direction)
        size = sum((abs(a) for a in z))
        if not env.permitted(*z):
            raise AssertionError('Exact obligation failed: env.permitted(*z)')
    weights = [2**i * p ** (L - i) for i in range(L + 1)] + [
        2**i * p ** (L - i) for i in range(L)
    ]
    cost, witness = minimum(Y, V, weights, z)
    h = math.gcd(*z)
    prim = tuple((v // h for v in z))
    primitive_cost = cost / h
    precision = 1200
    alpha_residue = c.alpha_mod(f, precision)
    value = (z[0] * alpha_residue + z[1]) % (1 << precision)
    if not value:
        raise AssertionError('Exact obligation failed: value')
    value_order = c.v2(value)
    common_order = min(
        (c.v2((aa * alpha_residue + bb) % (1 << precision)) for aa, bb in sat)
    )
    order = value_order - c.v2(h)
    gain = Q(1 << order) / primitive_cost
    pair_gain = Q(1 << value_order, size)
    record = {
        'label': label,
        'L': L,
        'M': M,
        'rank': K.nrows(),
        'image_rank': rank,
        'basis': basis,
        'common_factor': g,
        'lattice_index_v2': nu,
        'common_order': common_order,
        'direction_order': value_order,
        'signed_direction': list(z),
        'primitive_direction': list(prim),
        'W': str(cost),
        'W_over_pair_height': str(cost / size),
        'primitive_W': str(primitive_cost),
        'primitive_order': order,
        'W_gain': str(gain),
        'W_gain_bits': math.log2(gain),
        'pair_gain_bits': math.log2(pair_gain),
        'witness': witness,
    }
    l = witness['integer_lift']
    A1 = c.sparse(l[: L + 1])
    C = c.sparse(l[L + 1 :])
    A2 = c.add(c.shifted(C, 1, p), c.shifted(C, 0, -2))
    total = c.add(
        c.multiply(A1, f, M + 1), c.multiply(A2, c.multiply(f, f, M + 1), M + 1)
    )
    if not all((n <= L for n in total)):
        raise AssertionError('Exact obligation failed: all((n <= L for n in total))')
    got = [c.evaluate(A1, L, p), c.evaluate(total, L, p)]
    if not got == [witness['denominator'] * a for a in z]:
        raise AssertionError(
            "Exact obligation failed: got == [witness['denominator'] * a for a in z]"
        )
    if alpha is not None:
        val = got[0] * alpha + got[1]
        if not val != 0:
            raise AssertionError('Exact obligation failed: val != 0')
        actual_gain = Q(
            2 ** c.v2(val) * c.odd_part(math.gcd(*got)),
            sum((abs(v) * w for v, w in zip(l, weights))),
        )
        F = Q(c.evaluate({i: v for i, v in f.items() if i <= L}, L, p), p**L)
        ceiling = 4 * (alpha + F) ** 2
        if not actual_gain <= ceiling:
            raise AssertionError('Exact obligation failed: actual_gain <= ceiling')
        record['actual_integer_gain'] = str(actual_gain)
    return record


def probe():
    rows = []
    rows.append(case({1: 1, 2: 2, 3: 12}, 2, 3, 'seed193-prefix'))
    for family in ['tm', 'shallow']:
        f = c.word(1201, family)
        for L, M in [(6, 15), (10, 27), (20, 57)]:
            rows.append(case(f, L, M, family))
    for x0 in [1, 2, 6]:
        x = x0
        bits = []
        for _ in range(500):
            bits.append(x & 1)
            x = (3 * x + 1) // 2 if x & 1 else x // 2
        f, _ = c.series_from_parities(bits)
        rows.append(case(f, 6, 15, 'integer' + str(x0), alpha=x0 + 1))
    (OUT / 'constrained_gauge.json').write_text(json.dumps(rows, indent=2) + '\n')
    for r in rows:
        print({k: v for k, v in r.items() if k not in ['witness', 'basis']}, flush=True)
