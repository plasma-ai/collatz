"""Source-only binary repair of order-statistic rotation height bases.

Enumerate subpackets of at most five source rotations, take each coordinate
order statistic, then join binary lowerings at the complete odd modulus.
Every exponent and every strict rank inequality is checked before decoding
the target. The cap is finite and exploratory, not a completeness claim.
"""

import json
from itertools import combinations, product
from math import gcd

from sympy import Matrix

from check_arithmetic import canonical, need
from lattice_envelope import actual_word, columns, normalize, primitive_root

from output_paths import OUTPUT_DIR as OUT


def build(e, m, b, Q, support_cap=5):
    K, A = len(e), sum(e)
    D = 2**A - m**K
    modulus = abs(D) // gcd(abs(D), abs(b * Q))
    L = Matrix.zeros(K, K)
    for i, a in enumerate(e):
        L[i, i] -= m
        L[i, (i + 1) % K] += 2**a
    # G = |D| b L^-1 has positive integer entries on a positive source.
    G = abs(D) * b * L.inv()
    need(all(g > 0 and g.q == 1 for g in G), 'positive integral Green numerator')
    gg = [[int(G[i, j]) for j in range(K)] for i in range(K)]
    source = [sum(row) / __import__('fractions').Fraction(abs(D)) for row in gg]
    M = max(source)
    weights = []
    s = 0
    for i, a in enumerate(e):
        weights.append(m ** (K - 1 - i) * 2**s)
        s += a
    H = columns(e)
    seen = set()
    bases = halves = joined = valid = rank_failed = 0
    source_key = canonical(e)
    cut = K // 2

    for support_size in range(1, min(K, support_cap) + 1):
        for inds in combinations(range(K), support_size):
            sorted_rows = [sorted(H[j][i] for j in inds) for i in range(K)]
            for order_rank in range(support_size):
                base = normalize(tuple(row[order_rank] for row in sorted_rows))
                if base in seen:
                    continue
                seen.add(base)
                bases += 1
                p = tuple(t + 1 for t in base)
                q = tuple(2**t for t in p)
                v0 = tuple(e[i] + p[(i + 1) % K] - p[i] for i in range(K))
                need(min(v0) >= 1, 'base word positivity')
                coeff = [weights[i] * q[i] % modulus for i in range(K)]
                cp = sum(weights[i] * q[i] for i in range(K))
                target = 2 * cp % modulus

                def half(lo, hi):
                    for bits in product((0, 1), repeat=hi - lo):
                        if any(
                            v0[i] + bits[i - lo] - bits[i - lo + 1] < 1
                            for i in range(lo, hi - 1)
                        ):
                            continue
                        yield (
                            sum(coeff[i] * bits[i - lo] for i in range(lo, hi))
                            % modulus,
                            bits,
                        )

                left = {}
                for residue, bits in half(0, cut):
                    halves += 1
                    left.setdefault(residue, []).append(bits)
                for residue, right in half(cut, K):
                    halves += 1
                    for first in left.get((target - residue) % modulus, []):
                        joined += 1
                        z = first + right
                        if (
                            v0[cut - 1] + z[cut - 1] - z[cut] < 1
                            or v0[-1] + z[-1] - z[0] < 1
                        ):
                            continue
                        valid += 1
                        h = tuple(p[i] - z[i] for i in range(K))
                        v = tuple(v0[i] + z[i] - z[(i + 1) % K] for i in range(K))
                        short = primitive_root(v)
                        if len(short) == 1 or canonical(short) == source_key:
                            continue
                        qh = [2**t for t in h]
                        # These are the exact binary linear rank inequalities,
                        # evaluated in their positive-Green form, before y exists.
                        margins = [
                            abs(D) * M * qh[i] - sum(gg[i][j] * qh[j] for j in range(K))
                            for i in range(K)
                        ]
                        if min(margins) <= 0:
                            rank_failed += 1
                            continue
                        # Decode only after full-D, edge positivity, and all rank
                        # guards pass; no target values are supplied to build().
                        yy = [
                            __import__('fractions').Fraction(
                                sum(gg[i][j] * qh[j] for j in range(K)), abs(D) * qh[i]
                            )
                            for i in range(K)
                        ]
                        need(
                            all(Q % y.denominator == 0 for y in yy),
                            'target denominator',
                        )
                        for i, y in enumerate(yy):
                            need(
                                m * y + b == 2 ** v[i] * yy[(i + 1) % K],
                                'literal edge and seam',
                            )
                            need(y.numerator % 2 and y.denominator % 2, 'odd target')
                        return {
                            'bases': bases,
                            'half_profiles': halves,
                            'joins': joined,
                            'valid_joins': valid,
                            'rank_rejections': rank_failed,
                            'source': e,
                            'm': m,
                            'b': b,
                            'Q': Q,
                            'source_values': list(map(str, source)),
                            'support': inds,
                            'order_rank_zero_based': order_rank,
                            'base_height': p,
                            'binary_drop': z,
                            'target_height': h,
                            'target_word': short,
                            'target_values': list(map(str, yy[: len(short)])),
                            'rank': [len(short), str(max(yy))],
                            'base_carry': cp,
                            'defect_sum': sum(
                                weights[i] * q[i] * z[i] for i in range(K)
                            ),
                            'strict_green_margins': list(map(str, margins)),
                            'full_modulus': modulus,
                        }
        print(
            'support exhausted',
            support_size,
            'bases',
            bases,
            'joins',
            joined,
            flush=True,
        )
    return {
        'bases': bases,
        'half_profiles': halves,
        'joins': joined,
        'valid_joins': valid,
        'rank_rejections': rank_failed,
        'source': e,
        'm': m,
        'b': b,
        'Q': Q,
        'hit': None,
    }


def main():
    cases = [
        ('minus5', (1, 2), 3, -1, 1),
        ('minus17', (1, 1, 1, 2, 1, 1, 4), 3, -1, 1),
        ('five13', (1, 1, 5), 5, 1, 1),
        ('five17', (1, 3, 3), 5, 1, 1),
        ('offset59', (1, 1, 1, 3, 1, 3), 3, 59, 1),
        ('offset59least', (1, 2, 1, 2, 1, 3), 3, 59, 1),
        ('native347', actual_word(347, 3, 5), 3, 5, 1),
        ('retainedQ13', (1,) * 12 + (2, 3, 7), 3, 1, 13),
    ]
    out = []
    for name, e, m, b, Q in cases:
        print('starting', name, flush=True)
        r = build(e, m, b, Q)
        r['name'] = name
        out.append(r)
        (OUT / 'binary_constructor.json').write_text(json.dumps(out, indent=2) + '\n')
        print(name, 'bases', r['bases'], 'rank', r.get('rank'), flush=True)


if __name__ == '__main__':
    main()
