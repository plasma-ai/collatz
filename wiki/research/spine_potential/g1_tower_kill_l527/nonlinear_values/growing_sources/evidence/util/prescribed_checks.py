"""Standalone exact checker: standard library only; no search/LP/LLL imports."""

import copy
import json
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent


def ck(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def v2(n):
    ck(bool(n), 'nonzero valuation input')
    n = abs(n)
    return (n & -n).bit_length() - 1


def floorlog(q):
    h = q.numerator.bit_length() - q.denominator.bit_length()
    if (
        (q.numerator < (q.denominator << h))
        if h >= 0
        else ((q.numerator << (-h)) < q.denominator)
    ):
        h -= 1
    return h


def coefficients(label, N):
    if label == 'digit_bank_7':
        z = []
        a = -7
        for _ in range(N + 1):
            c = a % 2
            z.append(c)
            a = 3 * (a - c) // 2
        return z
    z = [0] * (N + 1)
    z[0] = 1
    S = G = 0
    if label in ('plus_cycle', 'minus_cycle', 'five_cycle'):
        d, g = {'plus_cycle': (1, 1), 'minus_cycle': (2, 1), 'five_cycle': (2, 3)}[
            label
        ]
        while S + d <= N:
            S += d
            z[S] = 2**G * (2**g - 1)
            G += g
        return z
    if label in ('critical_floor', 'critical_ceil'):
        d = 4
        while S + d <= N:
            g = (3**d).bit_length() - 1 - d + (label == 'critical_ceil')
            S += d
            z[S] = 2**G * (2**g - 1)
            G += g
            d += 1
        return z
    if label == 'strict':
        d = 2
        j = 0
        while S + d <= N:
            S += d
            z[S] = 2**G
            G += 1
            d += 1 + (j.bit_count() % 2)
            j += 1
        return z
    ck(label == 'TM', 'known original word')
    n = 0
    while S <= N:
        for d in [4 * (n + 1)] + [1] * (2 * (n + 1) + (n.bit_count() % 2)):
            S += d
            if S > N:
                break
            z[S] = 2**G
            G += 1
        n += 1
    return z


def convolve(a, b, N):
    out = [0] * (N + 1)
    for i, u in enumerate(a):
        if u:
            for j, v in enumerate(b[: N + 1 - i]):
                if v:
                    out[i + j] += u * v
    return out


def polyval(a, x):
    y = 0
    for c in reversed(a):
        y = y * x + c
    return y


def verify(w):
    p, L, D, b = w['p'], w['L'], w['D'], w['b']
    q = Q(2, p)
    source = w['source']
    sign = w['sign']
    ck(
        len(source) == D + 1 and all(len(a) == L + 1 for a in source),
        'full literal source dimensions',
    )
    image = [
        sign**k * sum(a * 2**i * p ** (L - i) for i, a in enumerate(poly))
        for k, poly in enumerate(source)
    ]
    ck(image == w['bank_polynomial'], 'exact original-bank image')
    g = gcd(*image)
    ck(g > 0 and g == w['content'], 'entire image coefficient content')
    cost = sum(
        b**k * sum(abs(a) * 2**i * p ** (L - i) for i, a in enumerate(poly))
        for k, poly in enumerate(source)
    )
    ck(cost == w['cost'], 'full literal source cost')
    cutoff = max(w['formal_order'], L + 1)
    fs = coefficients(w['label'], cutoff)
    powers = [[1] + [0] * cutoff]
    for _ in range(D):
        powers.append(convolve(powers[-1], fs, cutoff))
    for n in range(w['formal_order']):
        ck(
            sum(
                a * powers[k][n - i]
                for k, poly in enumerate(source)
                for i, a in enumerate(poly)
                if i <= n
            )
            == 0,
            'all formal contact coefficients',
        )
    controls = {'plus_cycle': 1, 'minus_cycle': 5, 'five_cycle': 3, 'digit_bank_7': 7}
    control = controls.get(w['label'])
    if control:
        residual = Q(polyval(image, control))
    else:
        # Omitted terms have dyadic valuation above the proposed order.
        # Integer coefficients and polynomial evaluation preserve that bound.
        tailcut = w['T'] + 2
        ft = coefficients(w['label'], tailcut)
        fq = polyval(ft, q)
        raw = [sign**k * c for k, c in enumerate(image)]
        residual = polyval(raw, fq)
    if w['exact_order']:
        ck(residual != 0, 'nonzero residual with claimed exact order')
        ck(
            v2(residual.numerator) - v2(residual.denominator) == w['T'],
            'exact dyadic order by rational evaluation',
        )
    else:
        ck(
            not residual or v2(residual.numerator) - v2(residual.denominator) >= w['T'],
            'certified lower order only',
        )
    gain = Q((1 << w['T']) * (g >> v2(g)), cost)
    ck(
        floorlog(gain) == w['gain_floor'] and (gain > 1) == w['good'],
        'primitive paid gain',
    )
    roots = [z for z in range(1, b + 1) if polyval(image, z) == 0]
    kind = w['guard_kind']
    if kind == 'lowjet':
        J = w['J']
        c = source[1][0]
        ck(c and J > 0, 'nonzero prescribed constant')
        ck(
            all(
                source[k][j] == 0
                for k in range(1, D + 1)
                for j in range(J)
                if (k, j) != (1, 0)
            ),
            'prescribed low jet',
        )
        F = polyval(fs[: L + 1], q)
        E = sum(
            abs(source[k][j]) * q**j * (b**k + polyval(powers[k][: L - j + 1], q))
            for k in range(1, D + 1)
            for j in range(J, L + 1)
        )
        ratio = E / (abs(c) * (1 + F))
        ck(
            [ratio.numerator, ratio.denominator] == w['correction_ratio'],
            'exact finite sign bound',
        )
        ck(sign == -1 and ratio < 1 and not roots, 'proved interval sign guard')
    elif kind == 'coefficient_sign':
        ck(
            (all(c >= 0 for c in image) or all(c <= 0 for c in image)) and not roots,
            'whole-positive-axis coefficient sign',
        )
    elif kind == 'finite_roots':
        ck(not roots, 'exact finite positive-root exclusion')
    if control:
        value = polyval(image, control)
        ck(
            not (gain > 1) or not value,
            'every paid control keeps its actual integer root',
        )
        if value:
            ck(v2(value) == w['T'] and gain <= 1, 'nonzero integer control ceiling')
    elif gain > 1:
        ck(not roots, 'finite original-bank exclusion')
    return dict(
        name=w['name'],
        L=L,
        D=D,
        T=w['T'],
        exact_order=w['exact_order'],
        gain_floor=w['gain_floor'],
        roots=roots,
    )


def main():
    witnesses = json.loads((HERE / 'assets' / 'prescribed_witnesses.json').read_text())
    checked = [verify(w) for w in witnesses]
    bad = copy.deepcopy(
        next(w for w in witnesses if w['exact_order'] and w['label'] == 'strict')
    )
    bad['T'] += 1
    try:
        verify(bad)
    except ArithmeticError:
        mutation_rejected = True
    else:
        raise ArithmeticError('order mutation was not rejected')
    ck(
        20**20 < 2**6 * 19**19,
        'exact entropy bound used in the critical-height theorem',
    )
    for n in [1, 3, 5, 7, 9, 16]:
        delta = Q(9 * (n - 7), 4096)
        ck((delta == 0) == (n == 7), 'admissible Delta root seven retained')
        if delta:
            ck(
                2 ** v2(9 * (n - 7)) <= abs(9 * (n - 7)),
                'Delta integer valuation ceiling',
            )
    result = dict(
        checked=checked,
        order_mutation_rejected=mutation_rejected,
        entropy_bound=True,
        delta_root=7,
    )
    (HERE / 'output' / 'press_witness_checks.json').write_text(
        json.dumps(result, indent=1)
    )
    print(json.dumps(result))


if __name__ == '__main__':
    main()
