"""Check retained certificates against the original complete source arrays."""

import json

from gmpy2 import gcd, mpq

from . import counting, lattice
from .common import (
    AFFINE,
    ASSETS,
    GT,
    affine_at,
    divide,
    exact_profile,
    literal,
    need,
    numerators,
)


def sources():
    result = {
        'base K15601': json.loads(
            (GT / 'evidence/assets/near_critical_word.json').read_text()
        )
    }
    for item in json.loads((AFFINE / 'evidence/assets/minimum_germs.json').read_text()):
        result['germ ' + str(item['anchor'])] = item['word']
    return result


def long_counts():
    words = sources()
    expected = json.loads((ASSETS / 'fibre_counts.json').read_text())
    need(len(expected['sources']) == 3, 'three retained count subjects')
    for item in expected['sources']:
        need(
            item['cap'] == 16 and item['M'] == 2 and item['exact_zero'] == 0,
            'fixed selected odd-coset scope',
        )
        w = words[item['label']]
        need(len(w) == 15601 and sum(w) == 24727, 'complete long word domain')
        data = lattice.prepare(w, 16)
        _, _, _, lo, hi, _, chosen, basis, _, _ = data
        coset = counting.odd_coset(basis, chosen, 2)
        need(coset is not None, 'soluble selected odd coset')
        result = counting.count_coset(*coset, lo, hi, 2)
        need(result['count'] == item['count'], 'exact full odd-coset count')
        need(
            counting.full_fibres(basis, chosen, lo, hi, 2) == item['full_fibres'],
            'full near and zero counts',
        )
        need(
            counting.family_cost(w, data, result) == item['family_cost'],
            'finite cost of all canonical lifts',
        )
        need(
            result['representatives'],
            'nonzero count supplies an explicit representative',
        )
        for row in result['representatives']:
            need(
                sum(c * z[2] for c, z in zip(row[2:], chosen)) % 4 == 2,
                'representative excludes zero',
            )
            need(
                lattice.certificate(w, data, row, 2) is not None,
                'literal strict endpoint certificate',
            )
        print(item['label'] + ': exact near, zero and odd counts replayed.', flush=True)


