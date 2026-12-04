"""Pivotal counterexamples and sign/base controls for the shared-variance reduction."""

from fractions import Fraction as Q
import json

from locations import OUTPUT as HERE


def need(p, message):
    if not p:
        raise RuntimeError(message)


def matrix_row(obj, ell, code):
    return {
        (r, d): (w, a)
        for p, r, d, w, *a in obj['profiles'][ell]['phase_rows']
        if p == code and r in (8, 12)
    }


def counts(c):
    return [sum(w * a[h] for w, a in c.values()) for h in range(4)]


objects = {b: json.loads((HERE / f'completion_{b}.json').read_text()) for b in (60, 91)}
real = matrix_row(objects[60], 8, 11)
fake_values = {(8, 2): 55, (8, 3): 0, (12, 2): 4, (12, 3): 52}
fake = {key: (fake_values[key], real[key][1]) for key in real}
for r in (8, 12):
    need(
        sum(real[r, d][0] for d in (2, 3)) == sum(fake[r, d][0] for d in (2, 3)),
        'same current marginal',
    )
for d in (2, 3):
    need(
        sum(real[r, d][0] for r in (8, 12)) == sum(fake[r, d][0] for r in (8, 12)),
        'same next-depth marginal',
    )
right = counts(matrix_row(objects[91], 8, 19))
left = counts(real)
altered = counts(fake)
defects = lambda l: [2 * (3**h * l[h] * right[h] - l[0] * right[0]) for h in (2, 3)]
need(
    defects(altered) == [83399580, 143491590],
    'fixed-marginal relaxation fails both blocks',
)
need(defects(left) == [83399580, -144195138], 'actual covariance repairs the q27 block')

row = matrix_row(objects[60], 6, 7)
det = row[8, 2][0] * row[12, 3][0] - row[8, 3][0] * row[12, 2][0]
mixed = row[8, 2][1][3] - row[8, 3][1][3] - row[12, 2][1][3] + row[12, 3][1][3]
need(
    det == -734 and mixed == -2 and Q(det * mixed, 181) == Q(1468, 181),
    'actual positive covariance correction',
)

# A positive signed full zero is in the resolved part of this construction.
z = 4
need((9 * z - 4) // 8 == z and 4 * (2 * z + 1) // 9 == z, '3x-1 positive fixed anchor')
need(3**2 > 2**3 and 16 > 2**2, 'band2 complete past window and resolved translation')
signed = dict(q=3, sign=-1, b=2, z=4, N=1, R=1, C=0, variance_budget=0)
need((9 * 12 - 4) // 8 % 2 == 1, 'signed current12 exclusion; current4 must be kept')
need(
    (9 * 4 + 4) // 8 % 2 == 1, 'positive current4 exclusion used by the two-row formula'
)

# The same rank-one and variance algebra gives no quinary occupancy premise.
need(
    (25 * 28 + 4) // 8 == 88 and (125 * 280 + 8) // 16 == 2188,
    'quinary exact band skips',
)
need(all(z % 3 == 1 for z in (28, 88, 280, 2188)), 'ordinary quinary lattice')
out = dict(
    fixed_marginal_relaxation=dict(
        bands=[60, 91],
        ell=8,
        prefixes=[[2, 3, 3], [2, 2, 3, 3]],
        original_weights=[[28, 27], [31, 25]],
        altered_weights=[[55, 0], [4, 52]],
        altered_counts=altered,
        actual_counts=left,
        right_counts=right,
        altered_defects=defects(altered),
        actual_defects=defects(left),
        scope='Altered weights are an algebraic relaxation, not a second full ordinary past set.',
    ),
    positive_correction=dict(
        b=60,
        ell=6,
        prefix=[3, 3],
        determinant=det,
        mixed_coefficient=mixed,
        correction='1468/181',
    ),
    signed_resolved_zero=signed,
    quinary_skips=[[28, 88], [280, 2188]],
    standing='Author checks. Uniform P5 supplier and unrestricted-H2 transfer remain open.',
)
(HERE / 'press_controls_result.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=2))
