"""Reconstruct retained source kernels without trusting lattice discovery output.

Every polynomial equation, entire evaluated gcd, exact valuation and actual
word prefix is recomputed. The supplied vectors need not form a full basis.
"""

import json
from itertools import combinations
from math import gcd
from pathlib import Path

from util.checks import require
from util.curvature import actual, cycle_controls, record
from util.source_tests import depth, v2, v3
from util.words import build_row, normalize

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def read(name):
    return json.loads((ASSETS / name).read_text())


def stretch(family, i):
    dn = depth(i + 1)
    if family == 'even_half':
        return [0] * max(1, dn // 2)
    if family == 'shallow_tm':
        return [0] + [((17 * i + j).bit_count() & 1) for j in range(dn - 2)] + [0]
    return [0]


def raw_terms(family):
    """Every even letter, with preceding odd and even counts from the exit."""
    odd = even = i = 0
    while True:
        for bit in stretch(family, i):
            if bit:
                odd += 1
            else:
                yield odd, even
                even += 1
        odd += depth(i + 1)
        i += 1


def sparse_terms(count):
    residual, position = -81, 0
    for i in range(count):
        step = depth(i + 1)
        odd = (residual - (1 << (step + 1))) % (1 << (step + 2))
        require(
            0 < odd < 1 << (step + 2) and odd % 2 == 1, 'positive odd control factor'
        )
        difference = residual - odd
        require(difference % (1 << (step + 1)) == 0, 'exact control division')
        nxt = 3**step * (difference // (1 << (step + 1)))
        require(nxt < 0 and nxt % 2 == 1, 'negative odd control remainder')
        yield {
            'index': i,
            'position': position,
            'depth': step,
            'odd_factor': odd,
            'coefficient': (1 << i) * odd,
            'residual': residual,
            'next_residual': nxt,
        }
        residual, position = nxt, position + step


def coefficients(family, limit):
    aa = [0] * (limit + 1)
    if family == 'negative_rational':
        residual = -81
        for i in range(limit + 1):
            aa[i] = residual % 2
            residual = 3 * (residual - aa[i]) // 2
        return aa
    if family == 'sparse_rational':
        for term in sparse_terms(limit + 1):
            k = term['position']
            if k > limit:
                break
            aa[k] = term['coefficient']
        return aa
    for odd, even in raw_terms(family):
        if odd > limit:
            break
        aa[odd] += 1 << even
    return aa


def source(family, bits, multiplier=3):
    if family in ('negative_rational', 'sparse_rational'):
        return 1
    modulus, total = 1 << bits, 0
    for odd, even in raw_terms(family):
        if odd + even >= bits:
            break
        total += (1 << (odd + even)) * pow(multiplier, -odd, modulus)
    return -total * pow(multiplier**4, -1, modulus) % modulus


def actual_prefix(family, bank, resets=32):
    xs, anchors = [16 * bank - 1], [0]
    for i in range(resets):
        dd, dn = depth(i), depth(i + 1)
        require(v2(xs[-1] + 1) == dd, 'prescribed exact depth at one source')
        for _ in range(dd):
            require(xs[-1] % 2 == 1, 'every selected odd letter')
            xs.append((3 * xs[-1] + 1) // 2)
        for bit in stretch(family, i):
            require(xs[-1] % 2 == bit, 'every complete shallow letter')
            xs.append((3 * xs[-1] + 1) // 2 if bit else xs[-1] // 2)
        require(v2(xs[-1] + 1) == dn, 'exact next depth')
        anchors.append(len(xs) - 1)
    depths, banks, edges, letters = build_row(xs, anchors)
    require(banks[0] == bank, 'unchanged original bank in all prefixes')
    normalized = []
    for k in (4, 8, 16, 32):
        nf = normalize(depths[: k + 1], banks[: k + 1], edges[:k], 2, letters)
        normalized.append(
            {
                'raw_resets': k,
                'absorbed_resets': nf['absorbed'],
                'surviving_blocks': len(nf['blocks']),
                'ternary_debt': sum(b['wr'] for b in nf['blocks']),
                'merge_events': sum(e[0] == 'merge' for e in nf['events']),
            }
        )
    return {
        'reset_depths': depths,
        'source_bank': bank,
        'complete_steps': len(xs) - 1,
        'normalized_prefixes': normalized,
        'raw_carries': [e['A'] for e in edges],
    }


def verify_vector(aa, n, m, vector, bank, multiplier=3, gap=1, slope=None):
    qq, pp = vector['Q'], vector['P']
    require(
        len(qq) == len(pp) == n + 1 and any(qq), 'complete nonzero polynomial arrays'
    )
    require(all(qq[j] == 0 for j in range(1, gap)), 'prescribed head gap if present')
    if slope is not None:
        num, den = slope
        rr = vector['R']
        require(
            qq == [r * (1 << (num * j // den)) for j, r in enumerate(rr)],
            'entire integer column scaling',
        )
        require(
            max(abs(r) for r in rr).bit_length() == vector['R_coeff_bits'],
            'unweighted integer-vector height',
        )
    for k in range(n + m + 1):
        convolution = sum(qq[j] * aa[k - j] for j in range(min(k, n) + 1))
        require(convolution == (pp[k] if k <= n else 0), 'unscaled full convolution')
    a = sum(x * 2**j * multiplier ** (n - j) for j, x in enumerate(pp))
    b = multiplier**4 * sum(x * 2**j * multiplier ** (n - j) for j, x in enumerate(qq))
    common = gcd(a, b)
    require(common > 0, 'nonzero evaluated pair')
    require(
        (a // common, b // common) == (vector['A'], vector['B']),
        'entire primitive content',
    )
    if 'full_evaluated_gcd' in vector:
        require(
            common == vector['full_evaluated_gcd'], 'all evaluated factors retained'
        )
    value = vector['A'] + vector['B'] * bank
    if vector['V'] is None:
        require(value == 0, 'exact zero distinguished from a precision cutoff')
    else:
        require(
            value != 0 and v2(value) == vector['V'],
            'exact valuation at specified integer',
        )
    h = (abs(vector['A']) + abs(vector['B'])).bit_length()
    require(h == vector['H'], 'full evaluated height')
    require(
        vector['margin'] == (vector['V'] - h if value else None), 'primitive margin'
    )
    require(
        max(abs(x) for x in qq).bit_length() == vector['Q_coeff_bits'],
        'coefficient height',
    )
    require(
        next(j for j, x in enumerate(qq) if x) == vector['initial_zero_coeffs'],
        'initial order',
    )
    if 'P_n_ternary_unit' in vector:
        require(
            vector['P_n_ternary_unit'] == (pp[-1] % 3 != 0),
            'leading ternary escape test',
        )
    return vector


def independent_margin(vectors):
    return max(
        (
            min(a['margin'], b['margin'])
            for a, b in combinations(vectors, 2)
            if a['margin'] is not None
            and b['margin'] is not None
            and a['A'] * b['B'] != a['B'] * b['A']
        ),
        default=None,
    )


def fixture_tests():
    results = []
    for path in sorted(ASSETS.glob('weighted_*.json')):
        obj = read(path.name)
        family, n, m, multiplier = (
            obj[k] for k in ('family', 'n', 'constraints', 'multiplier')
        )
        num, den = obj['slope']
        aa = coefficients(family, 2 * n + 1)
        reduced_bits = 0
        for k, divisor in zip(range(n + 1, n + m + 1), obj['row_divisors']):
            row = [aa[k - j] * (1 << (num * j // den)) for j in range(n + 1)]
            require(divisor == (gcd(*row) or 1), 'entire integer row gcd')
            reduced_bits = max(
                reduced_bits, max((x // divisor).bit_length() for x in row)
            )
        require(len(obj['row_divisors']) == m, 'one recorded divisor per row')
        bank = source(family, 4096, multiplier)
        for vector in obj['vectors']:
            verify_vector(aa, n, m, vector, bank, multiplier, slope=obj['slope'])
        best = max(obj['vectors'], key=lambda v: v['margin'])
        expected = {
            ('even_half', 64): (8, 172, 126, 46),
            ('even_half', 128): (11, 346, 237, 109),
            ('shallow_tm', 64): (14, 166, 115, 51),
            ('shallow_tm', 128): (18, 327, 226, 101),
        }
        if multiplier == 3:
            require(
                (reduced_bits, best['V'], best['H'], best['margin'])
                == expected[family, n],
                'weighted price first-test table',
            )
            require(
                all(
                    v['A'] and v['B'] and v3(v['A']) < v3(v['B'])
                    for v in obj['vectors']
                ),
                'each retained native pair passes ternary escape',
            )
            if n == 128:
                require(len(obj['vectors']) == 27, 'retained finite sample size')
                require(
                    sum(v['P'][-1] % 3 != 0 for v in obj['vectors'])
                    == {'even_half': 19, 'shallow_tm': 13}[family],
                    'leading escape counts',
                )
                require(
                    independent_margin(obj['vectors'])
                    == {'even_half': 107, 'shallow_tm': 101}[family],
                    'independent-pair finite price',
                )
        else:
            require(best['margin'] == 0, 'same weighted test at multiplier five')
        results.append((family, multiplier, n, len(obj['vectors'])))
    for name in (
        'kernel_tm_384.json',
        'kernel_tm_64.json',
        'kernel_negative_rational_192.json',
    ):
        obj = read(name)
        family, n, m = (obj[k] for k in ('family', 'n', 'constraints'))
        aa = coefficients(family, n + m)
        bank = source(family, 4096)
        for vector in obj['vectors']:
            verify_vector(aa, n, m, vector, bank, gap=obj['gap'])
        if n == 384:
            require(len(obj['vectors']) == 41, 'degree-384 finite sample')
            require(
                max(v['Q_coeff_bits'] for v in obj['vectors']) == 28,
                'degree-384 maximum coefficient height',
            )
            require(
                all(v['A'] and v['B'] and v3(v['A']) < v3(v['B']) for v in obj['vectors']),
                'degree-384 ternary escape of every retained pair',
            )
            require(
                max(v['margin'] for v in obj['vectors']) == 104,
                'degree-384 best retained margin',
            )
            require(
                independent_margin(obj['vectors']) == 103, 'degree-384 independent pair'
            )
        elif family == 'tm':
            vector = obj['vectors'][0]
            require(
                vector['Q'][0] == 0 and vector['margin'] == 20,
                'headless escaping example',
            )
            require(v3(vector['A']) < v3(vector['B']), 'headless ternary escape')
            order = vector['initial_zero_coeffs']
            a = sum(
                x * 2**j * 3 ** (n - order - j)
                for j, x in enumerate(vector['P'][order:])
            )
            b = 81 * sum(
                x * 2**j * 3 ** (n - order - j)
                for j, x in enumerate(vector['Q'][order:])
            )
            g = gcd(a, b)
            require(
                (a // g, b // g) == (vector['A'], vector['B']),
                'common initial power leaves primitive pair unchanged',
            )
        else:
            require(
                sum(v['V'] is None for v in obj['vectors']) == 21,
                'known rational exact-root rows',
            )
            require(
                max(v['margin'] for v in obj['vectors'] if v['V'] is not None) == -1,
                'known rational source survives every retained row',
            )
        results.append((family, 3, n, len(obj['vectors'])))
    return results


def rational_tests():
    results = []
    for n in (64, 128, 192):
        obj = read(f'sparse_control_{n}.json')
        terms = list(sparse_terms(len(obj['terms'])))
        require(terms == obj['terms'], 'exact sparse-control inputs')
        require(
            terms[0]['odd_factor'] == 47, 'control is not a literal initial even block'
        )
        last = terms[-1]
        bits = last['position'] + last['depth'] + len(terms)
        modulus = 1 << bits
        total = sum(
            (1 << t['position']) * t['coefficient'] * pow(3, -t['position'], modulus)
            for t in terms
        )
        require((total + 81) % modulus == 0, 'explicit dyadic control remainder')
        for t in terms:
            require(
                v2(t['coefficient']) == t['index'], 'same coefficient binary orders'
            )
        aa = coefficients('sparse_rational', n + obj['constraints'])
        for vector in obj['vectors']:
            verify_vector(aa, n, obj['constraints'], vector, 1, gap=obj['gap'])
        heads = [v for v in obj['vectors'] if v['Q'][0]]
        require(
            min(v['Q_coeff_bits'] for v in heads) == {64: 85, 128: 127, 192: 167}[n],
            'minimum head height within the retained sample only',
        )
        require(
            max(v['margin'] for v in obj['vectors'] if v['margin'] is not None)
            == {64: -56, 128: -66, 192: -85}[n],
            'finite sparse-control margins',
        )
        results.append(n)
    return results


def actual_source_tests():
    rows = read('kernel_sources.json')
    actual_cache = {}
    for row in rows:
        family, n, m = (row[k] for k in ('family', 'degree', 'constraints'))
        bank = source(family, 2048)
        require(bank > 0 and bank % 2 == 1, 'positive odd finite source')
        if family not in actual_cache:
            actual_cache[family] = actual_prefix(family, bank)
        require(
            actual_cache[family] == row['actual'],
            'complete actual-source record reconstructed',
        )
        aa = coefficients(family, n + m)
        v = verify_vector(
            aa,
            n,
            m,
            row['auxiliary'],
            bank,
            gap=row.get('gap', 1),
            slope=row.get('slope'),
        )
        require(
            v['A'] * v['B'] > 0 or abs(v['B']) > 1,
            'nonvanishing at every positive integer',
        )
        require(
            bank > 2 ** v['margin'], 'finite source respects the proved lower bound'
        )
    return len(rows)


def curvature_tests():
    obj = read('curvature.json')
    require(
        [record(h) for h in (9, 15, 21, 33)] == obj['rectangles'],
        'exact four-entry rectangles',
    )
    require(actual() == obj['actual'], 'complete 72-reset finite realizer')
    require(
        cycle_controls() == obj['cycle_controls'], 'both native rational-cycle roots'
    )
    return len(obj['rectangles'])
