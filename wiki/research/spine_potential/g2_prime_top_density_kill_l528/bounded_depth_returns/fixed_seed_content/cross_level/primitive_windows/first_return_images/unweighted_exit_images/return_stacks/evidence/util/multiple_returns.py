"""Complete finite unweighted images and paid support innovations.

The source, delayed zero constraints and all prices use original prefix
columns. The resulting HNF is a finite representation, not a supplier.
"""
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json
import sys
from integer_lattice import kernel, egcd, orbit
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form

def out(P, c, i):
    return tuple((sum((c[j] * P[j + i][a] for j in range(len(c)))) for a in (0, 1)))

def hnf(columns, dim):
    return hermite_normal_form(Matrix(dim, len(columns), lambda i, j: columns[j][i]))

def image(z, S, n):
    st, P, tape = orbit(z, S + n + 1)
    rows = [[int(2 ** (j + i) * st[j + i]) for j in range(S + 1)] for i in range(n)]
    K = kernel(rows, S + 1)
    vectors = []
    for v in K:
        root = out(P, v, 0)
        if not root[1] == -z * root[0]:
            raise AssertionError('exact arithmetic obligation failed at source line 32')
        if not all((sum((v[j] * 2 ** (j + i) * st[j + i] for j in range(S + 1))) == 0 for i in range(n))):
            raise AssertionError('exact arithmetic obligation failed at source line 33')
        F = out(P, v, n)
        if not root[0] % 2 == F[0] % 2:
            raise AssertionError('exact arithmetic obligation failed at source line 35')
        vectors.append((root[0], *F))
    H = hnf(vectors, 3)
    root_gcd = gcd(*(v[0] for v in vectors)) if vectors else 0
    return (st, P, tape, K, H, root_gcd)

def quality(F, z):
    g = gcd(*F)
    if not g or F[0] * z + F[1] == 0:
        return None
    value = (F[0] * z + F[1]) // g
    v = (abs(value) & -abs(value)).bit_length() - 1
    return str(Q(2 ** v, (abs(F[0]) + abs(F[1])) // g))

def main():
    rows = []
    innovations = []
    count = 0
    for z in (28, 38, 61356, 69026):
        for n in (1, 2, 3, 4):
            for S in range(n + 1, 19):
                st, P, tape, K, H, d = image(z, S, n)
                st1, P1, tape1, K1, H1, d1 = image(z, S + 1, n)
                h = 0
                lift = [0] * (S + 2)
                for v in K1:
                    hh, a, b = egcd(h, v[-1])
                    lift = [a * x + b * y for x, y in zip(lift, v)]
                    h = hh
                if not lift[-1] == h:
                    raise AssertionError('exact arithmetic obligation failed at source line 66')
                old = [(out(P, v, 0)[0], *out(P, v, n)) for v in K]
                F = out(P1, lift, n)
                root = out(P1, lift, 0)
                G = (root[0], *F)
                if not hnf(old + ([G] if h else []), 3) == H1:
                    raise AssertionError('exact arithmetic obligation failed at source line 73')
                if not d1 == gcd(d, root[0]):
                    raise AssertionError('exact arithmetic obligation failed at source line 74')
                count += 1
                if d != d1 or (z == 61356 and S in (4, 8, 12, 16)):
                    rec = dict(z=z, n=n, S=S, root_old=d, root_new=d1, root_row=root, innovation_order=h, innovation_vector=lift, innovation_F=F, price=sum(map(abs, lift)), content=gcd(*F), first_failure=F[0] * z + F[1], Q=quality(F, z), joint_image=H1.tolist(), tape=tape1)
                    innovations.append(rec)
                if z == 61356 and S in (4, 8, 12, 16):
                    rows.append(dict(z=z, n=n, S=S, root_conductor=d, rank=H.cols, H=H.tolist(), C_runs_max=max(map(len, tape.split('E')))))
    owner = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
    sys.path.insert(0, str(owner))
    from delayed_image import canonical
    from long_delay import circuit
    from first_return import pairs, form
    same = []
    z, e, K, w = (38, 1, 3, 8)
    pr = pairs(z, 9)
    for n in (1, 2):
        base, d, J = canonical(e, K, w, n)
        U = form(base, pr, n)[0] // 3
        ell = abs(J) // gcd(abs(J), -9)
        lam = 3 * ell
        u, tau = (ell, -9 * ell // J)
        alpha = (tau * U - u) // 2
        cc = [tau * a + alpha * b for a, b in zip(base, circuit(e, K, n))]
        F = form(cc, pr, n)
        if not F == (lam, 26 * lam):
            raise AssertionError('exact arithmetic obligation failed at source line 107')
        if not gcd(*F) == lam:
            raise AssertionError('exact arithmetic obligation failed at source line 108')
        if not all((form(cc, pr, i)[0] * z + form(cc, pr, i)[1] == 0 for i in range(n))):
            raise AssertionError('exact arithmetic obligation failed at source line 109')
        same.append(dict(n=n, d=d, J=J, c=cc, price=sum(map(abs, cc)), F=F, content=lam, primitive=[1, 26], Q=quality(F, z)))
    dest = Path(sys.argv[1])
    dest.write_text(json.dumps(dict(complete_extensions=count, sample_images=rows, innovations=innovations, same_direction=same), indent=2, default=int) + '\n')
    print(json.dumps(dict(complete_extensions=count, sample_images=rows, same_direction=same, innovations_retained=len(innovations)), indent=2, default=int))
if __name__ == '__main__':
    main()
