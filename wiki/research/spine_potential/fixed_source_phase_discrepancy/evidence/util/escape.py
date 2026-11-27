"""Exact finite rank, geometric CDF, factorial controls and carry-height checks. The analytic argument proves the infinite consumer; no large geometric array is used."""

from .checks import need
from fractions import Fraction as F
import json
import math


def run():

    def orbit(m, H, a=3, c=1):
        x, p, o, so = (m, 1, 0, 0)
        rows = []
        for u in range(H):
            if p < 2**u:
                break
            rows.append((x, F(p, 2**u), o))
            so += o
            if x & 1:
                x = (a * x + c) // 2
                p *= a
                o += 1
            else:
                x //= 2
        return rows

    out = {}
    need(60**40 < 2 * 59**40, '60 ** 40 < 2 * 59 ** 40')
    out['carry_constant_certificate'] = '60^40 < 2*59^40'
    checks = 0
    for m, H in [(27, 22), (31, 22), (27, 55), (31, 55), (703, 81), (63728127, 376)]:
        rows = orbit(m, H)
        need(len(rows) == H, 'len(rows) == H')
        need(
            len(set((x for x, _, _ in rows))) == H,
            'len(set((x for x, _, _ in rows))) == H',
        )
        gamma = max((F(x + 1) / lam for x, lam, o in rows))
        for k, lam in enumerate(sorted((lam for x, lam, o in rows)), 1):
            need(
                F(k**40) <= 8**40 * (gamma * lam) ** 39,
                'F(k ** 40) <= 8 ** 40 * (gamma * lam) ** 39',
            )
            checks += 1
    out['strengthened_rank_checks'] = checks
    need(checks == 611, 'declared finite rank domain')
    cdf_checks = 0
    for z in [F(1, 2), F(31, 32), F(999, 1000), 1 - F(1, 10**12)]:
        for k in [0, 1, 2, 10, 100, 1000]:
            need(1 - z**k <= (1 - z) * k, '1 - z ** k <= (1 - z) * k')
            cdf_checks += 1
    out['geometric_cdf_checks'] = cdf_checks
    need(cdf_checks == 24, 'fixed geometric CDF grid')
    controls = []
    for a, c, m in [(3, -1, 5), (5, 1, 7)]:
        rows = orbit(m, 2000, a, c)
        so = 0
        for h, (x, lam, o) in enumerate(rows, 1):
            so += o
            tri = h * (h - 1) // 2
            if a**so > 2**tri * (m + 1) ** h * math.factorial(h):
                controls.append(
                    {'a': a, 'c': c, 'm': m, 'H': h, 'sum_o': so, 'tri': tri}
                )
                break
        else:
            raise AssertionError((a, c, m, 'no finite control witness'))
    out['factorial_control_first_failures'] = controls
    need(
        [(r['a'], r['c'], r['m'], r['H'], r['sum_o'], r['tri']) for r in controls]
        == [(3, -1, 5, 317, 33496, 50086), (5, 1, 7, 20, 134, 190)],
        'exact first factorial control failures',
    )
    h = 60
    m = 2**h - 1
    y = (3 * m + 1) // 2
    need(
        len(orbit(m, h)) == h and len(orbit(y, h - 1)) == h - 1,
        'len(orbit(m, h)) == h and len(orbit(y, h - 1)) == h - 1',
    )
    need(
        3 ** (2 * (h - 1)) > 2 ** (2 * (h - 1)) * (m + 1) * h,
        '3 ** (2 * (h - 1)) > 2 ** (2 * (h - 1)) * (m + 1) * h',
    )
    out['factorial_induction_failure'] = {'m': m, 'H': h, 'child': y}

    def realizer(word):
        r, x, p = (0, 0, 1)
        for j, e in enumerate(word):
            if x & 1 != e:
                r += 2**j
                x += p
            need(x & 1 == e, 'x & 1 == e')
            if e:
                p *= 3
                x = (3 * x + 1) // 2
            else:
                x //= 2
        return r or 2 ** len(word)

    compression = []
    for blocks in [4, 8, 16, 32, 64]:
        word = []
        for j in range(blocks):
            k = 8 + (j.bit_count() & 1)
            word.extend([1] * k + [0])
        p, o, carry = (1, 0, F(0))
        for v, e in enumerate(word):
            if e:
                o += 1
                p *= 3
            else:
                carry += F(2**v, p)
        need(carry.denominator == 3**o, 'carry.denominator == 3 ** o')
        need(0 < carry < F(256, 6049), '0 < carry < F(256, 6049)')
        m = realizer(word)
        x = m
        for e in word:
            need(x & 1 == e, 'x & 1 == e')
            x = (3 * x + 1) // 2 if e else x // 2
        compression.append(
            {
                'blocks': blocks,
                'H': len(word),
                'o': o,
                'source_bits': m.bit_length(),
                'denominator_is_3_to_o': True,
                'carry_rounded': float(carry),
            }
        )
    out['compressed_carry_height'] = compression
    x = F(27)
    lam = F(1)
    gamma = F(28)
    first_bad = None
    for u in range(30):
        e = [1, 1, 0][u % 3]
        if first_bad is None and (x.denominator != 1 or x.numerator & 1 != e):
            first_bad = {'u': u, 'x': str(x), 'requested': e}
        need(x + 1 == lam * gamma, 'x + 1 == lam * gamma')
        if e:
            x = (3 * x + 1) / 2
            lam *= F(3, 2)
        else:
            x /= 2
            gamma += 1 / lam
            lam /= 2
        need(gamma < 32, 'gamma < 32')
    need(
        first_bad == {'u': 5, 'x': '71', 'requested': 0},
        "first_bad == {'u': 5, 'x': '71', 'requested': 0}",
    )
    out['formal_scalar_countermodel_first_parity_failure'] = first_bad
    print(json.dumps(out, indent=2))
