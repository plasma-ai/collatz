"""Full value-target completion on a single actual V orbit.

The exact finite-deposit interval certifies clean ideal windows.  All pairs
retain the original seed and complete content.  V is an exclusion control,
not a Collatz realization.
"""

from .common import need
import math
from fractions import Fraction as Q
from flint import fmpq_mat, fmpz_mat
from .phase_lattice import phase
from .return_data import data, normalize, ideal
from .return_pairs import normalized_pair, report


def complete(D, L, m):
    total = len(D['vals']) - 1
    c_lo = Q(D['E'][total], D['P'][total])
    c_hi = c_lo + Q(2, 3) ** total
    Il = ideal(3, 1, c_lo, 450)
    Iu = ideal(3, 1, c_hi, 450)
    clean = [
        Il['Ob'][t] == Iu['Ob'][t] == L['O'][t]
        and Il['ub'][t] == Iu['ub'][t] == L['u'][t]
        for t in range(450)
    ]
    Ks = []
    for s in range(m + 2):
        h = phase(s)
        p = h.numerator
        k = 0
        while p > 1:
            p //= 3
            k += 1
        Ks.append(k)
    columns = {}
    for t in range(80, 400):
        if not all(clean[t : t + m + 2]):
            continue
        counts = [L['O'][t + s] - L['O'][t] for s in range(m + 2)]
        need(
            all((Ks[s] - counts[s] in (0, 1) for s in range(m + 2))),
            'all((Ks[s] - counts[s] in (0, 1) for s in range(m + 2)))',
        )
        col = tuple((3 ** (Ks[s] - counts[s]) * L['u'][t + s] for s in range(m + 2)))
        columns.setdefault(col, t)
    starts = list(columns.values())
    M = fmpz_mat([list(col) for col in columns])
    H, U = M.hnf(transform=True)
    r = m + 2
    need(M.rank() == r, 'M.rank() == r')
    B = fmpz_mat([[int(H[i, j]) for j in range(r)] for i in range(r)])
    inv = fmpq_mat(B).inv()
    coeff = [Q(str(inv[r - 1, j])) for j in range(r)]
    scalar = math.lcm(*(c.denominator for c in coeff))
    need(scalar in (1, 3), 'scalar in (1, 3)')
    gamma = [
        sum((int(scalar * coeff[i]) * int(U[i, j]) for i in range(r)))
        for j in range(len(starts))
    ]
    actual = [sum((g * int(M[j, s]) for j, g in enumerate(gamma))) for s in range(r)]
    need(actual == [0] * (r - 1) + [scalar], 'actual == [0] * (r - 1) + [scalar]')
    F0 = normalized_pair(D, L, starts, gamma)
    need(F0[2] == 0, 'F0[2] == 0')
    lam = [3 ** (Ks[-1] - (L['O'][t + m + 1] - L['O'][t])) for t in starts]
    F = normalized_pair(
        D, L, [t + m + 1 for t in starts], [g * l for g, l in zip(gamma, lam)]
    )
    need(F[2] == scalar, 'F[2] == scalar')
    need(F[0] == 3 ** Ks[-1] * F0[0], 'F[0] == 3 ** Ks[-1] * F0[0]')
    out = dict(
        m=m,
        starts=starts,
        coefficients=gamma,
        target_scalar=scalar,
        coefficient_l1=sum((abs(g) for g in gamma)),
        source_survives=bool(F0[0]),
        source=str(Q(F0[0], 2 ** max(starts))),
        all_windows_certified_ideal=True,
        image=report(*F, 1, max(starts) + m + 1),
    )
    need(
        2 ** out['image']['precision'] <= int(out['image']['height']),
        'exact V height comparison',
    )
    return out


def run():
    D = data('V', 1, 650)
    L = normalize(D)
    out = [complete(D, L, m) for m in [2, 4, 8, 12, 16]]
    return out
