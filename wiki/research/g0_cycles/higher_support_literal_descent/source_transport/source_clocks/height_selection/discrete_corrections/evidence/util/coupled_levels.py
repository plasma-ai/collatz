"""Source-only two-level admission correction of rotation minima.

All three choices per phase are joined atomically at the full determinant.
The first level is not required to be admitted. No target is an input.
"""

import json
from fractions import Fraction
from itertools import combinations, product
from math import gcd

from sympy import Matrix

from check_arithmetic import canonical, cycle, need
from lattice_envelope import actual_word, columns, normalize, primitive_root
from integral_relaxation import weights
from replay_binary import clock_states

from output_paths import OUTPUT_DIR as OUT


def construct(e, m, b, Q, support_cap=2):
    k, D = len(e), 2 ** sum(e) - m ** len(e)
    modulus = abs(D) // gcd(abs(D), abs(b * Q))
    source = cycle(e, m, b)
    M = max(source)
    L = Matrix.zeros(k, k)
    for i, a in enumerate(e):
        L[i, i] -= m
        L[i, (i + 1) % k] += 2**a
    G = abs(D) * b * L.inv()
    need(all(a.q == 1 and a > 0 for a in G), 'positive integral Green numerator')
    gg = [[int(G[i, j]) for j in range(k)] for i in range(k)]
    W, H = weights(e, m), columns(e)
    seen = set()
    counts = {
        'bases': 0,
        'half_profiles': 0,
        'modulus_joins': 0,
        'positive_joins': 0,
        'rank_rejections': 0,
    }
    cut = k // 2
    losses = (0, 2, 3)
    source_key = canonical(e)
    for support_size in range(1, min(k, support_cap) + 1):
        for inds in combinations(range(k), support_size):
            raw = normalize(tuple(min(H[j][i] for j in inds) for i in range(k)))
            if raw in seen:
                continue
            seen.add(raw)
            counts['bases'] += 1
            p = tuple(t + 2 for t in raw)
            q = [2**t for t in p]
            v0 = tuple(e[i] + p[(i + 1) % k] - p[i] for i in range(k))
            need(min(v0) >= 1, 'minimum base exponents')
            coeff = [W[i] * q[i] for i in range(k)]
            cp = sum(coeff)
            residue = 4 * cp % modulus

            def half(lo, hi):
                for drops in product((0, 1, 2), repeat=hi - lo):
                    if any(
                        v0[i] + drops[i - lo] - drops[i + 1 - lo] < 1
                        for i in range(lo, hi - 1)
                    ):
                        continue
                    yield (
                        sum(coeff[i] * losses[drops[i - lo]] for i in range(lo, hi))
                        % modulus,
                        drops,
                    )

            left = {}
            for res, drops in half(0, cut):
                counts['half_profiles'] += 1
                left.setdefault(res, []).append(drops)
            for res, right in half(cut, k):
                counts['half_profiles'] += 1
                for first in left.get((residue - res) % modulus, []):
                    counts['modulus_joins'] += 1
                    t = first + right
                    if (
                        v0[cut - 1] + t[cut - 1] - t[cut] < 1
                        or v0[-1] + t[-1] - t[0] < 1
                    ):
                        continue
                    counts['positive_joins'] += 1
                    h = tuple(p[i] - t[i] for i in range(k))
                    v = tuple(v0[i] + t[i] - t[(i + 1) % k] for i in range(k))
                    short = primitive_root(v)
                    if len(short) == 1 or canonical(short) == source_key:
                        continue
                    qh = [2**a for a in h]
                    numerators = [
                        sum(gg[i][j] * qh[j] for j in range(k)) for i in range(k)
                    ]
                    margins = [abs(D) * M * qh[i] - numerators[i] for i in range(k)]
                    if min(margins) <= 0:
                        counts['rank_rejections'] += 1
                        continue
                    y = [Fraction(numerators[i], abs(D) * qh[i]) for i in range(k)]
                    need(all(Q % a.denominator == 0 for a in y), 'final full admission')
                    for i in range(k):
                        need(
                            m * y[i] + b == 2 ** v[i] * y[(i + 1) % k],
                            'all target rows and seam',
                        )
                    stage_records = []
                    for level in (0, 1, 2):
                        hh = [p[i] - min(t[i], level) for i in range(k)]
                        qq = [2**a for a in hh]
                        vv = [e[i] + hh[(i + 1) % k] - hh[i] for i in range(k)]
                        need(min(vv) >= 1, 'nested stages preserve positive exponents')
                        rr = clock_states(e, qq, m, b)
                        yy = [rr[i] / qq[i] for i in range(k)]
                        stage_records.append(
                            {
                                'level': level,
                                'height': hh,
                                'word': vv,
                                'carry_residue': sum(W[i] * qq[i] for i in range(k))
                                % modulus,
                                'maximum': str(max(yy)),
                                'strict_rank': max(yy) < M,
                                'denominator': yy[0].denominator,
                            }
                        )
                    return {
                        'source': e,
                        'm': m,
                        'b': b,
                        'Q': Q,
                        'source_values': list(map(str, source)),
                        'support': inds,
                        'base': p,
                        'drop': t,
                        'height': h,
                        'word': short,
                        'values': list(map(str, y[: len(short)])),
                        'rank': [len(short), str(max(y))],
                        'modulus': modulus,
                        'base_carry': cp,
                        'loss_carry': sum(coeff[i] * losses[t[i]] for i in range(k)),
                        'rank_margins': list(map(str, margins)),
                        'stages': stage_records,
                        'counts': counts,
                    }
        print('two-level support', support_size, counts, flush=True)
    return {'source': e, 'm': m, 'b': b, 'Q': Q, 'counts': counts, 'hit': None}


def main():
    out = []
    for name, e, m, b, Q in [
        ('unit_trivial', (2,), 3, 1, 1),
        ('minus1', (1,), 3, -1, 1),
        ('minus5', actual_word(5, 3, -1), 3, -1, 1),
        ('minus17', actual_word(17, 3, -1), 3, -1, 1),
        ('five13', actual_word(13, 5, 1), 5, 1, 1),
        ('five17', actual_word(17, 5, 1), 5, 1, 1),
        ('offset59', (1, 1, 1, 3, 1, 3), 3, 59, 1),
        ('offset59least', (1, 2, 1, 2, 1, 3), 3, 59, 1),
        ('native347', actual_word(347, 3, 5), 3, 5, 1),
        ('retainedQ13', (1,) * 12 + (2, 3, 7), 3, 1, 13),
        ('retainedQ1', (1,) * 12 + (2, 3, 7), 3, 1, 1),
    ]:
        print('starting', name, flush=True)
        rec = construct(e, m, b, Q)
        rec['name'] = name
        out.append(rec)
        (OUT / 'coupled_levels.json').write_text(json.dumps(out, indent=2) + '\n')
        print('result', name, rec.get('rank'), rec['counts'], flush=True)


if __name__ == '__main__':
    main()
