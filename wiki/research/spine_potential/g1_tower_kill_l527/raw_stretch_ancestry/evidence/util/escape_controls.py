"""Exact modular-rank and finite five-map controls for arithmetic escape.

These are finite calculations. No infinite five orbit, coefficient profile,
or successive-minimum assertion follows from them.
"""

import json
from fractions import Fraction

from flint import nmod_mat

from util.checks import require
from util.escape_factors import convolution, integer_kernel
from util.escape_rank import v2
from util.source_kernels import coefficients


def residue_controls():
    """Replay the full ternary rank interval with exact window endpoints."""
    reports = []
    expected = {
        'unit': [16, 17, 18],
        'even_half': list(range(18, 24)),
        'shallow_tm': [],
        'cycle': list(range(16, 230)),
    }
    for family in expected:
        c = (
            [2**k for k in range(421)]
            if family == 'cycle'
            else coefficients(family, 420)
        )
        bad = []
        for n in range(16, 230):
            m = 4 * n // 5
            rows = [[c[k - j] % 3 for j in range(n + 1)] for k in range(n, n + m + 1)]
            augmented = nmod_mat(rows, 3).rank()
            base = nmod_mat(rows[1:], 3).rank()
            if augmented < m + 1:
                bad.append(n)
            else:
                require(base == m, 'ordinary rows saturated at the tested prime')
        require(bad == expected[family], 'complete modular deficiency set')
        reports.append({'family': family, 'orders': 214, 'deficient': bad})
    print(json.dumps({'mode': 'residue_controls', 'results': reports}), flush=True)


def finite_lift_controls():
    """Sample exact weighted kernel vectors without a shortest-vector claim."""
    reports = []
    for family, beta in (
        ('unit', Fraction(0)),
        ('even_half', Fraction(1, 2)),
        ('shallow_tm', Fraction(1, 3)),
        ('cycle', Fraction(1)),
    ):
        c = (
            [2**k for k in range(261)]
            if family == 'cycle'
            else coefficients(family, 260)
        )
        for n in (48, 64, 96, 128):
            weights = [
                1 << (beta.numerator * j // beta.denominator) for j in range(n + 1)
            ]
            kernel = integer_kernel(c, n, n + 4 * n // 5, weights)
            stats = []
            for q in kernel:
                r = [x // w for x, w in zip(q, weights)]
                require(
                    all(x % w == 0 for x, w in zip(q, weights)), 'complete column grid'
                )
                head = sum(q[j] * c[n - j] for j in range(n + 1))
                stats.append((max(map(abs, r)).bit_length(), bool(head % 3)))
            escape = [bits for bits, yes in stats if yes]
            require(
                bool(escape) == (family != 'cycle'),
                'finite leading-unit and cycle controls',
            )
            reports.append(
                {
                    'family': family,
                    'n': n,
                    'vectors': len(stats),
                    'bits': [min(x[0] for x in stats), max(x[0] for x in stats)],
                    'escaping': len(escape),
                    'least_escaping_bits': min(escape) if escape else None,
                }
            )
    print(json.dumps({'mode': 'finite_lift_controls', 'results': reports}), flush=True)


def five_controls():
    """Generate every needed coefficient by actual positive integer iteration."""
    reports = []
    for source in (7, 13):
        c = [0] * 261
        x, odd, even = source, 0, 0
        while odd <= 260:
            require(x > 0, 'same positive five-map source throughout the finite word')
            if x % 2:
                c[odd] += 1 << even
                odd += 1
                x = (5 * x + 1) // 2
            else:
                even += 1
                x //= 2
        for n in (64, 96, 128):
            weights = [1 << j for j in range(n + 1)]
            kernel = integer_kernel(c, n, n + 4 * n // 5, weights)
            roots, transverse = [], []
            for q in kernel:
                conv = convolution(c, q, n)
                a = sum(conv[j] * 2**j * 5 ** (n - j) for j in range(n + 1))
                b = 5 * sum(q[j] * 2**j * 5 ** (n - j) for j in range(n + 1))
                value = a + source * b
                bits = max(abs(q[j] // weights[j]) for j in range(n + 1)).bit_length()
                if value:
                    valuation, height = v2(value), (abs(a) + abs(b)).bit_length()
                    require(
                        abs(value) <= source * (abs(a) + abs(b)),
                        'ordinary fixed-source size bound',
                    )
                    require(
                        1 << valuation <= abs(value), 'nonzero form pays its valuation'
                    )
                    transverse.append(
                        {
                            'bits': bits,
                            'V': valuation,
                            'H': height,
                            'leading_unit': bool(conv[n] % 5),
                        }
                    )
                else:
                    roots.append(bits)
            if source == 7:
                require(
                    len(transverse) == 1 and len(roots) == n - 4 * n // 5,
                    'finite five-seven kernel imbalance',
                )
                require(
                    transverse[0]['V'] - transverse[0]['H'] == 2,
                    'finite transverse valuation-height comparison',
                )
            else:
                require(not transverse, 'finite five-thirteen cycle root directions')
            reports.append(
                {
                    'source': source,
                    'n': n,
                    'root_vectors': len(roots),
                    'root_bits': [min(roots), max(roots)],
                    'transverse': transverse,
                }
            )
    print(json.dumps({'mode': 'finite_five_controls', 'results': reports}), flush=True)


def run_arithmetic_controls():
    residue_controls()
    finite_lift_controls()
    five_controls()