def native_controls():
    total = cases = 0
    controls = [
        (3, -1, [1, 2]),
        (3, -1, [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, [1, 1, 5]),
        (5, 1, [1, 3, 3]),
        (3, 1, [2]),
    ]
    for p, c, w in controls:
        for repeat in (1, 2, 4):
            d, ns = numerators(w * repeat, p, c)
            need(
                all(n % d == 0 and n // d > 0 and n // d % 2 for n in ns),
                'one native ordinary cycle',
            )
            basis, chosen, lo, hi = counting.native_data(w * repeat, p, c)
            if p == 3 and c == -1 and len(w) == 7 and repeat == 1:
                values = [
                    sum(a * z[2] for a, z in zip(row[2:], chosen)) for row in basis
                ]
                g = gcd(*values)
                zero = lattice.add(
                    [int(values[1] // g) * x for x in basis[0]],
                    [int(-values[0] // g) * x for x in basis[1]],
                )
                area = abs(basis[0][0] * basis[1][1] - basis[1][0] * basis[0][1]) * (
                    hi - lo
                )
                need(
                    mpq(g, abs(d)) == 2 and abs(zero[0]) == mpq(1, 32),
                    'native evaluation and primitive zero spacing',
                )
                need(
                    area == mpq(11, 240)
                    and max(abs(x) for x in counting.endpoint(zero, lo, hi, 1))
                    == mpq(1, 80),
                    'native small-area counterexample',
                )
            for s, t in ((1, 0), (4, 2), (8, 4)):
                modulus = (1 << s) * p**t
                coset = counting.odd_coset(basis, chosen, modulus) if basis else None
                count = (
                    counting.count_coset(*coset, lo, hi, modulus)['count']
                    if coset
                    else 0
                )
                fibres = counting.full_fibres(basis, chosen, lo, hi, modulus)
                need(
                    count == 0 and fibres['strict'] == 0,
                    'ordinary band has only exact zeros',
                )
                total += fibres['zero']
                cases += 1
    expected = json.loads((ASSETS / 'fibre_counts.json').read_text())
    need(cases == expected['native_cases'] == 45, 'native case coverage')
    need(
        total == expected['native_zero_total'] == 28701018388472003,
        'native exact-zero count total',
    )


def block_data(w, ns, d):
    values = {('x', i): n for i, n in enumerate(ns)}
    blocks = {}
    for j in range(len(w)):
        if w[j - 1] == 1:
            continue
        k = 1
        while w[(j + k - 1) % len(w)] == 1:
            k += 1
        ell = w[(j + k - 1) % len(w)] - 1
        end = (j + k) % len(w)
        nq, rem = divmod(ns[j] + d, 1 << k)
        need(rem == 0 and nq % 2, 'actual maximal-block quotient')
        values[('q', j)] = nq
        blocks[j] = (k, ell, end)
        need(3**k * nq - (1 << ell) * ns[end] == d, 'block unit identity')
    return values, blocks


def flux_witnesses():
    words = sources()
    words.update(
        calibration122=[1, 2, 2],
        calibration113=[1, 1, 3],
        collision_leak=[1, 1, 1, 2, 3],
        one_block5=[1, 1, 1, 1, 4],
    )
    fixtures = json.loads((ASSETS / 'flux_witnesses.json').read_text())
    need(len(fixtures) == 8, 'retained weighted and block witnesses')
    for item in fixtures:
        label = item['label']
        w = words[label]
        d, ns = numerators(w)
        k = len(w)
        values, blocks = block_data(w, ns, d)
        cert = item['certificate']
        rows = dict(cert['row_coefficients'])
        need(sum(rows.values()) == 0, 'zero combination of actual unit rows')
        original, form = {}, {}
        for i, c in rows.items():
            if item['kind'] == 'weighted':
                literal.plus(original, ('x', i), -3 * c)
                literal.plus(original, ('x', (i + 1) % k), (1 << w[i]) * c)
                literal.plus(
                    form, ('x', (i + 2) % k), c * ((1 << w[i]) - (1 << w[(i + 1) % k]))
                )
            else:
                kk, ell, nxt = blocks[i]
                kk1, ell1, end = blocks[nxt]
                literal.plus(original, ('q', i), c * 3**kk)
                literal.plus(original, ('x', nxt), -c * (1 << ell))
                literal.plus(form, ('q', nxt), c * (3**kk - 3**kk1))
                literal.plus(form, ('x', end), -c * ((1 << ell) - (1 << ell1)))
        decode = (lambda key: ('x', key)) if item['kind'] == 'weighted' else tuple
        retained = {decode(key): c for key, c in cert['original_zero']}
        need(original == retained, 'retained original zero coefficients')
        need(
            sum(c * values[key] for key, c in original.items()) == 0,
            'original literal zero',
        )
        need(
            sum(original.values()) == cert['original_sum']
            and sum(original.values()) % 2 == 0,
            'original parity and sum',
        )
        need(
            sum(abs(c) for c in original.values()) == cert['original_mass'],
            'original coefficient mass',
        )
        s, t = cert['levels']
        modulus = (1 << s) * 3**t
        n = sum(c * values[key] for key, c in form.items())
        need(
            n % modulus == 0 and (n // modulus) % 2, 'full original odd numerator level'
        )
        odd = divide(w, divide(w, form, 2, s), 3, t)
        even = {key: -c for key, c in odd.items()}
        literal.literal_constant(w, even, 1)
        need(
            even == {decode(key): c for key, c in cert['vector']},
            'stored literal vector replay',
        )
        need(
            sum(even.values()) % 2 == 0
            and sum(c * values[key] for key, c in even.items()) == d - n // modulus,
            'even identity and parity',
        )
        need(0 < d - n // modulus < 2 * d, 'strict nonzero literal band')
        need(
            (
                sum(abs(c) for c in even.values()),
                max(abs(c) for c in even.values()),
                len(even),
            )
            == (cert['mass'], cert['height'], cert['support']),
            'literal mass height and support',
        )
        r = min(range(k), key=lambda j: ns[j])
        _, _, lo, hi, _, _ = exact_profile(w[r:] + w[:r], 0)
        aa = bb = mpq(0)
        for (kind, j), c in form.items():
            a, b = affine_at(w, r, j)
            if kind == 'q':
                power = 1 << blocks[j][0]
                a, b = a / power, (b + 1) / power
            aa, bb = aa + c * a, bb + c * b
        endpoint = max(abs(aa * lo + bb), abs(aa * hi + bb)) / modulus
        need(
            endpoint < 1
            and counting.ceilq(endpoint * 1000000)
            == cert['endpoint_millionth_ceiling'],
            'exact whole-interval bound',
        )
