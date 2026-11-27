"""Replay normal squares and the full cost of consecutive unit grouping.

Exact integers and fractions check retained polynomials, complete literal
sources, two captured controls and all twenty grouping optima. Runtime is
under one minute. No lattice reduction, price minimization for forms, or
asymptotic claim is part of this replay.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from fractions import Fraction as F
from functools import reduce
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.set_int_max_str_digits(0)
CHECKS = Checker(quiet=True)
RHO = F(2, 3)
spec = importlib.util.spec_from_file_location(
    'square_prefix', HERE.parent / 'prefix' / 'main.py'
)
PREFIX = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PREFIX)
PREFIX.CHECKS = CHECKS
require = PREFIX.require
conv = PREFIX.convolution
evaluate = PREFIX.evaluate


def norm(form: list[list[int]]) -> F:
    """Include every component in the weighted coefficient norm."""
    return sum(abs(value) * RHO**a for p in form for a, value in enumerate(p))


def value(form: list[list[int]], source: int | F, m: int) -> int | F:
    """Evaluate with the full normal ternary denominator cleared."""
    return sum(evaluate(p, m - 1) * (-source) ** j for j, p in enumerate(form))


def normal_contact(form: list[list[int]], c: list[int], m: int, extra: int = 0) -> None:
    """Check the entire degree box and required initial zero coefficients."""
    order = 2 * m - 2 + extra
    require(all(len(p) == m for p in form), 'complete coefficient degree box')
    require(all(p[-1] == 0 for p in form[1:]), 'nonconstant degree defect')
    require(any(any(p) for p in form), 'nonzero polynomial')
    powers = PREFIX.powers(c, order)
    result = [0] * order
    for p, series in zip(form, powers):
        result = [x + y for x, y in zip(result, conv(p, series, order))]
    require(not any(result), 'all required contact rows vanish')


def rational_digits(length: int) -> list[int]:
    """Generate the exact odd-denominator control at the stated precision."""
    y, c = F(-1, 5), []
    for i in range(length):
        digit = 3 if i == 0 else 0 if i == 1 else 1 if y.numerator % 2 else 2
        c.append(digit)
        y = 3 * (y - digit) / 2
        require(y.denominator == 5, 'rational control retains its odd denominator')
    require(
        (F(1, 5) + sum(x * RHO**i for i, x in enumerate(c))).numerator % 2**length == 0,
        'rational source at the entire retained precision',
    )
    return c


def square(record: dict, c: list[int], source: int | F) -> None:
    """Check a retained square, both norms and all source factors."""
    m, v, n = record['m'], record['removed_initial_order'], record['n']
    a = record['input']
    degree = record['input_degree']
    require(degree in (1, 2) and len(a) == degree + 1, 'input degree one or two')
    require(F(record['source']) == source, 'one unchanged source')
    require(n == 2 * m - 1 and record['N'] == 2 * n - 2, 'exact square normal order')
    require(v >= 0 and any(p[0] for p in a), 'complete common initial power removed')
    normal_contact(a, c, m, v)
    old = [[0] * v + p for p in a]
    normal_contact(old, c, m + v)
    require(
        value(old, source, m + v) == 2**v * value(a, source, m),
        'initial-power removal pays its full binary factor',
    )
    require(norm(old) == RHO**v * norm(a), 'initial-power removal pays its full norm')
    q = [[0] * n for _ in range(2 * degree + 1)]
    for i, p in enumerate(a):
        for j, r in enumerate(a):
            q[i + j] = [x + y for x, y in zip(q[i + j], conv(p, r, n))]
    require(q == record['output'], 'retained output is exactly the entire square')
    normal_contact(q, c, n)
    integer, squared = value(a, source, m), value(q, source, n)
    require(
        integer == F(record['input_integer'])
        and squared == F(record['square_integer']),
        'complete retained evaluations',
    )
    require(squared == integer**2, 'no extra source, ternary or multiplier factor')
    require(
        record['input_escapes'] == (integer != 0) and (squared > 0) == (integer != 0),
        'positive sign holds exactly when the input escapes',
    )
    denominator = F(source).denominator
    cleared = squared * denominator ** (2 * degree)
    require(
        F(cleared).denominator == 1 and int(cleared) % 2 ** (2 * n - 2) == 0,
        'entire source denominator and normal binary precision',
    )
    require(
        norm(a) == F(record['pair_norm']) and norm(q) == F(record['norm']),
        'full weighted input and output costs',
    )
    require(norm(q) <= norm(a) ** 2, 'weighted submultiplicative price')
    plain = sum(abs(x) for p in q for x in p)
    require(
        plain == int(record['unweighted_norm'])
        and plain <= sum(abs(x) for p in a for x in p) ** 2,
        'full unweighted submultiplicative price',
    )
    require(
        reduce(gcd, (x for p in q for x in p), 0) == int(record['output_content']),
        'complete primitive content is retained',
    )
    require(a[0][-1] % 3 == record['input_top_constant_mod3'], 'full top-head residue')
    if degree == 1:
        anchor = a[1][0]
        require(
            anchor != 0
            and [p[0] for p in q]
            == [c[0] ** 2 * anchor**2, -2 * c[0] * anchor**2, anchor**2],
            'nonzero even anchor without an initial-gap hypothesis',
        )
    if denominator == 1:
        require(
            integer % 2 ** (2 * m - 2 + v) == 0,
            'input binary precision after stripping',
        )
        require(
            integer == 0 or abs(integer) >= 2 ** (2 * m - 2 + v),
            'exact nonzero source floor',
        )
        if source % 3 == 0 and a[0][-1] % 3:
            require(integer % 3 != 0, 'top constant head certifies source escape')
    if record['family'] == 'unit' and n in (65, 85) and degree == 2:
        require(
            3**n * norm(q) < 2 ** (2 * n),
            'reported candidates beat the bare weighted allowance',
        )
        require(
            3**n * plain < 2 ** (2 * n),
            'reported candidates beat the bare unweighted allowance',
        )
        require(
            3 ** (n - 1) * max(1, source**4) * norm(q) >= 2 ** (2 * n - 2),
            'full source constant still prevents a finite contradiction',
        )


def captured(record: dict, c: list[int]) -> None:
    """Check the two short directions with zero source value."""
    m, source, a = record['m'], int(record['source']), record['input']
    require(source == 3 and len(a) == 3, 'nonliteral quadratic control')
    normal_contact(a, c, m)
    require(value(a, source, m) == 0, 'retained short direction is captured')
    require(norm(a) == F(record['norm']), 'recorded captured norm reproduced')
    bound = F(4, 5) if m == 24 else F(1, 20)
    require(norm(a) < bound, 'small captured weighted direction')


def seed_seven(length: int) -> tuple[list[int], int]:
    """Replay the original seed-seven control and its exit series."""
    x, odd, even, c = 26, 0, 0, [0] * length
    while odd < length:
        if x % 2:
            x = (3 * x + 1) // 2
            odd += 1
        else:
            c[odd] += 2**even
            even += 1
            x //= 2
    require(c[:3] == [1, 6, 56], 'complete seed-seven even clusters')
    require(
        (3 * (-27 - 1), 3 * (-27 - 1) - 12) == (-84, -96), 'exact cleared truncations'
    )
    require(
        -84 - (-96) == 12 and 8 * (-84) - 7 * (-96) == 0,
        'signed sums have no additive deficit',
    )
    word = list(map(int, '111010010001010'))
    mul, carry, x = [1], [0], 7
    for i, bit in enumerate(word):
        require(x % 2 == bit, 'complete native seed-seven parity word')
        x = (3 * x + 1) // 2 if bit else x // 2
        mul.append(mul[-1] * (3 if bit else 1))
        carry.append(3**bit * carry[-1] + bit * 2**i)
    banks = [
        (F(mul[t], 2 ** (t + d)), F(carry[t] + 2**t, 2 ** (t + d)))
        for t, d in zip((0, 4, 7, 11), (3, 1, 1, 1))
    ]
    delta = [
        sum(a * b * p[j] for a, b, p in zip((629, -963, 295, 195), (9, 1, 1, 1), banks))
        for j in (0, 1)
    ]
    require(delta == [F(9, 4096), F(-63, 4096)], 'native Delta retains root seven')
    require(
        3**3 < 2**5 and 5 > 2**2, 'native quadratic margin and multiplier-five failure'
    )
    return c, 27


def grouping(record: dict, source: dict) -> None:
    """Minimize the complete carry product over every consecutive partition."""
    ds = [source['initial_depth']] + [depth for _, depth in source['blocks']]
    require(all(even == 1 for even, _ in source['blocks']), 'unit resets throughout')
    m = (int(source['exit']) + 1) // 3 ** ds[0]
    require(
        record['depths'] == ds and int(record['source']) == m and gcd(m, 6) == 1,
        'the complete unchanged outside source',
    )
    k, carries = len(ds) - 1, {}
    for left in range(k):
        for right in range(left, k):
            total, binary = 0, 0
            for i in range(left, right + 1):
                total += 2**binary * 3 ** sum(ds[i + 1 : right + 1])
                binary += ds[i + 1] + 1
            require(
                gcd(total, 6) == 1,
                'every grouped carry has zero binary and ternary content',
            )
            require(
                total >= 3 ** sum(ds[left + 1 : right + 1]),
                'every internal depth is charged',
            )
            carries[left, right] = total
    table = {(0, 0): 1}
    for end in range(1, k + 1):
        for count in range(1, end + 1):
            table[end, count] = min(
                table[start, count - 1] * carries[start, end - 1]
                for start in range(end)
                if (start, count - 1) in table
            )
    clock = sum(d + 1 for d in ds[1:])
    endpoint = 3 ** sum(ds[:-1]) * m + carries[0, k - 1]
    require(
        clock == record['clock'] and endpoint == int(record['Y']),
        'complete clock and endpoint',
    )
    require(
        endpoint % 2**clock == 0 and (endpoint // 2**clock) % 2 == 1,
        'original-source endpoint divisibility',
    )
    require(len(record['partitions']) == k == 20, 'all twenty group counts')
    for count, rec in enumerate(record['partitions'], 1):
        blocks = rec['blocks']
        require(rec['groups'] == len(blocks) == count, 'exact grouping dimension')
        require(
            [i for left, right in blocks for i in range(left, right + 1)]
            == list(range(k)),
            'complete consecutive partition',
        )
        product = 1
        for left, right in blocks:
            product *= carries[left, right]
        require(
            product == int(rec['product']) == table[k, count],
            'exact minimum over every consecutive partition',
        )
        boundary = sum(ds[right + 1] for _, right in blocks)
        exponent = clock - k - boundary
        require(
            boundary == rec['boundary_depth_mass']
            and exponent == rec['bound_exponent'],
            'every boundary depth retained',
        )
        require(product >= 3**exponent, 'cumulative internal-depth product bound')
        largest = sum(sorted(ds[1:], reverse=True)[:count])
        require(
            boundary <= largest and product >= 3 ** (clock - k - largest),
            'uniform bound using the largest boundary depths',
        )
        require(
            2 ** (10 * clock) < m**10 * product**10 * endpoint,
            'full source and epsilon-one-tenth endpoint price makes every optimum negative',
        )


def main() -> int:
    """Replay every retained domain and propagate any failed obligation."""
    evidence_parser(__doc__, quick=False).parse_args()
    data = json.loads((HERE / 'assets' / 'forms.json').read_text())
    sources = json.loads(
        (HERE.parent / 'prefix' / 'assets' / 'witnesses.json').read_text()
    )['sources']
    families = PREFIX.families(sources, 270)
    families['rational_gapped'] = rational_digits(270), F(1, 5)
    families['seed_seven_exit26'] = seed_seven(270)
    expected = {
        (name, m)
        for name in ('unit', 'primitive', 'rational_gapped')
        for m in (8, 12, 16, 24, 32, 48, 64)
    }
    require(
        len(data['linear']) == 21
        and {(r['family'], r['m'] + r['removed_initial_order']) for r in data['linear']}
        == expected,
        'complete retained linear domain',
    )
    expected = {(name, m) for name in ('unit', 'primitive') for m in (16, 32, 48, 64)}
    expected.update({('nonliteral', 24), ('nonliteral', 48)})
    require(
        len(data['quadratic']) == 10
        and {
            (r['family'], r['m'] + r['removed_initial_order'])
            for r in data['quadratic']
        }
        == expected,
        'complete retained quadratic domain',
    )
    require(
        {r['family'] for r in data['controls']} == {'native_cycle', 'negative_cycle'},
        'both rational cycle controls',
    )
    for record in (
        data['linear'] + data['quadratic'] + data['controls'] + [data['seed_seven']]
    ):
        square(record, *families[record['family']])
    require(
        all(not r['input_escapes'] for r in data['controls']),
        'neither cycle is excluded',
    )
    require(
        {r['m'] for r in data['captured']} == {24, 48},
        'both retained captured directions',
    )
    for record in data['captured']:
        captured(record, families['nonliteral'][0])
    grouping(data['grouping'], sources['unit'])
    return CHECKS.finish()


if __name__ == '__main__':
    sys.exit(main())
