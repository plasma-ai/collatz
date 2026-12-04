from .checks import require

"""Exact countercontrol to the proposed information-loss/necessary-debt bound.

Both rational 3x+1 cycles have denominator five. Equivalently they are
ordinary 3x+5 cycles. They are explicitly not ordinary 3x+1 sources.
"""
from fractions import Fraction as F
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent


def cycle(ys):
    word = []
    peak = 0
    for u, v in zip(ys, ys[1:] + ys[:1]):
        prod = 3 * u + 5
        e = (prod & -prod).bit_length() - 1
        require(prod // 2**e == v, 'required: prod // 2 ** e == v')
        word.append(e)
        peak = max(peak, prod)
    return (word, F(peak, 5))


def run():
    xs = [
        187,
        283,
        427,
        643,
        967,
        1453,
        1091,
        1639,
        2461,
        1847,
        2773,
        2081,
        781,
        587,
        883,
        1327,
        1993,
    ]
    ys = [23, 37, 29]
    sw, sm = cycle(xs)
    tw, tm = cycle(ys)
    require(
        (len(sw), sum(sw), len(tw), sum(tw)) == (17, 27, 3, 5),
        'required: (len(sw), sum(sw), len(tw), sum(tw)) == (17, 27, 3, 5)',
    )
    require(
        tm < sm and F(5, 3) - F(27, 17) == F(4, 51),
        'required: tm < sm and F(5, 3) - F(27, 17) == F(4, 51)',
    )
    x, y = (F(xs[0], 5), F(ys[0], 5))
    require(y == 4 * x - 145, 'required: y == 4 * x - 145')
    samples = []
    for k in (1, 2, 3, 10):
        alpha = F(4, 16**k)
        b = y - alpha * x
        require(
            b.denominator & b.denominator - 1 == 0,
            'required: b.denominator & b.denominator - 1 == 0',
        )
        require(alpha * x + b == y, 'required: alpha * x + b == y')
        samples.append(
            dict(
                source_returns=3 * k,
                target_returns=17 * k,
                debt=4 * k,
                slope=str(alpha),
                offset=str(b),
                source_term=str(alpha * x),
            )
        )
    for z in (10, 759037952, 10**30 + 10):
        K = z.bit_length() + 2
        y = 7
        b = F(y) - F(z, 2**K)
        ceilb = -(-b.numerator // b.denominator)
        require(z == 2**K * (ceilb - b), 'required: z == 2 ** K * (ceilb - b)')
    out = dict(
        source_labels=xs,
        target_labels=ys,
        source_word=sw,
        target_word=tw,
        source_max=str(sm),
        target_max=str(tm),
        asymptotic_debt_rate='4/51',
        synchronized_samples=samples,
        offset_recovers_integer_source=True,
    )
    print('same rational denominator five; strict nonterminal descent; debt rate 4/51')
    for r in samples:
        print(r)
