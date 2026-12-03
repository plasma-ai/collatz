"""Independent recomputation of the depth-22 joint mass eta_22 of Section 8.4, equation (38).

Reviewer's own program; it imports nothing from the frozen evidence.

Route.  The frozen kernel walks the word tree depth first, tests the ternary
residue by multiplying the numerator with a tabulated inverse of 2^a, and
rounds every CDF term down to 2^-48.  This program instead advances whole
levels at once with numpy arrays (breadth first), tests the residue as the
congruence B = 2^A r (mod 3^(q+1)) on the numerator B = 2^A Y_(q+1) against a
tabulated target, and sums the linear branch of G exactly and the rational
branch with floors and ceilings at 2^-128, so it brackets the exact sum

    3^22 sum_u 2^-A G((3/4 - beta_u)/omega_u),   omega_u = 3^22 2^-A,

over gap words u of length 22, total A <= 60, real offset beta_u < 3/4 and
ternary offset r mod 3^22.  It also recounts the kernel's tree statistics.
"""

from fractions import Fraction as F

import numpy as np

DEPTH, MAX_TOTAL = 22, 60
RESIDUE = 27758094806
THREE = [3**i for i in range(DEPTH + 1)]

totals = np.zeros(1, dtype=np.int64)
numerators = np.zeros(1, dtype=np.int64)
visited = 1                      # the kernel's root call
for q in range(DEPTH):
    modulus = THREE[q + 1]
    target = np.array([pow(2, a, modulus) * RESIDUE % modulus for a in range(MAX_TOTAL + 1)], dtype=np.int64)
    room = MAX_TOTAL - totals - (DEPTH - q - 1)      # letters e = 1..room keep room for the rest
    visited += int(np.clip(room, 0, None).sum())
    kept_totals, kept_numerators = [], []
    for e in range(1, MAX_TOTAL + 1):
        mask = room >= e
        if not mask.any():
            break
        new_totals = totals[mask] + e
        new_numerators = (numerators[mask] << e) + THREE[q]
        good = (new_numerators % modulus == target[new_totals]) & (4 * new_numerators < 3 * (np.int64(1) << new_totals))
        kept_totals.append(new_totals[good])
        kept_numerators.append(new_numerators[good])
    totals = np.concatenate(kept_totals)
    numerators = np.concatenate(kept_numerators)
    print(f'level {q + 1:2d}: {totals.size:8d} admissible prefixes')

scale = 128
denominator_x = 4 * THREE[DEPTH]
linear_numerator = 0             # exact: sum of 3 n 2^(60-A) over the linear branch, over 50 * 2^60
rational_lower = rational_upper = 0
raw = 0
for A, B in zip(totals.tolist(), numerators.tolist()):
    n = 3 * (1 << A) - 4 * B     # (3/4 - beta) omega^-1 = n / (4 3^22)
    raw += THREE[DEPTH] << (MAX_TOTAL - A)
    if n <= denominator_x:
        linear_numerator += 3 * n << (MAX_TOTAL - A)
    else:
        top = THREE[DEPTH] * (150 * n - 36 * denominator_x) << (scale - A)
        bottom = 150 * n + 325 * denominator_x
        rational_lower += top // bottom
        rational_upper += -(-top // bottom)
linear = F(linear_numerator, 50 << MAX_TOTAL)
lower = linear + F(rational_lower, 1 << scale)
upper = linear + F(rational_upper, 1 << scale)
kernel = F(580942593925936926324790140478170, 1 << 108)

print('positive terms', totals.size, ' kernel: 887246')
print('visited nodes ', visited, ' kernel: 31390892')
print('raw prefix mass numerator over 2^60', raw, ' kernel: 3073038432137824815')
print('eta_22 bracket', float(lower), float(upper))
print('upper - lower', float(upper - lower))
print('kernel lower bound minus this lower bound', float(kernel - lower))
checks = {
    'same number of positive terms as the kernel': totals.size == 887246,
    'same number of visited nodes as the kernel': visited == 31390892,
    'same raw prefix mass as the kernel': raw == 3073038432137824815,
    'the kernel value is a lower bound of the exact sum (within this bracket)': kernel <= upper,
    'kernel rounding loss is below 2^-46': upper - kernel < F(1, 1 << 46),
    'eta_22 lower bound > 89/50': lower > F(89, 50),
    'eta_22 - 2^-18 > (4/3)^2': lower - F(1, 1 << 18) > F(16, 9),
}
for label, condition in checks.items():
    print(('ok    ' if condition else 'FAIL  ') + label)
raise SystemExit(0 if all(checks.values()) else 1)
