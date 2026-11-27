"""Saturated variable-block kernels and the actual-source zero module."""

from fractions import Fraction as F
from math import gcd, lcm, log2

from flint import fmpz_mat

from .checks import require
from .words import depth_choices, evaluate, orbit_tape, prefix, valuation


def power(a, exponent):
    return F(a**exponent) if exponent >= 0 else F(1, a**(-exponent))


def source(name, count):
    a, b, n = 3, 1, None
    if name.startswith('depth23'):
        kind = 'random' if name.endswith('random') else 'tm'
        blocks = [[1] * (2 + bit) + [0] for bit in depth_choices(count, kind)]
        return a, b, n, blocks, 3, 2
    if name == 'signed5':
        a, b, n = 3, -1, 5
    elif name == 'quinary7':
        a, b, n = 5, 1, 7
    else:
        n = int(name.split('_')[1])
    tape, _ = orbit_tape(n, count, a, b)
    return a, b, n, [[bit] for bit in tape], 1, 1


def integer_kernel(rows):
    transpose = fmpz_mat(rows).transpose()
    transformed, transform = transpose.lll(transform=True)
    require(transformed == transform * transpose, 'exact integer kernel transform')
    require(abs(int(transform.det())) == 1, 'unimodular integer kernel transform')
    columns = transpose.nrows()
    basis = [[int(transform[i, j]) for j in range(columns)]
             for i in range(columns)
             if all(transformed[i, j] == 0 for j in range(len(rows)))]
    require(len(basis) == columns - transpose.rank(), 'saturated kernel dimension')
    before = fmpz_mat(basis)
    after, shortener = before.lll(transform=True)
    require(after == shortener * before and abs(int(shortener.det())) == 1,
            'unimodular kernel shortening')
    return after.tolist()


def check_case(name, r):
    a, b, n, blocks, ell0, o0 = source(name, 2 * r + 48)
    tape = [bit for block in blocks for bit in block]
    original_residue = prefix(tape, a, b)[-1][2]
    cs, carry_quotient = [], []
    t, odd, Atot, Btot = 0, 0, 1, 0
    for j, block in enumerate(blocks):
        Aj, Bj, _, _ = prefix(block, a, b)[-1]
        block_odd = sum(block)
        cs.append(F(Bj * (1 << (t - ell0 * j))) * power(a, o0 * j - odd - block_odd))
        Btot = Aj * Btot + Bj * (1 << t)
        Atot *= Aj
        t += len(block)
        odd += block_odd
        if n is not None:
            endpoint = F(Atot * n + Btot, 1 << t)
            require(endpoint.denominator == 1, 'one fixed actual source')
            carry_quotient.append(-power(a, o0 * j - odd)
                                  * (1 << (t - ell0 * (j + 1))) * endpoint)
    p, rows = 3 * r // 5, []
    for k in range(p + 1, r):
        row = [cs[k - j] for j in range(p + 1)]
        denominator = lcm(*(c.denominator for c in row))
        integers = [int(c * denominator) for c in row]
        content = gcd(*integers)
        rows.append([v // content for v in integers] if content else integers)
    basis = integer_kernel(rows)
    alpha, gs = F(1 << ell0, a**o0), []
    if n is not None:
        for k in range(r):
            g = ((a**o0) * gs[-1] - cs[k]) / (1 << ell0) if k else -(n + cs[0]) / (1 << ell0)
            gs.append(g)
            require(g == carry_quotient[k], 'quotient coefficient is actual carry')
            require(g.denominator % 2 == 1, 'actual carry quotient is binary integral')
    forms = []
    for row in basis:
        qs = list(map(int, row))
        ps = [sum((qs[j] * cs[k - j] for j in range(k + 1)), F(0)) for k in range(p + 1)]
        require(all(sum((qs[j] * cs[k - j] for j in range(p + 1)), F(0)) == 0
                    for k in range(p + 1, r)), 'weighted coefficient cancellation')
        qa, pa = evaluate(qs, alpha), evaluate(ps, alpha)
        if n is not None:
            hp = sum((qs[j] * gs[p - j] for j in range(p + 1)), F(0))
            require(hp == -F((a**o0)**p, (1 << ell0)**(p + 1)) * (n * qa + pa),
                    'source-zero module scalar identity')
            if n * qa + pa == 0:
                require(all(sum((qs[j] * gs[k - j] for j in range(p + 1)), F(0)) == 0
                            for k in range(p, r)), 'full source-zero vanishing interval')
        denominator = lcm(qa.denominator, pa.denominator)
        require(denominator % 2 == 1, 'clearing only odd denominators')
        aa, bb = int(qa * denominator), int(pa * denominator)
        content = gcd(aa, bb)
        if not content:
            forms.append({'zero_pair': True})
            continue
        A, B = aa // content, bb // content
        require(gcd(A, B) == 1, 'full scalar content removed')
        precision = ell0 * r - valuation(content)
        if precision >= 0:
            require((A * original_residue + B) % (1 << precision) == 0,
                    'same-source weighted divisibility')
        height = abs(A) + abs(B)
        zero_at_actual = None if n is None else A * n + B == 0
        if n is not None and not zero_at_actual and precision >= 0:
            require((1 << precision) <= max(1, abs(n)) * height,
                    'nonzero actual-source height constraint')
        forms.append({'zero_pair': False, 'precision': precision,
                      'height_bits': height.bit_length(), 'surplus': precision - log2(height),
                      'at_actual_source_zero': zero_at_actual, 'one_sign': A * B >= 0,
                      'Q_height_bits': sum(map(abs, qs)).bit_length(), 'A': str(A), 'B': str(B)})
    good = [row for row in forms if not row['zero_pair']]
    return {'name': name, 'map': a, 'offset': b, 'seed': n, 'r': r, 'p': p,
            'dimension': len(basis), 'ell0': ell0, 'o0': o0,
            'best_surplus': max((row['surplus'] for row in good), default=None),
            'best_nonzero_at_actual': max((row['surplus'] for row in good
                                          if row['at_actual_source_zero'] is False), default=None),
            'zero_at_actual': sum(row['at_actual_source_zero'] is True for row in good),
            'forms': forms}


def run():
    cases = set()
    for name in ('depth23_tm', 'depth23_random', 'actual_27', 'quinary7'):
        cases.update((name, r) for r in (32, 64, 96, 128))
    for name in ('actual_1', 'actual_3', 'actual_27', 'actual_21845', 'actual_1073741824',
                 'signed5', 'quinary7'):
        cases.update((name, r) for r in (16, 32, 64, 128))
    cases.add(('actual_27', 192))
    results = []
    for name, r in sorted(cases):
        row = check_case(name, r)
        if name.startswith('depth23'):
            good = [item for item in row['forms'] if not item['zero_pair']]
            best = max(good, key=lambda item: item['surplus'])
            require(best['one_sign'], 'best formal vector has one-sign coefficients')
        if name == 'actual_27' and r == 192:
            good = [item for item in row['forms'] if not item['zero_pair']]
            require(len(good) == 46 and all(item['at_actual_source_zero'] for item in good),
                    'complete source-27 control has only exact-zero displayed pairs')
        results.append(row)
    require(len(results) == 39, 'full variable-case domain')
    return results
