"""Exact finite kernel tests with complete source and endpoint checks; no asymptotic inference from samples."""
from kernel_common import require, kernel_basis, original, hankel_det
import math, random
from flint import fmpz_mat

def run():
    out = []
    for p, q, v0 in [(9, 8, 1), (9, 8, 5), (3, 2, 1)]:
        for M in [12, 20, 28]:
            J = 2 * M
            t = []
            Z = []
            z = v0
            for i in range(J + M):
                Z.append(z)
                e = -p * z % q
                t.append(e)
                z = (p * z + (p - q) * e) // q
            A = fmpz_mat([[t[i + j] for j in range(J)] for i in range(M)])
            if not hankel_det(t, M + 1):
                continue
            B = kernel_basis(t, M, J, p, q)
            require(len(B) == J - A.rank(), 'len(B) == J - A.rank()')
            short = [c for c in B if (v0 + q - 1) * sum((abs(c[j]) * p ** j * q ** (J - 1 - j) for j in range(J))) <= q ** (M + J - 1)]
            ev = [sum((c[j] * Z[j] for j in range(J))) for c in B]
            require(all((s % q ** M == 0 for s in ev)), 'all((s % q ** M == 0 for s in ev))')
            require(all((sum((c[j] * Z[j] for j in range(J))) == 0 for c in short)), 'all((sum((c[j] * Z[j] for j in range(J))) == 0 for c in short))')
            C = fmpz_mat([[int(A[i, j]) for j in range(J)] for i in range(M)] + short)
            N, nu = C.nullspace()
            equal = False
            if nu == 1:
                rr = [int(N[j, 0]) for j in range(J)]
                g = math.gcd(*rr)
                rr = [x // g for x in rr]
                F = A * A.transpose()
                zcol = fmpz_mat([[x] for x in Z[:J]])
                coef = F.solve(A * zcol)
                proj = [zcol[j, 0] - sum((A[i, j] * coef[i, 0] for i in range(M))) for j in range(J)]
                i0 = next((i for i in range(J) if rr[i]))
                scale = proj[i0] / rr[i0]
                equal = all((proj[j] == scale * rr[j] for j in range(J)))
                require(equal, 'equal')
            out.append({'p': p, 'q': q, 'v0': v0, 'M': M, 'kernel_rank': len(B), 'forced_short_rank': len(short), 'zero_evaluation_rank': sum((s == 0 for s in ev)), 'remaining_dimension': nu, 'dual_is_projected_Z': equal})
    count = 0
    for M in range(1, 5):
        J = M + 2
        length = M + J - 1
        for bits in range(1 << length):
            t = [bits >> i & 1 for i in range(length)]
            if not hankel_det(t, M + 1):
                continue
            for p, q, r in [(9, 8, 0), (243, 128, 106), (2187, 2048, 0), (3, 2, 0)]:
                v, Z = original(p, q, r, t)
                A = fmpz_mat([[t[i + j] for j in range(J)] for i in range(M)])
                N, nu = A.nullspace()
                sums = []
                for k in range(nu):
                    c = [int(N[j, k]) for j in range(J)]
                    s = sum((c[j] * Z[j] for j in range(J)))
                    sums.append(s)
                    require(s % q ** M == 0, 's % q ** M == 0')
                    if (Z[0] + 1) * sum((abs(c[j]) * p ** j * q ** (J - 1 - j) for j in range(J))) <= q ** (M + J - 1):
                        require(s == 0, 's == 0')
                require(any((s != 0 for s in sums)), 'any((s != 0 for s in sums))')
                count += 1
    return {'dual': out, 'KR_exact_cases': count}
