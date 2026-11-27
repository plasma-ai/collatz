"""Exact container certificates and control zero balls, without LLL."""

from __future__ import annotations

import itertools
from fractions import Fraction as F

import flint

from .checks import require
from .quadratic import CS, Q, comb, conductor, heads, primitive_pair, read, thue
from .refinements import control, kernel, matrix, pair, valuation, weights
from .separation import twist


def ceil_log2(x):
    x = F(x)
    require(x > 0, 'positive logarithm argument')
    k = x.numerator.bit_length() - x.denominator.bit_length()
    return k + int(x > F(2) ** k)


def source_data(bits, length, kind):
    """Reconstruct each retained source at its one fixed original."""
    if kind == 'true':
        h, partial = heads(bits, length)
        return None, h, partial
    if kind == 'profile':
        return control(bits, length)
    if kind in ('smalltwist', 'bigtwist'):
        original, h, partial, _ = twist(bits, length, kind == 'bigtwist')
        return original, h, partial
    require(kind == 'pf', 'specified source construction')
    cumulative = list(itertools.accumulate(bits))
    original = 1895 if bits[0] == 0 else 8039
    tail = -F(27 * original + 35) / CS
    partial = [F(0)]
    h = []
    for k in range(length):
        a = 10 * comb(k) + 38 * k + cumulative[k]
        b = 8 * comb(k) + 30 * k + cumulative[k] + 15
        delta = 10 * k + 38 + bits[k + 1]
        x = tail * 3**b / 2**a
        modulus = 1 << delta
        residue = x.numerator * pow(x.denominator, -1, modulus) % modulus
        start = (1 << (10 * k + 60)) >> delta
        candidates = [residue + s * modulus for s in range(start, start + 6)]
        numerator = next(
            (v for v in candidates if v % 3 and valuation(x - v, 2) == delta), None
        )
        require(numerator is not None, 'PF control numerator exists')
        deposit = F(2**a * numerator, 3**b)
        require(valuation(tail, 2) == a, 'fixed PF control tail')
        h.append(deposit / Q ** comb(k))
        partial.append(partial[-1] + deposit)
        tail -= deposit
        require(valuation(tail, 2) == a + delta, 'next PF control tail')
    return original, h, partial


def gram_lower(basis, ww):
    """Return a rational lower bound for the squared actual infinity norm."""
    exps = [ceil_log2(w) for w in ww]
    rounded = flint.fmpz_mat([[x << e for x, e in zip(v, exps)] for v in basis])
    gram = rounded * rounded.transpose()
    pivots = []
    lower = [[flint.fmpq(0) for _ in basis] for _ in basis]
    for i in range(len(basis)):
        for j in range(i):
            lower[i][j] = (
                flint.fmpq(gram[i, j])
                - sum(lower[i][k] * lower[j][k] * pivots[k] for k in range(j))
            ) / pivots[j]
        value = flint.fmpq(gram[i, i]) - sum(
            lower[i][k] ** 2 * pivots[k] for k in range(i)
        )
        require(value > 0, 'positive exact Gram pivot')
        pivots.append(value)
    value = min(pivots)
    return F(int(value.p), int(value.q)) / (4 * len(ww))


