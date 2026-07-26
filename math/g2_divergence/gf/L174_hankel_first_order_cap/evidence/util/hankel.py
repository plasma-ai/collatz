"""Exact Hankel-determinant machinery for orbit generating functions.

For an integer sequence a_0, a_1, ... the shifted Hankel matrix is
H_m^(N) = (a_{N+i+j})_{0<=i,j<m}; D_m^(N) = det H_m^(N) (exact int).
Kronecker: F(z) = sum a_k z^k is rational  <=>  the Hankel rank is
finite  <=>  D_m^(N) = 0 for all large m, N.

All determinant/rank arithmetic is exact (int / fractions.Fraction);
floats appear only in display strings and labeled proxies.

Node: main.collatz.gf1 (approach family F8 genfun_divergence).
Rerun: python3 hankel.py  (self-test), or import as a module.
"""

from fractions import Fraction


def hankel_matrix(seq, m, N=0):
    """H_m^(N) = (seq[N+i+j])_{0<=i,j<m}; needs len(seq) >= N + 2m - 1."""
    assert len(seq) >= N + 2 * m - 1, "sequence too short for this window"
    return [[seq[N + i + j] for j in range(m)] for i in range(m)]


def det_exact(mat):
    """Exact integer determinant via fraction-free Bareiss with row
    pivoting (sign tracked). Returns an int; 0 on singular input."""
    m = len(mat)
    if m == 0:
        return 1
    a = [row[:] for row in mat]
    sign = 1
    prev = 1
    for k in range(m - 1):
        # pivot: first nonzero entry in column k at row >= k
        piv = next((r for r in range(k, m) if a[r][k] != 0), None)
        if piv is None:
            return 0
        if piv != k:
            a[k], a[piv] = a[piv], a[k]
            sign = -sign
        for i in range(k + 1, m):
            for j in range(k + 1, m):
                a[i][j] = (a[i][j] * a[k][k] - a[i][k] * a[k][j]) // prev
            a[i][k] = 0
        prev = a[k][k]
    return sign * a[m - 1][m - 1]


def v2(n):
    """2-adic valuation of a nonzero int; None for n = 0 (v_2 = +inf)."""
    if n == 0:
        return None
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def rank_exact(mat):
    """Exact rank over Q (Gaussian elimination on Fractions)."""
    if not mat:
        return 0
    a = [[Fraction(x) for x in row] for row in mat]
    rows, cols = len(a), len(a[0])
    rank, r = 0, 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if a[i][c] != 0), None)
        if piv is None:
            continue
        a[r], a[piv] = a[piv], a[r]
        for i in range(r + 1, rows):
            if a[i][c] != 0:
                f = a[i][c] / a[r][c]
                for j in range(c, cols):
                    a[i][j] -= f * a[r][j]
        r += 1
        rank += 1
        if r == rows:
            break
    return rank


def det_profile(seq, m_max, N=0):
    """[(m, D_m^(N)) for m = 1..m_max] -- each det exact."""
    return [(m, det_exact(hankel_matrix(seq, m, N))) for m in
            range(1, m_max + 1)]


def hankel_rank_window(seq, m, N=0):
    """Exact rank of H_m^(N) -- the Kronecker rank restricted to the
    window [N, N + 2m - 2]; stabilizes at the true Hankel rank for
    eventually periodic sequences once the window covers preperiod +
    period (T0.8 lemma: rank = s + deg Q_red; cited, re-verified
    empirically in the self-test, not re-derived)."""
    return rank_exact(hankel_matrix(seq, m, N))


def rank_f2(mat):
    """Rank of an integer matrix mod 2 (Gaussian elimination over F_2).
    For a Hankel window this is the F_2 linear-complexity rank of the
    PARITY word (entries mod 2 = parities), and Smith normal form over
    Z_2 gives the first-order valuation certificate
    v_2(det) >= m - rank_f2 (each even elementary divisor >= one 2)."""
    a = [[x & 1 for x in row] for row in mat]
    rows = [r for r in a if any(r)]
    rank, r = 0, 0
    cols = len(mat[0]) if mat else 0
    a = rows
    for c in range(cols):
        piv = next((i for i in range(r, len(a)) if a[i][c]), None)
        if piv is None:
            continue
        a[r], a[piv] = a[piv], a[r]
        for i in range(r + 1, len(a)):
            if a[i][c]:
                a[i] = [x ^ y for x, y in zip(a[i], a[r])]
        r += 1
        rank += 1
        if r == len(a):
            break
    return rank


def sparsify_op(mat):
    """One even-step annihilation column op: d_j = 2 c_{j+1} - c_j for
    j = 0..m-2, d_{m-1} = c_{m-1}. The transform matrix is lower
    bidiagonal with diagonal (-1, ..., -1, 1) and 2's below, so
    |det| is UNCHANGED (op is unimodular up to sign: det factor
    (-1)^(m-1)). Returns the transformed matrix (row-major)."""
    m = len(mat)
    return [[2 * row[j + 1] - row[j] if j < m - 1 else row[m - 1]
             for j in range(m)] for row in mat]


if __name__ == "__main__":
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent
                           / "harness"))
    from orbits import orbit

    # det: 2x2 and a known 3x3
    assert det_exact([[1, 2], [3, 4]]) == -2
    assert det_exact([[2, 0, 1], [1, 1, 0], [0, 3, 1]]) == 5
    assert det_exact([[0, 1], [1, 0]]) == -1        # pivoting path
    assert v2(40) == 3 and v2(-40) == 3 and v2(7) == 0 and v2(0) is None

    # sparsify_op preserves |det| (unimodularity, E2 of the it2 plan)
    mat = hankel_matrix(orbit(27, 30), 5, 2)
    assert abs(det_exact(sparsify_op(mat))) == abs(det_exact(mat))

    # Kronecker collapse on the trivial 3x+1 cycle orbit of 1 (1,4,2,...)
    seq = orbit(1, 40)
    prof = det_profile(seq, 8)
    assert prof[0][1] != 0 and all(d == 0 for m, d in prof if m >= 4)
    assert hankel_rank_window(seq, 10) == 3   # rank = period 3, no preperiod

    # sparsified entries: 5a+2 at odd C-steps (odd values), 0 at even
    vals = orbit(27, 20)
    sp = sparsify_op(hankel_matrix(vals, 4, 0))
    for i in range(4):
        for j in range(3):
            s = i + j
            expect = 5 * vals[s] + 2 if vals[s] % 2 else 0
            assert sp[i][j] == expect
            if vals[s] % 2:
                assert sp[i][j] % 2 == 1   # survivors are ODD

    # Smith certificate: v_2(det) >= m - rank_f2, on a batch of windows
    vals = orbit(7, 60, 5, 1)
    for m, N in [(4, 0), (6, 1), (8, 2), (10, 0), (12, 3)]:
        mat = hankel_matrix(vals, m, N)
        d, r2 = det_exact(mat), rank_f2(mat)
        vd = v2(d)
        assert vd is None or vd >= m - r2
    assert rank_f2([[2, 4], [6, 8]]) == 0 and rank_f2([[1, 1], [1, 1]]) == 1
    print("hankel.py smoke OK")
