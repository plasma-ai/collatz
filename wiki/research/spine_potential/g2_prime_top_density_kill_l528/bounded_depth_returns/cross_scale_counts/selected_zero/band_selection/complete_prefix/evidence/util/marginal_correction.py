"""Exact rank-one marginalization and signed current/depth correction."""

from collections import defaultdict
from fractions import Fraction as Q
import json

from locations import OUTPUT as HERE


def need(condition, message):
    if not condition:
        raise RuntimeError(message)


def components(profile):
    cells = defaultdict(dict)
    for prefix, r, d, w, *a in profile['phase_rows']:
        if r in (8, 12):
            cells[prefix][r, d] = (w, a)
    result = {}
    for code, c in cells.items():
        if not any(w * a[0] for w, a in c.values()):
            continue
        need(
            set(c) == {(8, 2), (8, 3), (12, 2), (12, 3)}, 'four positive weight states'
        )
        rows = {r: c[r, 2][0] + c[r, 3][0] for r in (8, 12)}
        cols = {d: c[8, d][0] + c[12, d][0] for d in (2, 3)}
        total = sum(rows.values())
        det = c[8, 2][0] * c[12, 3][0] - c[8, 3][0] * c[12, 2][0]
        k = Q(det, total)
        counts = [sum(w * a[h] for w, a in c.values()) for h in range(4)]
        rankone = [
            sum(
                Q(rows[r] * cols[d], total) * c[r, d][1][h]
                for r in (8, 12)
                for d in (2, 3)
            )
            for h in range(4)
        ]
        mixed = [
            c[8, 2][1][h] - c[8, 3][1][h] - c[12, 2][1][h] + c[12, 3][1][h]
            for h in range(4)
        ]
        need(mixed[:3] == [0, 0, 0], 'only third-digit coefficient sees the covariance')
        need(
            all(rankone[h] + k * mixed[h] == counts[h] for h in range(4)),
            'signed rank-one correction',
        )
        result[code] = dict(
            counts=counts,
            rankone=rankone,
            covariance=k,
            determinant=det,
            mixed=mixed,
            correction=k * mixed[3],
            rows=rows,
            cols=cols,
            total=total,
            weights=[[c[r, d][0] for d in (2, 3)] for r in (8, 12)],
        )
    return result


objects = [json.loads((HERE / f'completion_{b}.json').read_text()) for b in (60, 91)]
rows = []
signs = [0, 0, 0]
witnesses = [None, None]
pairtests = 0
rankone_fail = 0
absolute_fail = 0
maximum_fraction = (Q(0), None)
for ell in range(12):
    cs = [components(o['profiles'][ell]) for o in objects]
    details = []
    for b, cells in zip((60, 91), cs):
        for code, c in cells.items():
            v = c['correction']
            signs[(v > 0) - (v < 0) + 1] += 1
            if v and witnesses[v > 0] is None:
                witnesses[v > 0] = dict(b=b, ell=ell, prefix=code, **c)
        counts = [sum(c['counts'][h] for c in cells.values()) for h in range(4)]
        r = sum(c['rankone'][3] for c in cells.values())
        c = sum(c['correction'] for c in cells.values())
        need(r + c == counts[3], 'whole band keeps every prefix correction')
        details.append(dict(b=b, counts=counts, rankone_child=r, correction=c))
    for ap, ac in cs[0].items():
        for bp, bc in cs[1].items():
            pairtests += 1
            rankone_fail += (
                27 * ac['rankone'][3] * bc['rankone'][3]
                > ac['counts'][0] * bc['counts'][0]
            )
            absolute_fail += (
                27
                * (ac['rankone'][3] + abs(ac['correction']))
                * (bc['rankone'][3] + abs(bc['correction']))
                > ac['counts'][0] * bc['counts'][0]
            )
            margin = (
                ac['counts'][0] * bc['counts'][0]
                - 27 * ac['rankone'][3] * bc['rankone'][3]
            )
            correction = 27 * (
                ac['counts'][3] * bc['counts'][3] - ac['rankone'][3] * bc['rankone'][3]
            )
            if (
                margin > 0
                and correction > 0
                and correction / margin > maximum_fraction[0]
            ):
                maximum_fraction = (
                    correction / margin,
                    dict(
                        ell=ell, prefixes=[ap, bp], margin=margin, correction=correction
                    ),
                )
    a, b = details
    parent = 2 * a['counts'][0] * b['counts'][0]
    marginal_defect = 54 * a['rankone_child'] * b['rankone_child'] - parent
    correction = 54 * (
        a['correction'] * b['rankone_child']
        + a['rankone_child'] * b['correction']
        + a['correction'] * b['correction']
    )
    actual = 54 * a['counts'][3] * b['counts'][3] - parent
    need(marginal_defect + correction == actual, 'all signed cross terms retained')
    rows.append(
        dict(
            ell=ell,
            bands=details,
            marginal_defect=marginal_defect,
            pair_correction=correction,
            actual_defect=actual,
        )
    )


def encode(x):
    if isinstance(x, Q):
        return str(x)
    raise TypeError(type(x).__name__)


out = dict(
    prefix_correction_signs=dict(zip(('negative', 'zero', 'positive'), signs)),
    witnesses=witnesses,
    prefix_pair_tests=pairtests,
    rankone_failures=rankone_fail,
    absolute_envelope_failures=absolute_fail,
    largest_positive_correction_fraction=maximum_fraction,
    profiles=rows,
    standing='Exact decomposition; neither marginal contraction nor the signed correction has a uniform bound.',
)
(HERE / 'marginal_correction_result.json').write_text(
    json.dumps(out, indent=2, default=encode) + '\n'
)
print(
    json.dumps(
        dict(
            prefix_correction_signs=out['prefix_correction_signs'],
            witnesses=witnesses,
            prefix_pair_tests=pairtests,
            rankone_failures=rankone_fail,
            absolute_envelope_failures=absolute_fail,
            largest_positive_correction_fraction=maximum_fraction,
            profile_signs=[
                dict(
                    ell=r['ell'],
                    marginal_sign=(r['marginal_defect'] > 0)
                    - (r['marginal_defect'] < 0),
                    correction_sign=(r['pair_correction'] > 0)
                    - (r['pair_correction'] < 0),
                )
                for r in rows
            ],
        ),
        indent=2,
        default=encode,
    )
)
