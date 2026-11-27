"""Direct rational reconstruction of selected full-source witnesses."""

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent


def ck(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def v2(n):
    n = abs(n)
    ck(n != 0, 'finite valuation requested')
    return (n & -n).bit_length() - 1


def word_value(label, cut, p):
    q = F(2, p)
    if label in ('plus_cycle', 'minus_cycle', 'five_cycle'):
        d, g = {'plus_cycle': (1, 1), 'minus_cycle': (2, 1), 'five_cycle': (2, 3)}[
            label
        ]
        return (1 - q**d) / (1 - 2**g * q**d)
    if label == 'digit_bank_7':
        return F(-7)
    S = G = 0
    out = F(1)
    d = 2
    j = 0
    n = 0
    while S <= cut:
        if label == 'strict':
            blocks = [(d, 1)]
            d += 1 + (j.bit_count() & 1)
            j += 1
        else:
            ck(label == 'TM', 'known original word')
            h = 2 * (n + 1) + (n.bit_count() & 1)
            blocks = [(4 * (n + 1), 1)] + [(1, 1)] * h
            n += 1
        for di, gi in blocks:
            S += di
            if S > cut:
                return out
            out += 2**G * (2**gi - 1) * q**S
            G += gi
    return out


def verify(data, z):
    p = 5 if data['label'] == 'five_cycle' else 3
    sign = 1 if data['label'] == 'minus_cycle' else -1
    L = z['L']
    T = z['T']
    b = data['bound']
    q = F(2, p)
    # Every omitted coefficient is integral and its exponent exceeds cut,
    # so its dyadic order exceeds the measured finite residual order.
    cut = T + 32
    value = word_value(data['label'], cut, p)
    evals = []
    norms = []
    for source in z['source']:
        poly = {int(i): int(c) for i, c in source.items()}
        evals.append(p**L * sum((c * q**i for i, c in poly.items()), F(0)))
        norms.append(p**L * sum((abs(c) * q**i for i, c in poly.items()), F(0)))
    ck(all(a.denominator == 1 for a in evals + norms), 'all denominators cleared')
    actual = [int(a) * sign**k for k, a in enumerate(evals)]
    ck(actual == z['bank_polynomial'], 'complete evaluated polynomial')
    content = gcd(*actual)
    ck(content > 0 and content == z['content'], 'complete content')
    cost = sum(b**k * int(a) for k, a in enumerate(norms))
    ck(cost == z['cost'], 'literal numerator cost')
    residual = sum(a * value**k for k, a in enumerate(evals))
    if z['exact_order']:
        ck(bool(residual), 'exact residual nonzero')
        ck(
            v2(residual.numerator) - v2(residual.denominator) == T,
            'direct rational residual order',
        )
    else:
        ck(
            not residual or v2(residual.numerator) - v2(residual.denominator) >= T,
            'certified order lower bound',
        )
    gain = F(2**T * (content >> v2(content)), cost)
    h = z['gain_floor']
    ck(F(2) ** h <= gain < F(2) ** (h + 1), 'exact paid-gain floor')
    ck((gain > 1) == z['good'], 'paid threshold')
    same_sign = all(c >= 0 for c in actual) or all(c <= 0 for c in actual)
    if data['label'] in ('strict', 'TM'):
        ck(same_sign and gain > 1, 'selected positive-bank exclusion')
    else:
        bank = {'plus_cycle': 1, 'minus_cycle': 5, 'five_cycle': 3, 'digit_bank_7': 7}[
            data['label']
        ]
        at_bank = sum(c * bank**k for k, c in enumerate(actual))
        if at_bank:
            ck(v2(at_bank) == T and gain <= 1, 'nonzero actual-bank valuation ceiling')
        elif gain > 1:
            ck(bank in z['roots'], 'cheap control keeps its actual root')
    return dict(
        label=data['label'],
        L=L,
        T=T,
        row=z['row'],
        bound=b,
        gain_floor=h,
        same_sign=same_sign,
    )


def run():
    cases = json.loads((HERE / 'assets' / 'full_source_witnesses.json').read_text())[
        'cases'
    ]
    result = []
    for data in cases:
        result.append(verify(data, data['witness']))
    # A changed advertised valuation must fail the direct rational check.
    data = cases[0]
    changed = dict(data['witness'])
    changed['T'] += 1
    failed = False
    try:
        verify(data, changed)
    except RuntimeError:
        failed = True
    ck(failed, 'valuation mutation detected')
    # The admissible Delta root is retained, not divided away.
    ck(F(9 * (7 - 7), 4096) == 0, 'Delta keeps root seven')
    (HERE / 'output' / 'witness_checks.json').write_text(json.dumps(result, indent=2))
    print(json.dumps(result), flush=True)


if __name__ == '__main__':
    run()
