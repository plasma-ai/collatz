"""Exact finite block, relation and fully determined source tests."""

from fractions import Fraction
from itertools import product
from math import gcd
from flint import fmpz_mat
from util.checks import require


def v2(x):
    require(x, 'x')
    return (abs(x) & -abs(x)).bit_length() - 1


def v3(x):
    require(x, 'x')
    n = 0
    while x % 3 == 0:
        n += 1
        x //= 3
    return n


def depth(i, family='tm'):
    return 4 + i + (i.bit_count() & 1 if family == 'tm' else 0)


def source_residue(bits, family='tm'):
    mod = 1 << bits
    result, exponent, i = (0, 0, 0)
    while exponent + i < bits:
        result += (1 << exponent + i) * pow(3, -exponent, mod)
        i += 1
        exponent += depth(i, family)
    return result % mod


def theta_values(bits):
    mod = 1 << bits
    g1 = g2 = theta = 0
    k = 0
    while 2 * k * k + 12 * k < bits:
        a = 2 * k * k + 10 * k
        b = a + 2 * k
        t = (1 << a + 2 * k) * pow(3, -a, mod) % mod
        g1 += t
        theta += (-1 if k.bit_count() & 1 else 1) * t
        if b + 2 * k < bits:
            g2 += (1 << b + 2 * k) * pow(3, -b, mod)
        k += 1
    g1, g2, theta = (g1 % mod, g2 % mod, theta % mod)
    src = source_residue(bits)
    require(
        (1458 * src - 1215 * g1 - 256 * g2 - 243 * theta) % mod == 0,
        '(1458 * src - 1215 * g1 - 256 * g2 - 243 * theta) % mod == 0',
    )
    return (g1, g2, theta)


def gram_schmidt_norms(rows):
    orth, norms = ([], [])
    for row in rows:
        v = list(map(Fraction, row))
        for b, norm in zip(orth, norms):
            c = sum((Fraction(x) * y for x, y in zip(row, b))) / norm
            v = [x - c * y for x, y in zip(v, b)]
        orth.append(v)
        norms.append(sum((x * x for x in v)))
    return norms


def relation_test():
    results = []
    for bits in (128, 256, 512, 1024, 2048):
        vals = theta_values(bits)
        rows = [[1 << bits, 0, 0, 0]]
        for j, value in enumerate(vals):
            row = [-value, 0, 0, 0]
            row[j + 1] = 1
            rows.append(row)
        mat = fmpz_mat(rows)
        reduced = mat.lll()
        rr = [[int(reduced[i, j]) for j in range(4)] for i in range(4)]
        require(
            abs(int(reduced.det())) == 1 << bits, 'abs(int(reduced.det())) == 1 << bits'
        )
        require(
            all(
                (
                    (r[0] + sum((a * b for a, b in zip(r[1:], vals)))) % (1 << bits)
                    == 0
                    for r in rr
                )
            ),
            'all(((r[0] + sum((a * b for a, b in zip(r[1:], vals)))) % (1 << bits) == 0 for r in rr))',
        )
        norms = gram_schmidt_norms(rr)
        min_norm = min(norms)
        cert = 0
        while Fraction(4 << 2 * (cert + 1)) < min_norm:
            cert += 1
        require(
            Fraction(4 << 2 * cert) < min_norm, 'Fraction(4 << 2 * cert) < min_norm'
        )
        results.append(
            {
                'bits': bits,
                'no_nonzero_relation_with_all_abs_coeff_le_2pow': cert,
                'shortest_row_max_bits': min(
                    (max((abs(x) for x in r)).bit_length() for r in rr)
                ),
            }
        )
    return results


