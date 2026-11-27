"""Guarded contraction for C_k followed by a common odd run O^s.

For 7<=k<=18 and k+s<=18 every guarded input shrinks by less than 3/4.
Actual mixed prefixes test the same-original logarithmic-cost interface.
"""

from __future__ import annotations

from fractions import Fraction as F

from .common import require
from .exit_bridge import compose, run


def run_suite():
    rows = []
    checked = 0
    for k in range(7, 19):
        u = 1025 * pow(3 ** (k - 6), -1, 2048) % 2048
        zmin = 2**k * u
        worst = F(0)
        for s in range(19 - k):
            a = F(3 ** (k + s), 2 ** (k + s + 11))
            b = F(2343, 2048) * F(3, 2) ** s + 7
            ratio = a + b / zmin
            require(0 < ratio < F(3, 4), 'contractive_blocks: 0 < ratio < F(3, 4)')
            require(
                (3 ** (k - 6) * u - 1025) % 2048 == 0,
                'contractive_blocks: (3 ** (k - 6) * u - 1025) % 2048 == 0',
            )
            if ratio > worst:
                worst = ratio
                worsts = s
            checked += 1
        rows.append(
            {
                'k': k,
                'least_u': u,
                'least_Z': zmin,
                'worst_s': worsts,
                'ratio': str(worst),
            }
        )
    tests = []
    patterns = [
        [('C', 7)] * 12,
        [('C', 7), ('O', 11)] * 12,
        [('C', 19), ('O', 1)] + [('C', 7), ('O', 2), ('C', 18), ('C', 9), ('O', 4)] * 5,
        [
            ('C', 19),
            ('O', 1),
            ('C', 7),
            ('C', 18),
            ('C', 9),
            ('O', 4),
            ('C', 23),
            ('O', 7),
            ('C', 8),
            ('O', 8),
        ],
    ]
    for blocks in patterns:
        row = run(blocks)
        z0 = int(row['Z0'])
        R = int(row['R'])
        z = z0
        grouped = []
        i = 0
        while i < len(blocks):
            require(blocks[i][0] == 'C', "contractive_blocks: blocks[i][0] == 'C'")
            k = blocks[i][1]
            s = (
                blocks[i + 1][1]
                if i + 1 < len(blocks) and blocks[i + 1][0] == 'O'
                else 0
            )
            group = [('C', k)] + ([('O', s)] if s else [])
            A, B, D = compose(group)
            require((A * z + B) % D == 0, 'contractive_blocks: (A * z + B) % D == 0')
            zn = (A * z + B) // D
            require(zn <= z**4, 'contractive_blocks: zn <= z ** 4')
            if k + s <= 18:
                require(4 * zn < 3 * z, 'contractive_blocks: 4 * zn < 3 * z')
            grouped.append((k, s, z, zn))
            z = zn
            i += 1 + int(s > 0)
        q = sum((k + s >= 19 for k, s, zi, zj in grouped))
        require(q <= 4, 'contractive_blocks: q <= 4')
        require(z0 + 100 < 8 * R**2, 'contractive_blocks: z0 + 100 < 8 * R ** 2')
        g = row['correction_cost_bound']
        require(
            3 * (g - 33839) < 45056 * (R.bit_length() - 1),
            'contractive_blocks: 3 * (g - 33839) < 45056 * (R.bit_length() - 1)',
        )
        tests.append(
            {
                'blocks': blocks,
                'R_bits': R.bit_length(),
                'effective_expanding_blocks': q,
                'blocks_count': len(grouped),
                'g': g,
                'exact_norm': row['exact_correction_norm'],
                'quotient_clocks': row['quotient_clocks'],
                'before_forward_payment': row['merger_before_forward_rank_payment'],
            }
        )
    return {
        'finite_guard_inequalities': checked,
        'guards': rows,
        'same_source_tests': tests,
    }
