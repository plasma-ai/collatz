"""Join the exact modular equation inside a proved greatest rank/edge cap.

This is a finite construction, not a source-forced nonemptiness theorem.
Neither the primitive target nor any of its values is supplied to search().
"""

import json
from fractions import Fraction
from itertools import product
from math import gcd

from check_arithmetic import need
from lattice_envelope import actual_word, columns, normalize, primitive_root
from rank_core import context, greatest
from integral_relaxation import weights
from replay_binary import clock_states

from output_paths import OUTPUT_DIR as OUT


def search(e, m, b, Q, p, width):
    ctx = context(e, m, b, p)
    k = len(e)
    D = abs(2 ** sum(e) - m**k)
    modulus = D // gcd(D, abs(b * Q))
    cap, trace = greatest(ctx, (width,) * k)
    rec = {
        'source': e,
        'm': m,
        'b': b,
        'Q': Q,
        'base': p,
        'width': width,
        'greatest_drop': cap,
        'core_trace': trace,
        'modulus': modulus,
        'half_profiles': 0,
        'joins': 0,
    }
    if cap is None:
        return rec
    W, cut = weights(e, m), k // 2
    v0 = ctx['v0']
    gg = [[D * a for a in row] for row in ctx['G']]
    need(
        all(a.denominator == 1 for row in gg for a in row), 'integral Green numerators'
    )
    gg = [[int(a) for a in row] for row in gg]

    def half(lo, hi):
        for t in product(*(range(cap[i] + 1) for i in range(lo, hi))):
            if any(v0[i] + t[i - lo] - t[i + 1 - lo] < 1 for i in range(lo, hi - 1)):
                continue
            yield (
                sum(W[i] * 2 ** (p[i] - t[i - lo]) for i in range(lo, hi)) % modulus,
                t,
            )

    left = {}
    for res, t in half(0, cut):
        rec['half_profiles'] += 1
        left.setdefault(res, []).append(t)
    for res, t in half(cut, k):
        rec['half_profiles'] += 1
        for first in left.get(-res % modulus, []):
            rec['joins'] += 1
            drop = first + t
            v = tuple(v0[i] + drop[i] - drop[(i + 1) % k] for i in range(k))
            if min(v) < 1:
                continue
            short = primitive_root(v)
            if len(short) == 1:
                continue
            h = [p[i] - drop[i] for i in range(k)]
            q = [2**a for a in h]
            Rnum = [sum(gg[i][j] * q[j] for j in range(k)) for i in range(k)]
            mm = [D * ctx['M'] * q[i] - Rnum[i] for i in range(k)]
            if min(mm) <= 0:
                continue
            y = [Fraction(Rnum[i], D * q[i]) for i in range(k)]
            Rscalar = clock_states(e, q, m, b)
            need(Rscalar == [Fraction(a, D) for a in Rnum], 'scalar Green replay')
            need(
                all(a > 0 and Q % a.denominator == 0 for a in y),
                'full positive admission',
            )
            for i in range(k):
                a = Q * y[i]
                value = m * a + b * Q
                need(a.denominator == 1 and a.numerator % 2, 'odd target')
                need(value.denominator == 1, 'integer target forcing')
                value = int(value)
                ee = (value & -value).bit_length() - 1
                need(
                    ee == v[i] and Fraction(value, 2**ee) == Q * y[(i + 1) % k],
                    'exact valuation, row and seam',
                )
            rec.update(
                drop=drop,
                height=h,
                target=short,
                values=list(map(str, y[: len(short)])),
                rank=[len(short), str(max(y))],
                carry=sum(w * a for w, a in zip(W, q)),
                rank_margins=list(map(str, mm)),
            )
            return rec
    return rec


def main():
    hard = actual_word(347, 3, 5)
    retained = (1,) * 12 + (2, 3, 7)
    H = columns(retained)
    pp = normalize(tuple(min(H[j][i] for j in (0, 4)) for i in range(15)))
    pp = tuple(a + 2 for a in pp)
    cases = [
        ('native347_width1', hard, 3, 5, 1, (1,) * 17, 1),
        ('native347_width2', hard, 3, 5, 1, (2,) * 17, 2),
        ('native347_width3', hard, 3, 5, 1, (3,) * 17, 3),
        ('retainedQ13', retained, 3, 1, 13, pp, 2),
        ('retainedQ1', retained, 3, 1, 1, pp, 2),
    ]
    for name, e, m, b in [
        ('minus5', (1, 2), 3, -1),
        ('minus17', actual_word(17, 3, -1), 3, -1),
        ('five13', (1, 1, 5), 5, 1),
        ('five17', (1, 3, 3), 5, 1),
        ('offset59', (1, 1, 1, 3, 1, 3), 3, 59),
        ('offset59least', (1, 2, 1, 2, 1, 3), 3, 59),
    ]:
        cases.append((name, e, m, b, 1, (3,) * len(e), 3))
    out = []
    for name, e, m, b, Q, p, width in cases:
        rec = search(e, m, b, Q, p, width)
        rec['name'] = name
        out.append(rec)
        print(
            name,
            'rank',
            rec.get('rank'),
            'profiles',
            rec['half_profiles'],
            'joins',
            rec['joins'],
            flush=True,
        )
    need(
        'rank' not in out[0] and 'rank' not in out[1] and 'rank' in out[2],
        'native correction-depth first test',
    )
    (OUT / 'core_join.json').write_text(json.dumps(out, indent=2) + '\n')


if __name__ == '__main__':
    main()
