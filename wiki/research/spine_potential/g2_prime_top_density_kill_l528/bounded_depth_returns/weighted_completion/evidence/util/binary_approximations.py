"""Exact finite tests for the rational-power bridge and filter lower bound."""

from util.common import need
from fractions import Fraction as F
from itertools import product
from math import log
from util.binary_successors import minimum

P, Q, D = (243, 128, 115)
rho = F(Q, P)
lam = F(P, Q)


def frac(x):
    return [x.numerator, x.denominator]


def filter_radius(coeff):
    weights = []
    tail = F(0)
    for h in coeff:
        weights.append((1 - rho) * tail - h)
        tail = rho * tail + h
    need(sum(weights) + tail == 0, 'sum(weights) + tail == 0')
    return (sum((abs(w) for w in weights)) + abs(tail)) / (2 * P)


def run():
    out = {}
    filters = 0
    best = None
    minimizers = []
    for coeff in product((-1, 0, 1), repeat=6):
        if not any(coeff):
            continue
        radius = filter_radius(coeff)
        need(radius >= F(1, P), 'radius >= F(1, P)')
        filters += 1
        if best is None or radius < best:
            best = radius
            minimizers = [coeff]
        elif radius == best:
            minimizers.append(coeff)
    out['filters'] = dict(
        count=filters,
        minimum=frac(best),
        minimizers=minimizers,
        source_annihilator=frac(filter_radius((P, -Q))),
        second_difference=frac(filter_radius((P, -P - Q, Q))),
    )
    bridges = []
    repeat_checks = 0
    for n in range(1, 7):
        row = minimum(n, [107])[0]
        source = row['source']
        word = row['past'] + row['future']
        e = F(Q, P + Q)
        for s in reversed(word):
            e = (1 - rho) * int(s) + rho * e
        alpha = (source - e) / Q
        y = source
        ys = []
        for t, schar in enumerate(word):
            s = int(schar)
            ys.append(y)
            a, rem = divmod(y - s, Q)
            need(rem == 0, 'rem == 0')
            error = a - alpha * lam**t
            need(
                abs(error) < F(1, P) and error != 0,
                'abs(error) < F(1, P) and error != 0',
            )
            recovered_s = int(error < 0)
            need(
                recovered_s == s and Q * a + recovered_s == y,
                'recovered_s == s and Q * a + recovered_s == y',
            )
            y = (P * y - D * s) // Q
        ys.append(y)
        first_escape = None
        for t in range(len(word) + 100):
            value = alpha * lam**t
            nearest = (2 * value.numerator + value.denominator) // (
                2 * value.denominator
            )
            error = F(nearest) - value
            if abs(error) > F(1, P):
                first_escape = t
                break
        need(
            first_escape is not None and first_escape >= len(word),
            'first_escape is not None and first_escape >= len(word)',
        )
        for m in range(1, len(word)):
            for i in range(len(word) - m + 1):
                for j in range(i + 1, len(word) - m + 1):
                    if word[i : i + m] != word[j : j + m]:
                        continue
                    delta = ys[j] - ys[i]
                    need(
                        delta > 0 and delta % Q**m == 0,
                        'delta > 0 and delta % Q ** m == 0',
                    )
                    need(
                        ys[j + m] - ys[i + m] == lam**m * delta,
                        'ys[j + m] - ys[i + m] == lam ** m * delta',
                    )
                    need(
                        Q**m <= delta < source * lam**j,
                        'Q ** m <= delta < source * lam ** j',
                    )
                    repeat_checks += 1
        bridges.append(
            dict(
                n=n,
                source=source,
                word=word,
                alpha=frac(alpha),
                first_approximation_escape=first_escape,
            )
        )
    out['finite_bridge'] = bridges
    out['repetition_checks'] = repeat_checks
    out['complexity_slope'] = log(Q) / log(P / Q)
    return out