def check_case(data):
    n, bits, kind = data['n'], data['eps'], data['src']
    d, start = (5 * n + 2) // 3, 12 * n // 5
    length = start + n + d + 8
    require(
        len(bits) == length + 2 and all(x in (0, 1) for x in bits),
        'retained prefix coverage',
    )
    if data['kind'] == 'thue':
        require(bits == thue(len(bits)), 'literal Thue prefix')
    elif data['kind'] in ('zero', 'one'):
        require(
            bits == [int(data['kind'] == 'one')] * len(bits), 'literal constant prefix'
        )
    original, h, partial = source_data(bits, length, kind)
    vec = list(map(int, data['vector']))
    basis = [list(map(int, row)) for row in data['container_basis']]
    ww = weights(d + 1, start)
    mat = matrix(h, n, d, start)
    require(len(vec) == d + 1 and any(vec), 'nonzero ambient witness')
    require(
        len(basis) == d + 1 - n and all(len(v) == d + 1 for v in basis),
        'container basis domain',
    )
    for v in [vec] + basis:
        require(
            all(sum(x * y for x, y in zip(v, row)) == 0 for row in mat),
            'all complete kernel rows',
        )
    nu, _, d3 = conductor(dict(n=n, d=d, J=start, bits=bits))
    gamma = kernel(mat)
    full = abs(int(flint.fmpz_mat([v[n:] for v in gamma]).det()))
    sub = abs(int(flint.fmpz_mat([v[n:] for v in basis]).det()))
    require(full > 0 and sub == full * 3 ** (d3 + 3), 'complete container index')

    def y(v):
        u, head, _ = pair(v, partial, start)
        return 35 * u + CS * head

    require(
        min(valuation(y(v), 3) for v in gamma) == -d3, 'surjective ternary character'
    )
    require(
        all(valuation(y(v), 3) >= 3 for v in basis),
        'every basis vector is in the container',
    )
    u, v, _ = pair(vec, partial, start)
    a, b, den, content = primitive_pair(u, v)
    require([str(a), str(b)] == data['source_pair'], 'entire primitive original pair')
    require(
        (str(den), str(content)) == (data['denominator'], data['content']),
        'full clearing and content',
    )
    norm = max(abs(x * w) for x, w in zip(vec, ww))
    bound = gram_lower(basis, ww)
    kval = nu + 11 + valuation(den, 2) - valuation(content, 2)
    height = max(abs(a), abs(b)).bit_length()
    zero_ball = False
    if kind == 'true':
        require(bound > norm**2, 'strict shortest-vector separation')
        require(valuation(y(vec), 3) < 3, 'retained ambient witness escapes')
        require(
            valuation(a, 3) > 0 and valuation(b, 3) == 0, 'primitive integer-root guard'
        )
        require(kval > height, 'positive full original exclusion range')
    elif a * original + b == 0:
        constant = sum(
            abs(27 * original + 35 + CS * partial[start + j]) for j in range(d + 1)
        )
        zero_ball = 3**d3 * constant * norm < F(2) ** (nu + 11)
        if n == 12:
            require(zero_ball, 'all shortest vectors are controlled zero forms')
    else:
        require(
            abs(a * original + b) >= F(2) ** kval,
            'integer control pays its whole price',
        )
    return dict(
        n=n,
        kind=data['kind'],
        source=kind,
        K=kval,
        height=height,
        margin=kval - height,
        S3=(kind == 'true'),
        zero_ball=zero_ball,
    )


def replay():
    manifest = read('ternary_manifest.json')
    expected = {
        (n, 'thue', src) for n in [6, 8, 10, 12] for src in ['true', 'smalltwist']
    }
    expected |= {
        (n, kind, 'true')
        for n in [14, 16]
        for kind in ['zero', 'one', 'thue', 'seeded1', 'seeded2', 'seeded3']
    }
    expected |= {(12, 'thue', src) for src in ['profile', 'pf', 'bigtwist']}
    rows = [read(path) for path in manifest]
    require(
        len(rows) == 23 and {(r['n'], r['kind'], r['src']) for r in rows} == expected,
        'complete ternary input grid',
    )
    results = [check_case(row) for row in rows]
    require(sum(r['S3'] for r in results) == 16, 'sixteen exact escape certificates')
    require(
        sum(r['zero_ball'] for r in results if r['n'] == 12) == 4,
        'four exact controlled failures',
    )
    data = next(
        r for r in rows if (r['n'], r['kind'], r['src']) == (12, 'thue', 'true')
    )
    _, h, _ = source_data(data['eps'], 68, 'true')
    ww = weights(21, 28)
    b = min(
        [list(map(int, row)) for row in data['container_basis']],
        key=lambda v: max(abs(x * w) for x, w in zip(v, ww)),
    )
    vals = []
    for shift in range(1, 5):
        value = sum(
            ww[j] * b[j] * Q ** comb(28 + j - shift) * h[28 + j - shift]
            for j in range(21)
        )
        require(
            value != 0, 'container membership does not imply backward-row vanishing'
        )
        vals.append(valuation(value, 3))
    require(vals == [-3508, -3508, -3222, -2954], 'exact backward counterexample')
    return dict(cases=results, backward_valuations=vals)
