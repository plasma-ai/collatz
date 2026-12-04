"""A common q=27 upper certificate retaining every prefix and cross term.

The exact past variance budget controls all current/depth covariances.
Future coefficients and actual marginals are still arithmetic input.
"""

from collections import defaultdict
from fractions import Fraction as Q
from math import isqrt
import json

from locations import OUTPUT as HERE


def need(p, message):
    if not p:
        raise RuntimeError(message)


def sqrt_upper(value, scale=2**20):
    n = isqrt(value.numerator * scale * scale // value.denominator)
    if Q(n * n, scale * scale) < value:
        n += 1
    out = Q(n, scale)
    need(out * out >= value, 'rational upper square root')
    return out


def word_count(k):
    counts = {-2: 1, -1: 1, 0: 1}
    for r in range(1, k + 1):
        counts[r] = counts[r - 2] + counts[r - 3]
    return counts[k]


def band_data(obj, ell):
    cells = defaultdict(dict)
    for code, r, d, w, *a in obj['profiles'][ell]['phase_rows']:
        if r in (8, 12):
            cells[code][r, d] = (w, a)
    R = Q(0)
    V = Q(0)
    F = Q(0)
    C = Q(0)
    E = [0] * 4
    for code, c in cells.items():
        need(set(c) == {(8, 2), (8, 3), (12, 2), (12, 3)}, 'four states')
        rows = {r: c[r, 2][0] + c[r, 3][0] for r in (8, 12)}
        cols = {d: c[8, d][0] + c[12, d][0] for d in (2, 3)}
        T = sum(rows.values())
        det = c[8, 2][0] * c[12, 3][0] - c[8, 3][0] * c[12, 2][0]
        mixed = c[8, 2][1][3] - c[8, 3][1][3] - c[12, 2][1][3] + c[12, 3][1][3]
        R += sum(
            Q(rows[r] * cols[d], T) * c[r, d][1][3] for r in (8, 12) for d in (2, 3)
        )
        cost = sum(2 + int(bit) for bit in bin(code)[3:])
        need(
            cost >= ell and (cost == ell or mixed == 0),
            'overshoots have no covariance coefficient',
        )
        if cost == ell:
            V += Q(det * det, T * cols[2] * cols[3])
        F += Q(cols[2] * cols[3], T) * mixed * mixed
        C += Q(det, T) * mixed
        for h in range(4):
            E[h] += sum(w * a[h] for w, a in c.values())
    need(R + C == E[3] and C * C <= V * F, 'exact correction and Cauchy')
    return dict(R=R, V=V, F=F, C=C, E=E)


def psi(v):
    return sum(v) ** 2 - sum(x * x for x in v)


objects = [json.loads((HERE / f'completion_{b}.json').read_text()) for b in (60, 91)]
small = json.loads((HERE / 'prefix_completion_result.json').read_text())
budgets = []
for obj in objects:
    rs = {
        r: sum(w[3] for w in obj['profiles'][0]['phase_rows'] if w[1] == r)
        for r in (8, 12)
    }
    T = sum(rs.values())
    kb = 0
    while 3**kb <= 2 ** (obj['b'] + 1):
        kb += 1
    budgets.append(
        dict(
            root=Q(rs[8] * rs[12], T),
            relevant_mass=Q(T, 4),
            full_past_mass=Q(obj['P'], 4),
            all_words=Q(word_count(kb), 4),
        )
    )
out = []
for mode in budgets[0]:
    rows = []
    fails = 0
    for ell in range(12):
        bs = [band_data(o, ell) for o in objects]
        upper = []
        for i, row in enumerate(bs):
            need(row['V'] <= budgets[i]['root'], 'cut variance below whole-tree budget')
            upper.append(row['R'] + sqrt_upper(budgets[i][mode] * row['F']))
            need(
                upper[-1] >= row['E'][3],
                'upper bound keeps actual edges and zero fibres',
            )
        other = small['profiles'][ell]['bands']
        lower0 = []
        lower3 = []
        for b in (12, 18, 27, 40):
            groups = other[str(b)]
            lower0.append(sum(v[0] for _, v in groups))
            lower3.append(sum(v[3] for _, v in groups))
        parent = psi(lower0 + [r['E'][0] for r in bs])
        bound = 27 * psi(lower3 + upper) - parent
        fails += bound > 0
        rows.append(
            dict(
                ell=ell,
                parent_pair=parent,
                upper_band_children=upper,
                scaled_upper_defect=bound,
                actual_scaled_defect=27 * psi(lower3 + [r['E'][3] for r in bs])
                - parent,
                future_squares=[r['F'] for r in bs],
            )
        )
    out.append(
        dict(
            mode=mode,
            budgets=[v[mode] for v in budgets],
            tests=12,
            failures=fails,
            profiles=rows,
        )
    )


def encode(x):
    if isinstance(x, Q):
        return str(x)
    raise TypeError(type(x).__name__)


(HERE / 'variance_certificate_result.json').write_text(
    json.dumps(out, indent=2, default=encode) + '\n'
)
print(
    json.dumps(
        [{k: v for k, v in row.items() if k != 'profiles'} for row in out],
        indent=2,
        default=encode,
    )
)
