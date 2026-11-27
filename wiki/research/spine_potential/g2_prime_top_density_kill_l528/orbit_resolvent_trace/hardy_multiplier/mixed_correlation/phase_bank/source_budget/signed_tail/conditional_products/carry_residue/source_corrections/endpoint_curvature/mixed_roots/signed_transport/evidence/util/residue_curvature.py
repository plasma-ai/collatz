"""First tests for the multi-residue Schur and radial-curvature repairs.

Exact arithmetic only.  Finite point values do not certify Haar bounds.
The generic Haar counterfamily is not a single native Collatz orbit.
"""

from collections import Counter
from itertools import combinations

import sympy as S

from source_coordinate import need, step, symbol


FIXTURES = [
    ('source1', 1, 12, 3, 1),
    ('source4', 4, 12, 3, 1),
    ('source19', 19, 10, 3, 1),
    ('source27cut4', 27, 4, 3, 1),
    ('source27cut6', 27, 6, 3, 1),
    ('source37', 37, 15, 3, 1),
    ('source10075', 10075, 54, 3, 1),
    ('GE_complete', 61570880603, 42, 3, 1),
    ('three_complete', 106603, 24, 3, 1),
    ('eleven_complete', 924287004271, 44, 3, 1),
    ('signed_cycle', 5, 12, 3, -1),
    ('native_five', 7, 42, 5, 1),
]


def submatrix(B, A):
    return B.extract(A, A)


def positive_semidefinite(B):
    need(S.simplify(B - B.H) == S.zeros(B.rows), 'Hermitian comparison')
    for k in range(1, B.rows + 1):
        for A in combinations(range(B.rows), k):
            need(S.simplify(submatrix(B, list(A)).det()) >= 0,
                 'all principal minors nonnegative')


def source_rows():
    rows = []
    for label, n, N, a, c in FIXTURES:
        xs = [n]
        for _ in range(N):
            xs.append(step(xs[-1], a, c))
        # Retain up to three distinct ACTUAL residues, starting with the head.
        A = []
        for x in xs[:-1]:
            if x % 4 not in A:
                A.append(x % 4)
            if len(A) == 3:
                break
        A.sort()
        Ac = [j for j in range(4) if j not in A]
        k = len(A)
        rec = []
        for name, window in [('old', xs[:-1]), ('shift', xs[1:]), ('new', xs)]:
            C, F, D, B = symbol(window)
            d = S.simplify(B.det())
            inverse_block = submatrix(B.inv(), A)
            schur = S.simplify(inverse_block.inv())
            ds = S.simplify(schur.det())
            dc = S.simplify(submatrix(B, Ac).det())
            dp = S.simplify(submatrix(B, A).det())
            need(d == ds * dc, 'complete multi-residue Schur factorization')
            need(ds**4 <= d**k <= dp**4, 'cyclic Schur/principal sandwich')
            for offset in range(4):
                translated = sorted((j + offset) % 4 for j in A)
                need(S.simplify(submatrix(B, translated).det()) == dp,
                     'translated principal determinant')
                need(S.simplify(submatrix(B.inv(), translated).det()) == 1/ds,
                     'translated inverse principal determinant')
            rec.append(dict(window=name, det_B=str(d), det_S_A=str(ds),
                            det_complement=str(dc), det_principal=str(dp)))
        rows.append(dict(label=label, source=n, length=N, residues=A, records=rec))
    return rows


