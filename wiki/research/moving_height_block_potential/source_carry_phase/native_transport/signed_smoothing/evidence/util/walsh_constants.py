"""Exact constants for a CONDITIONAL native Walsh payment theorem."""
from pathlib import Path
from fractions import Fraction as F
import sys, json
from shared import OUT, need
from moment_norm import q, r, lam, a
from log_bounds import ln_bounds
s = F(33, 64)
l2, u2 = ln_bounds(F(2), 30)
l3, u3 = ln_bounds(F(3), 30)
Z = F(491, 200)
lz, uz = ln_bounds(Z, 30)
need(s * u3 * u3 / l2 < lz, 'exact obligation: s * u3 * u3 / l2 < lz')
need(a[1] < 1 and Z / r[0] < F(7, 4), 'exact obligation: a[1] < 1 and Z / r[0] < F(7, 4)')
gamma2_upper = (1 + Z * Z) / (r[0] ** 2 * 4 * lam[0] ** 4)
need(gamma2_upper < F(199, 200) ** 2, 'exact obligation: gamma2_upper < F(199, 200) ** 2')
h = 4200
need(14 * (2 * h + 3) * (h + 1) * 199 ** h < 200 ** h, 'exact obligation: 14 * (2 * h + 3) * (h + 1) * 199 ** h < 200 ** h')
need(F((2 * h + 5) * (h + 2), (2 * h + 3) * (h + 1)) * F(199, 200) < 1, 'exact obligation: F((2 * h + 5) * (h + 2), (2 * h + 3) * (h + 1)) * F(199, 200) < 1')
out = dict(z_upper=str(Z), gamma_upper='199/200', h0=h, ratio_upper_at_h0=float(F(14 * (2 * h + 3) * (h + 1)) * F(199, 200) ** h), hypothesis='For each actual label (t,A,H), each nonempty T in [H], F_l(T)^2 <= 4*h*n_l.', conclusion='Under the hypothesis at each h>=4200, P_p < L_p. The hypothesis is NOT proved.')
(OUT / 'walsh_constants.json').write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=2))