def block_test():
    count = 0
    exceptional = 0
    high_witness = None
    for length in range(1, 17):
        words = (
            [(0,)]
            if length == 1
            else ((0,) + mid + (0,) for mid in product((0, 1), repeat=length - 2))
        )
        for word in words:
            carry = sum(
                (
                    2**j * 3 ** sum(word[j + 1 :])
                    for j, bit in enumerate(word)
                    if bit == 0
                )
            )
            terms, j, eprev, odd_since, checkpoint = ([], 0, None, 0, [])
            pcarry = 0
            while j < length:
                if word[j] == 1:
                    pcarry *= 3
                    odd_since += 1
                    j += 1
                    continue
                start = j
                while j < length and word[j] == 0:
                    pcarry += 1 << j
                    j += 1
                r = j - start
                n = sum(word[j:])
                terms.extend([(-(2**start) * 3**n, start, n), (2**j * 3**n, j, n)])
                if eprev is not None:
                    f = v3(2**r - 1)
                    actual = v3(pcarry)
                    if eprev + odd_since != f:
                        require(
                            actual == min(eprev + odd_since, f),
                            'actual == min(eprev + odd_since, f)',
                        )
                    elif actual > f:
                        require(
                            r % (2 * 3 ** (odd_since - 1)) == 0,
                            'r % (2 * 3 ** (odd_since - 1)) == 0',
                        )
                        exceptional += 1
                    checkpoint.append((odd_since, r, f, actual))
                eprev, odd_since = (v3(pcarry), 0)
            require(
                sum((t[0] for t in terms)) == carry,
                'sum((t[0] for t in terms)) == carry',
            )
            phases = [t[1] for t in terms]
            require(len(set(phases)) == len(phases), 'len(set(phases)) == len(phases)')
            require(phases == sorted(phases), 'phases == sorted(phases)')
            require(
                max((abs(t[0]) for t in terms)) <= 2 * carry,
                'max((abs(t[0]) for t in terms)) <= 2 * carry',
            )
            require(min((t[2] for t in terms)) == 0, 'min((t[2] for t in terms)) == 0')
            count += 1
            if high_witness is None or v3(carry) > high_witness[0]:
                high_witness = (v3(carry), ''.join(map(str, word)), carry, checkpoint)
    return {
        'words': count,
        'last_block_nonvanishing_verified_by_distinct_binary_phases': True,
        'equal_valuation_cancellation_events': exceptional,
        'max_debt_witness': high_witness,
    }


def scalar_pade(n, family='tm'):
    deg = 2 * n + 2
    aa = [0] * (deg + 1)
    exponent = i = 0
    while exponent <= deg:
        aa[exponent] = 1 << i
        i += 1
        exponent += depth(i, family)
    matrix = fmpz_mat(
        [
            [aa[k - j] if k >= j else 0 for j in range(n + 1)]
            for k in range(n + 1, 2 * n + 1)
        ]
    )
    null, nullity = matrix.nullspace()
    require(nullity, 'nullity')
    records = []
    for col in range(nullity):
        qq = [int(null[j, col]) for j in range(n + 1)]
        if not any(qq):
            continue
        common = gcd(*qq)
        qq = [x // common for x in qq]
        pp = [sum((qq[j] * aa[k - j] for j in range(k + 1))) for k in range(n + 1)]
        require(
            all(
                (
                    sum((qq[j] * aa[k - j] for j in range(n + 1))) == 0
                    for k in range(n + 1, 2 * n + 1)
                )
            ),
            'all((sum((qq[j] * aa[k - j] for j in range(n + 1))) == 0 for k in range(n + 1, 2 * n + 1)))',
        )
        a = sum((pp[j] * 2**j * 3 ** (n - j) for j in range(n + 1)))
        b = sum((qq[j] * 2**j * 3 ** (n - j) for j in range(n + 1)))
        b *= 81
        common = gcd(a, b)
        if not common:
            records.append({'zero_evaluation': True})
            continue
        a //= common
        b //= common
        height = (abs(a) + abs(b)).bit_length()
        bits = 2 * height + 2 * n + 100
        mod = 1 << bits
        m = -source_residue(bits, family) * pow(81, -1, mod) % mod
        ev = (a + b * m) % mod
        require(ev != 0, 'exact nonzero residue at sufficient precision')
        contact = v2(ev)
        records.append(
            {
                'contact': contact,
                'height_bits': height,
                'margin': contact - height,
                'positive_at_every_positive_M': a * b > 0 or (a == 0 and b != 0),
                'coefficient_height_bits': max((abs(x) for x in qq)).bit_length(),
            }
        )
    best = max(
        (r for r in records if 'margin' in r), key=lambda r: r['margin'], default={}
    )
    return {
        'family': family,
        'pade_degree': n,
        'nullity': nullity,
        'best': best,
        'positive_count': sum(
            (r.get('positive_at_every_positive_M', False) for r in records)
        ),
    }