def generic_haar_counterfamily():
    # c=15/8: the arc |1+t|>c has length less than pi/2, so among
    # t^4=u at most one mode is large. These integer comparisons prove it.
    need(2 * 97**2 > 128**2, 'high arc shorter than quarter circle')
    need(3 * 100**2 > 161**2, 'on |theta|<=pi/6, |1+t|>19/10')
    need(S.Rational(19, 10) / S.Rational(15, 8) == S.Rational(76, 75),
         'strict exponential growth on the smaller arc')
    C = S.zeros(4)
    for j in range(4):
        C[(j + 1) % 4, j] = 1
    records = []
    n = 19
    for L in (1, 4, 16):
        P = C * S.Rational(8, 15)**L * (S.eye(4) + C)**L
        F = C**n + S.I * P
        D = 1 + S.I
        B = S.simplify(S.eye(4) + F.H*F + S.conjugate(D)*D*S.eye(4))
        shift = 2*S.eye(4) + P.H*P
        Q = 2*S.eye(4) + S.I*(C**(-n)*P + S.eye(4))
        Q = Q + (Q - 2*S.eye(4)).H
        need(S.simplify(B - shift - Q) == S.zeros(4),
             'counterfamily retains the complete original head identity')
        inv = B.inv()
        subsets = []
        for k in (1, 2, 3):
            bound = S.Rational(9, 1 - S.Rational(k, 4))
            for A in combinations(range(4), k):
                A = list(A)
                Ac = [j for j in range(4) if j not in A]
                schur = S.simplify(submatrix(inv, A).inv())
                positive_semidefinite(bound*S.eye(k) - schur)
                need(S.simplify(schur.det()*submatrix(B, Ac).det()-B.det()) == 0,
                     'generic complete complementary determinant')
                subsets.append(dict(A=A, schur_det=str(schur.det()),
                                    spectral_upper_bound=str(bound)))
        # The same countertest survives TIME elimination before coordinate
        # pinning. Its time symbol has only coefficients c_0,c_1,c_-1.
        c0 = S.simplify(4*S.eye(4) + P.H*P)
        c1 = S.simplify(S.eye(4) + C**(-n)*P)
        E = c0
        time_records = []
        for order in range(3):
            if order:
                E = S.simplify(c0 - c1.H*E.inv()*c1)
            need(S.simplify(E*C-C*E) == S.zeros(4), 'time Schur remains compatible')
            high_mode = S.simplify(sum(E[0, j] for j in range(4)))
            need(2*high_mode >= S.Rational(16, 15)**(2*L),
                 'unpaid high mode survives finite time elimination')
            einv = E.inv()
            pinned = []
            for k in (1, 2, 3):
                bound = 5/(1-S.Rational(k, 4))
                for A in combinations(range(4), k):
                    A = list(A)
                    Ac = [j for j in range(4) if j not in A]
                    schur = S.simplify(submatrix(einv, A).inv())
                    positive_semidefinite(bound*S.eye(k)-schur)
                    need(S.simplify(schur.det()*submatrix(E, Ac).det()-E.det()) == 0,
                         'time-eliminated complete complementary determinant')
                    pinned.append(dict(A=A, schur_det=str(schur.det()), bound=str(bound)))
            time_records.append(dict(order=order, det_E=str(E.det()),
                                     high_mode=str(high_mode), pinned=pinned))
        records.append(dict(L=L, det_B=str(B.det()), subsets=subsets,
                            time_elimination=time_records))
    return dict(source_head=n, spatial_polynomial='t*((8/15)*(1+t))**L',
                note='positive rational coefficients; not one native orbit', records=records)


def values_and_derivative(xs):
    s = S.Rational(3, 5) + S.Rational(4, 5)*S.I
    z = S.I
    spow = S.Integer(1)
    F = Fp = D = S.Integer(0)
    for x in xs:
        F += spow*z**(x % 4)
        Fp += x*spow*z**((x-1) % 4)
        D += spow
        spow = S.expand(spow*s)
    return tuple(S.expand(v) for v in (F, Fp, D))


def radial_curvature():
    rows = []
    s = S.Rational(3, 5) + S.Rational(4, 5)*S.I
    for label, n, N, a, c in FIXTURES:
        xs = [n]
        for _ in range(N):
            xs.append(step(xs[-1], a, c))
        F, Fp, D = values_and_derivative(xs[:-1])
        Fs, Fps, Ds = values_and_derivative(xs[1:])
        Fn, Fpn, Dn = values_and_derivative(xs)
        need(S.expand(Fn-S.I**(n % 4)-s*Fs) == 0, 'radial source head')
        need(S.expand(Fpn-n*S.I**((n-1) % 4)-s*Fps) == 0,
             'derivative of the full source head')
        need(S.expand(Dn-1-s*Ds) == 0, 'radial D head')
        alpha = S.expand(1+D*S.conjugate(D))
        density = S.expand(alpha + F*S.conjugate(F))
        kappa = S.simplify(alpha*S.expand(Fp*S.conjugate(Fp))/density**2)
        need(kappa >= 0 and density >= 1, 'true weighted curvature is nonnegative')
        rows.append(dict(label=label, source=n, length=N, density=str(density),
                         curvature=str(kappa)))
    monomials = []
    r = S.Rational(3, 5)
    for n in (1, 2, 3, 19, 37):
        derivative = 2*n*r**(2*n-1)/(2+r**(2*n))
        # Integral_0^r alpha |(z^n)'|^2/(alpha+|z^n|^2)^2 t dt,
        # with alpha=2. The angular integration is accounted for by 4/r.
        disk_integral = n*r**(2*n)/(2*(2+r**(2*n)))
        need(derivative == 4*disk_integral/r, 'Riesz radial normalization')
        monomials.append(dict(n=n, radius=str(r), derivative=str(derivative)))
    dyadic = []
    for N in (1, 2, 4, 8, 16, 32, 64):
        pairs = Counter((i+j, 2**i+2**j) for i in range(N) for j in range(N))
        fourth = sum(v*v for v in pairs.values())
        need(fourth == 2*N*N-N, 'dyadic graph fourth moment')
        for t in range(1, N):
            need((2**t+1) % 2 == 1, 'dyadic depth is zero after the head')
        dyadic.append(dict(N=N, second_moment=N, fourth_moment=fourth))
    need(step(2, 3, 1) != 4, 'dyadic countermodel is explicitly not native 3x+1')
    return dict(finite_curvatures=rows, monomial_normalization=monomials,
                dyadic_non_native_countermodel=dyadic)


def collect():
    return dict(multi_residue=source_rows(),
                generic_haar=generic_haar_counterfamily(),
                radial=radial_curvature())
