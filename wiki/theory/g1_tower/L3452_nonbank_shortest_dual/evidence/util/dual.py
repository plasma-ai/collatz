import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq_mat, fmpz_mat

sys.set_int_max_str_digits(0)
from .series import binary_series, series, sparse_control

ROOT = Path(__file__).resolve().parents[1] / 'assets'

CHECKER = None


def check(condition, label):
    if CHECKER is not None:
        CHECKER.check(label, bool(condition))
    if not condition:
        raise ArithmeticError(label)


def dual_checks():
    out = []
    for name in (
        'dual_binary_160_289_16.json',
        'dual_binary_320_577_32.json',
        'dual_sparse_ctl_80_145_8.json',
    ):
        d = json.loads((ROOT / name).read_text())
        s = json.loads((ROOT / d['source']).read_text())
        D, L, J = (d['D'], d['L'], d['J'])
        cs = (
            sparse_control(L + D) if d['kind'] == 'sparse_ctl' else binary_series(L + D)
        )
        qs = s['cover_basis_Q']
        weights = [2**j * 3 ** (D - j) for j in range(D + 1)]
        for q in qs:
            check(all((q[j] == 0 for j in range(J + 1))), 'homogeneous restriction')
            check(
                all(
                    (
                        sum((q[j] * cs[n - j] for j in range(D + 1))) == 0
                        for n in range(D + 1, L)
                    )
                ),
                'primal membership',
            )
        constraints = fmpz_mat(
            [[cs[n - j] for j in range(J + 1, D + 1)] for n in range(D + 1, L)]
        )
        check(
            D - J - constraints.rank() == len(qs), 'full homogeneous rational dimension'
        )
        primitive = fmpz_mat([q[J + 1 :] for q in qs]).transpose().hnf()
        nonzero = [row for row in primitive.tolist() if any(row)]
        check(
            abs(int(fmpz_mat(nonzero).det())) == 1,
            'full homogeneous integer saturation',
        )
        B = fmpq_mat([[a * w for a, w in zip(q, weights)] for q in qs])
        inv = (B * B.transpose()).inv()
        U = fmpz_mat(d['dual_transform'])
        check(abs(int(U.det())) == 1, 'dual transform is unimodular')
        DU = fmpq_mat(U) * inv * fmpq_mat(U).transpose()
        E = DU.tolist()
        lower = []
        for k in range(DU.nrows()):
            a = E[k][k]
            check(a > 0, 'positive dual Gram pivot')
            lower.append(a)
            for i in range(k + 1, DU.nrows()):
                for j in range(k + 1, DU.nrows()):
                    E[i][j] -= E[i][k] * E[k][j] / a
        si = d['dual_shortest_index']
        check(
            (min(lower) == DU[si, si]) == d['shortest_certified'],
            'exact shortest claim',
        )
        v = [int(U[si, j]) for j in range(U.ncols())]
        ev = [[int(a) for a in row] for row in d['evaluations']]
        actual_evaluations = []
        for q in qs:
            p = [sum(q[j] * cs[n - j] for j in range(n + 1)) for n in range(D + 1)]
            actual_evaluations.append(
                [sum(a * w for a, w in zip(pol, weights)) for pol in (p, q)]
            )
        check(
            ev == actual_evaluations,
            'bank subspace uses the actual two evaluation columns',
        )
        target_q = s['Q']
        check(
            target_q[0] == s['constant']
            and all(target_q[j] == 0 for j in range(1, J + 1)),
            'actual affine target restrictions',
        )
        check(
            all(
                sum(target_q[j] * cs[n - j] for j in range(D + 1)) == 0
                for n in range(D + 1, L)
            ),
            'actual affine target contact',
        )
        if d['kind'] == 'sparse_ctl':
            check(s['constant'] == 3, 'control phase concerns the constant-three coset')
        check(
            fmpz_mat([row + [a] for row, a in zip(ev, v)]).rank() == 3,
            'non-bank rank witness',
        )
        hh, tt = fmpz_mat(ev).hnf(transform=True)
        piv = [i for i in range(hh.nrows()) if any((hh[i, j] for j in range(2)))]
        ti = tt.inv()
        canonical = fmpz_mat([[int(ti[i, j]) for i in range(ti.nrows())] for j in piv])
        bank = fmpz_mat(d['bank_reduced_basis'])
        check(bank.hnf() == canonical.hnf(), 'bank subspace saturated lattice')
        BG = fmpq_mat(bank) * inv * fmpq_mat(bank).transpose()
        check(
            BG[0, 0] <= BG[1, 1] and 2 * abs(BG[0, 1]) <= BG[0, 0],
            'rank-two Gauss shortest certificate',
        )
        check(BG[0, 0] > DU[si, si], 'all bank-type vectors longer than found vector')
        z = fmpq_mat([v]) * inv * B
        target = [a * w for a, w in zip(s['Q'], weights)]
        phase = sum((z[0, j] * target[j] for j in range(D + 1)))
        denominator = int(phase.denominator)
        residue = int(phase.numerator) % denominator
        distance = F(min(residue, denominator - residue), denominator)
        sup = max(
            (
                F(int(z[0, j].numerator), int(z[0, j].denominator)) * 3**D
                if z[0, j] >= 0
                else -F(int(z[0, j].numerator), int(z[0, j].denominator)) * 3**D
                for j in range(D + 1)
            )
        )
        bound = distance / sup
        if d['kind'] == 'sparse_ctl':
            check(bound > 2**192, 'control universal phase obstruction')
        out.append(
            dict(
                file=name,
                exact_shortest=d['shortest_certified'],
                nonbank=True,
                phase_bound_exceeds_h=bound > s['constant'],
            )
        )
    return out
