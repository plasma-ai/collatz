"""Second route to the bounds J_h < 2/p_h, 3 <= h <= 17, of Section 5 (the kernel bootstrap).

Reviewer's own program; it imports nothing from the frozen evidence.

The frozen kernel scatters fixed-point integers forward with floor rounding,
truncates the gap at 64 and carries one scalar error recursion based on the
crude bound ||rho_n|| <= 2^n.  This program instead gathers backward in IEEE
double precision: for y = 3k + y0 and a gap c of the parity fixed by y0,

    x_c(y) = (2^c y - 1)/3 = (2^c mod 3^(n-1)) k + (2^c y0 - 1)/3   (mod 3^(n-1)),

so each branch is an affine permutation of k.  Gaps are truncated at 60, and
the error bound uses the computed maxima:

    eps_n = 2 eps_(n-1) + 2^-59 (M_(n-1) + eps_(n-1)) + g/(1-g) M_n,  g = 31 u/(1 - 31 u), u = 2^-53,

where 2 bounds the one-parity operator, 2^-59 = 3 * sum_{c > 60, one parity} 2^-c,
and g covers one product and at most 30 additions per cell.  J_n is then
bracketed from (r_n +- eps_n)^2/(r_(n-1) -+ eps_(n-1)), with every
elementwise operation inflated by 2^-50 and every partial sum by 2^-40.
"""

import math

import numpy as np

LEVELS = 17
CUT = 60
U = 2.0**-53
GAMMA = 31 * U / (1 - 31 * U)
TABLE = {3: 9, 4: 12, 5: 16, 6: 20, 7: 24, 8: 29, 9: 34, 10: 40, 11: 46, 12: 53, 13: 61, 14: 69, 15: 79, 16: 89, 17: 100}
KERNEL = {3: (1572495238309246, 7599824371187712), 4: (3550821385122489, 22799473113563136),
          5: (8277615440901256, 68398419340689408), 6: (20036572325923895, 205195258022068224),
          7: (49487298073040776, 615585774066204672), 8: (124707082654938696, 1846757322198614016),
          9: (318036279911380156, 5540271966595842048), 10: (820111763609092131, 16620815899787526144),
          11: (2129014714554585924, 49862447699362578432), 12: (5561627158041583320, 149587343098087735296),
          13: (14598342848427841193, 448762029294263205888), 14: (38496256609490621131, 1346286087882789617664),
          15: (101923101138673044162, 4038858263648368852992), 16: (270804108711791536535, 12116574790945106558976),
          17: (721826295116164556505, 36349724372835319676928)}
CHUNK = 1 << 22
UP, DOWN = 1 + 2.0**-50, 1 - 2.0**-50

previous = np.ones(1)
eps_previous = 0.0
max_previous = 1.0
results = {}
failures = []
for n in range(1, LEVELS + 1):
    modulus = 3**n
    coarse = 3**(n - 1)
    current = np.zeros(modulus)
    for c in range(1, CUT + 1):
        y0 = 1 if c % 2 == 0 else 2
        A = pow(2, c, coarse) if coarse > 1 else 0
        B = ((pow(2, c, modulus) * y0 % modulus - 1) // 3) % coarse if coarse > 1 else 0
        weight = 3.0 * 2.0**-c
        view = current[y0::3]
        for start in range(0, coarse, CHUNK):
            k = np.arange(start, min(coarse, start + CHUNK), dtype=np.int64)
            view[start:start + k.size] += weight * previous[(A * k + B) % coarse]
    maximum = float(current.max())
    eps = 2 * eps_previous + 2.0**-59 * (max_previous + eps_previous) + GAMMA / (1 - GAMMA) * maximum
    eps *= UP
    upper_parts, lower_parts = [], []
    least_denominator = math.inf
    for start in range(0, modulus, CHUNK):
        y = np.arange(start, min(modulus, start + CHUNK), dtype=np.int64)
        if n >= 2:
            y = y[y % 3 != 0]          # nonunit parents carry exactly zero mass for n >= 2
        fine = current[y]
        parent = previous[y % coarse]
        denominator_low = (parent - eps_previous) * DOWN
        least_denominator = min(least_denominator, float(denominator_low.min()))
        upper_parts.append(float(np.sum(((fine + eps) * UP)**2 * UP / denominator_low * UP)) * (1 + 2.0**-40))
        fine_low = np.maximum(fine - eps, 0.0) * DOWN
        lower_parts.append(float(np.sum(fine_low**2 * DOWN / ((parent + eps_previous) * UP) * DOWN)) * (1 - 2.0**-40))
    if least_denominator <= 0:
        failures.append(f'level {n}: a parent density is not separated from zero')
    upper = math.fsum(upper_parts) * (1 + 2.0**-40) / modulus - 1
    lower = math.fsum(lower_parts) * (1 - 2.0**-40) / modulus - 1
    results[n] = (lower, upper)
    line = f'level {n:2d}: J in [{lower:.12f}, {upper:.12f}]  eps {eps:.2e}  max rho {maximum:.4f}'
    if n in TABLE:
        bound = 2 / TABLE[n]
        kernel = KERNEL[n][0] / KERNEL[n][1]
        line += f'  2/p = {bound:.6f}  kernel upper {kernel:.12f}'
        if not upper < bound:
            failures.append(f'level {n}: J upper bound {upper} is not below 2/{TABLE[n]}')
        if not kernel >= lower:
            failures.append(f'level {n}: kernel upper bound {kernel} is below this lower bound {lower}')
    print(line, flush=True)
    previous, eps_previous, max_previous = current, eps, maximum

print('ok    J_h < 2/p_h for 3 <= h <= 17, and every kernel upper bound is at least this lower bound'
      if not failures else 'FAIL  ' + '; '.join(failures))
raise SystemExit(1 if failures else 0)
