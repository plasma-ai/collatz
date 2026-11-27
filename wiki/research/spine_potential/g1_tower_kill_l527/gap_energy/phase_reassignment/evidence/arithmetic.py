"""Exact arithmetic and public-tree fixture access for paid phase evidence."""

import importlib.util
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
HERE = Path(__file__).resolve().parent / 'output'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def load(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


c = load(
    'phase_capacity_fixtures',
    'wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/'
    'evidence/completion/util/capacity.py',
)


def valuation(x, prime):
    x = abs(x)
    check(x > 0, 'nonzero valuation input')
    if prime == 2:
        return (x & -x).bit_length() - 1
    if x % prime:
        return 0
    exponent, power = 1, prime
    while x % (power * power) == 0:
        exponent *= 2
        power *= power
    x //= power
    result = exponent
    while exponent > 1:
        exponent //= 2
        power = prime**exponent
        if x % power == 0:
            x //= power
            result += exponent
    return result


def out(x, q=3):
    x = abs(x)
    check(x > 0, 'nonzero outside-part input')
    x >>= valuation(x, 2)
    return x // q ** valuation(x, q)


def lg(x):
    """Presentation only; no claimed inequality is decided by this function."""
    return math.log2(x)


def norm(xs, q=3):
    check(all(xs) and sum(xs) == 0, 'nonzero exact zero relation')
    common = math.gcd(*xs)
    primitive = [abs(x // common) for x in xs]
    height = max(primitive)
    product = math.prod(out(x, q) for x in primitive)
    return height, product, lg(height) - lg(product), common


def prefix(rows, n, q=3):
    check(0 < n <= len(rows), 'prefix length in fixture')
    source = rows[0]['B']
    N = O = 0
    descriptors = []
    previous = source
    for row in rows[:n]:
        check(row['B'] == previous, 'one bank chain, no restart')
        check(
            row['B'] & 1 and row['m'] & 1 and row['toll'] & 1, 'odd row banks and toll'
        )
        check(
            row['m'] << row['k'] == q ** row['o'] * row['B'] + row['toll'],
            'every complete affine row',
        )
        descriptors.append((N, O + row['o'], row['toll']))
        N += row['k']
        O += row['o'] + row['d']
        previous = q ** row['d'] * row['m']
    terms = [(q ** (O - a) * A) << t for t, a, A in descriptors]
    check(
        previous << N == q**O * source + sum(terms), 'complete original-source identity'
    )
    return source, previous, N, O, terms


def fixture(name):
    check(name in ('crt', 'deep'), 'named retained fixture')
    raw = c.base.control() if name == 'deep' else c.tolls.crt_orbit()
    orbit, anchors = raw[:2]
    for x, y in zip(orbit, orbit[1:]):
        check(
            x > 0 and y == ((3 * x + 1) // 2 if x & 1 else x // 2),
            'every retained fixture step is integral and positive',
        )
    rows = c.chain_rows(orbit, anchors)
    prefix(rows, len(rows))
    return rows


def chart_chain(word, mult, sign, y0):
    ys = [y0]
    for bit in word:
        y = ys[-1]
        numerator = mult * y if bit else y + sign
        check(numerator % 2 == 0, 'chart step is integral')
        ys.append(numerator // 2)
    return ys


def stretch_ledger(ys, word, anchors, mult, sign):
    rows = []
    for a, b in zip(anchors, anchors[1:]):
        d0, d1 = valuation(ys[a], 2), valuation(ys[b], 2)
        exit_time = a + d0
        source, mantissa = ys[exit_time], ys[b] >> d1
        odds = sum(word[exit_time:b])
        gap = b - exit_time
        clock = gap + d1
        toll = (mantissa << clock) - mult**odds * source
        check(sign * toll >= 1 << (gap - 1), 'signed complete last-even toll')
        rows.append(
            dict(
                B=source,
                m=mantissa,
                o=odds,
                k=clock,
                A=toll,
                toll=toll,
                d=d1,
                G=gap,
                depth=d0,
                anchor=a,
                e=exit_time,
                c=b,
            )
        )
    return rows


def subset_distinct_valuations(target, xs):
    check(
        len({valuation(x, 2) for x in xs}) == len(xs),
        'distinct dyadic valuations for forced-bit subset check',
    )
    remainder = target
    for x in sorted(xs, key=lambda x: valuation(x, 2)):
        v = valuation(x, 2)
        if remainder < 0 or remainder % (1 << v):
            return False
        if (remainder >> v) & 1:
            remainder -= x
    return remainder == 0
