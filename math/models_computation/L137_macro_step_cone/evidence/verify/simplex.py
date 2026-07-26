"""Exact-rational Phase-I simplex (Bland's rule) with Farkas duals.

Independent implementation for the MS-boundary verification, written
before reading any author evidence code. Decides feasibility of

    { A x >= b,  x >= 0 }        (A: m x n over Fraction)

returning ("SAT", x) with an exact feasible point, or ("UNSAT", y) with
an exact Farkas dual: y >= 0, y^T A <= 0 componentwise, y^T b > 0 —
so any feasible x >= 0 would give 0 < y^T b <= y^T (A x) <= 0.

check_farkas / check_point are independent verifiers (plain exact
arithmetic, no simplex).
"""

from fractions import Fraction

F0 = Fraction(0)
F1 = Fraction(1)


def solve(A, b):
    """Feasibility of {A x >= b, x >= 0}. A: list of rows, b: list."""
    m = len(A)
    n = len(A[0]) if m else 0
    # Equality form: for each row i, A_i x - s_i = b_i (s_i >= 0).
    # Normalize RHS >= 0 by flipping rows with b_i < 0.
    # Artificials only on rows with (normalized) RHS > 0 and no natural
    # basic variable: after flipping, rows with original b_i < 0 have
    # surplus coefficient +1 -> surplus is a natural basic variable.
    # Rows with b_i > 0 need an artificial. Rows with b_i == 0 use the
    # surplus (coefficient -1, RHS 0 -> basic at value 0 is fine after
    # sign flip of the row: -A_i x + s_i = 0).
    #
    # Column layout: [x (n)] [s (m)] [artificials (k)]
    flip = [bi < 0 for bi in b]
    art_rows = [i for i in range(m) if b[i] > 0]
    k = len(art_rows)
    art_col = {}
    for idx, i in enumerate(art_rows):
        art_col[i] = n + m + idx
    ncols = n + m + k

    # Build tableau rows: T[i] = coefficients, rhs[i]
    T = []
    rhs = []
    basis = []
    for i in range(m):
        row = [F0] * ncols
        sign = -1 if flip[i] else 1
        for jc in range(n):
            row[jc] = Fraction(A[i][jc]) * sign
        # surplus: A_i x - s_i = b_i ; flipped: -A_i x + s_i = -b_i
        row[n + i] = F1 if flip[i] else -F1
        r = Fraction(b[i]) * sign
        if b[i] > 0:
            row[art_col[i]] = F1
            basis.append(art_col[i])
        elif b[i] < 0:
            basis.append(n + i)  # surplus basic at value -b_i > 0
        else:
            # b_i == 0: flip row so surplus has +1 and can be basic at 0
            for jc in range(ncols):
                row[jc] = -row[jc]
            row[n + i] = F1
            basis.append(n + i)
        T.append(row)
        rhs.append(abs(r))

    # Phase-I objective: minimize sum of artificials.
    # Reduced-cost row: z[j] = c[j] - sum over basic rows of c_B * T[i][j]
    c = [F0] * ncols
    for i in art_rows:
        c[art_col[i]] = F1
    z = list(c)
    zval = F0
    for i in range(m):
        if c[basis[i]] != 0:
            coef = c[basis[i]]
            for jc in range(ncols):
                z[jc] -= coef * T[i][jc]
            zval -= coef * rhs[i]
    # invariant: minimize c x ; current objective = -zval

    while True:
        # Bland: entering = smallest index with z[j] < 0
        enter = -1
        for jc in range(ncols):
            if z[jc] < 0:
                enter = jc
                break
        if enter == -1:
            break
        # ratio test, Bland tie-break on smallest basis var index
        leave = -1
        best = None
        for i in range(m):
            if T[i][enter] > 0:
                ratio = rhs[i] / T[i][enter]
                if best is None or ratio < best or (
                    ratio == best and basis[i] < basis[leave]
                ):
                    best = ratio
                    leave = i
        if leave == -1:
            # Phase-I objective unbounded below: impossible (>= 0), so
            # this cannot happen on a well-formed instance.
            raise RuntimeError("phase-I unbounded — malformed instance")
        # pivot
        piv = T[leave][enter]
        T[leave] = [v / piv for v in T[leave]]
        rhs[leave] = rhs[leave] / piv
        for i in range(m):
            if i != leave and T[i][enter] != 0:
                f = T[i][enter]
                Ti, Tl = T[i], T[leave]
                T[i] = [Ti[jc] - f * Tl[jc] for jc in range(ncols)]
                rhs[i] = rhs[i] - f * rhs[leave]
        if z[enter] != 0:
            f = z[enter]
            Tl = T[leave]
            for jc in range(ncols):
                z[jc] -= f * Tl[jc]
            zval -= f * rhs[leave]
        basis[leave] = enter

    opt = -zval  # optimal sum of artificials
    if opt == 0:
        # feasible: read x
        x = [F0] * n
        for i in range(m):
            if basis[i] < n:
                x[basis[i]] = rhs[i]
        return "SAT", x
    # Infeasible: Farkas multipliers. With simplex multipliers
    # y'^T = c_B^T B^{-1} and reduced costs z[j] = c[j] - y'^T col(j):
    # row i's surplus column is coef_i * e_i with c = 0 and
    # coef_i = -sign_i (sign_i = -1 iff the row was flipped, including
    # the b == 0 normalization), so z[s_i] = sign_i * y'_i. The Farkas
    # vector for the ORIGINAL orientation is y_i = sign_i * y'_i, hence
    # uniformly y_i = z[n + i]; z >= 0 at optimum gives y >= 0, the
    # x-column optimality gives y^T A <= 0, and y^T b = opt > 0.
    y = [z[n + i] for i in range(m)]
    return "UNSAT", y


def check_point(A, b, x):
    """Exact check that x >= 0 and A x >= b."""
    if any(v < 0 for v in x):
        return False
    for row, bi in zip(A, b):
        s = sum((c * v for c, v in zip(row, x)), F0)
        if s < bi:
            return False
    return True


def check_farkas(A, b, y):
    """Exact check: y >= 0, y^T A <= 0 componentwise, y^T b > 0."""
    m = len(A)
    n = len(A[0]) if m else 0
    if any(v < 0 for v in y):
        return False
    for jc in range(n):
        s = sum((y[i] * A[i][jc] for i in range(m)), F0)
        if s > 0:
            return False
    return sum((y[i] * b[i] for i in range(m)), F0) > 0
