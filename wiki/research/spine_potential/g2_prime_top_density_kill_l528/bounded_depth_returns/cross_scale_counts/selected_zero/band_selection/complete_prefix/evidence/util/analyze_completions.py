"""Check the full prefix supplier tests and the failed coefficient bound."""

from collections import defaultdict
from fractions import Fraction
import json

from locations import OUTPUT as HERE


def need(p, s):
    if not p:
        raise RuntimeError(s)


left, right = [
    json.loads((HERE / f'completion_{b}.json').read_text()) for b in (60, 91)
]
tested = 0
positive = [0, 0, 0]
first = [None, None, None]
coefficient = []
for a, b in zip(left['profiles'], right['profiles']):
    need(a['ell'] == b['ell'], 'same parent modulus')
    for row in (a, b):
        rec = defaultdict(lambda: [0] * 4)
        for prefix, r, d, w, *f in row['phase_rows']:
            for h in range(4):
                rec[prefix][h] += w * f[h]
            if r == 4:
                need(f == [0] * 4, 'positive full futures have no current residue four')
        for prefix, counts in row['groups']:
            need(rec[prefix] == counts, 'four-state exact factorization')
    for ap, av in a['groups']:
        for bp, bv in b['groups']:
            tested += 1
            defects = [2 * (3**h * av[h] * bv[h] - av[0] * bv[0]) for h in (1, 2, 3)]
            for h, v in enumerate(defects):
                if v > 0:
                    positive[h] += 1
                    if first[h] is None:
                        first[h] = dict(
                            ell=a['ell'],
                            prefixes=[ap, bp],
                            counts=[av, bv],
                            defects=defects,
                        )
    for h in (2, 3):
        maxima = []
        for row in (a, b):
            maxima.append(
                max(
                    ((Fraction(w[4 + h], w[4]), w) for w in row['phase_rows'] if w[4]),
                    default=(Fraction(0), []),
                )
            )
        ratio = 3**h * maxima[0][0] * maxima[1][0]
        if ratio > 1:
            coefficient.append(
                dict(
                    ell=a['ell'],
                    h=h,
                    scaled_ratio=str(ratio),
                    witness=[r[1] for r in maxima],
                )
            )
need(tested == 694 and positive == [74, 23, 0], 'complete prefix test scope')
need(
    coefficient[0]['scaled_ratio'] == '59/46'
    and coefficient[1]['scaled_ratio'] == '36/23',
    'coefficientwise counterexample',
)

coupled = []
frozen = []
weights = []
for row, code in ((left, 25), (right, 19)):
    item = row['profiles'][8]
    coupled.append(next(v for k, v in item['groups'] if k == code))
    selected = [w for w in item['phase_rows'] if w[0] == code]
    frozen.append(
        [sum(w[3] * w[4 + h] for w in selected if w[1] == 12) for h in range(4)]
    )
    weights.append(selected)


def defects(counts):
    psi = [2 * a * b for a, b in zip(*counts)]
    return [3**h * psi[h] - psi[0] for h in (1, 2, 3)]


need(
    all(d > 0 for d in defects(frozen)[1:]), 'actual full-future frozen-current failure'
)
need(all(d < 0 for d in defects(coupled)[1:]), 'actual full-current repair')
small = json.loads((HERE / 'prefix_completion_result.json').read_text())
need(
    small['tested_prefix_pairs'] == 90 and small['positive_cells'] == [5, 0, 0],
    'small complete prefix test',
)
full_tests = small['tested_prefix_pairs']
full_positive = small['positive_cells'][:]
full_pair_profiles = []
for old, new in zip(small['profiles'], right['profiles']):
    need(old['ell'] == new['ell'], 'canonical profiles at same modulus')
    masses = []
    for band, groups in old['bands'].items():
        masses.append([sum(v[h] for _, v in groups) for h in range(4)])
        for ap, av in groups:
            for bp, bv in new['groups']:
                full_tests += 1
                for h in (1, 2, 3):
                    full_positive[h - 1] += 3**h * av[h] * bv[h] > av[0] * bv[0]
    masses.append([sum(v[h] for _, v in new['groups']) for h in range(4)])
    psi = [
        sum(v[h] for v in masses) ** 2 - sum(v[h] ** 2 for v in masses)
        for h in range(4)
    ]
    ds = [3**h * psi[h] - psi[0] for h in (1, 2, 3)]
    need(ds[1] <= 0 and ds[2] <= 0, 'common allowed blocks for all six canonical bands')
    full_pair_profiles.append(dict(ell=old['ell'], edges=masses, pair=psi, defects=ds))
need(
    full_positive[2] == 0, 'one common three-digit block for all complete prefix pairs'
)
out = dict(
    tested=tested,
    positive=positive,
    first_failures=first,
    total_prefix_tests=full_tests,
    full_prefix_positive=full_positive,
    canonical_labels=[12, 18, 27, 40, 60, 91],
    full_pair_profiles=full_pair_profiles,
    coefficientwise_failures=coefficient,
    complete_current_control=dict(
        ell=8,
        bands=[60, 91],
        prefixes=[[3, 2, 2, 3], [2, 2, 3, 3]],
        phase_rows=weights,
        full_counts=coupled,
        frozen_counts=frozen,
        full_defects=defects(coupled),
        frozen_defects=defects(frozen),
    ),
    standing='Finite complete canonical prefix evidence; the uniform weighted inequality is open.',
)
(HERE / 'completion_result.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=2))
