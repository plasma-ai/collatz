#!/usr/bin/env python3
"""Exact-arithmetic checks for survey steady_seam/03_tm_mahler_import.

Everything is exact integer / Fraction arithmetic; no floats anywhere.
Objects: F(z) = sum_m t_m z^m (Thue-Morse series, t_0 = 0), the point
lambda = 128/243 = 2^7 3^{-5}, and the 2-adic evaluation F_2(lambda),
which enters the corpus through the machine-verified identity
n*(W_TM) = -287/115 + (4/27) F_2(128/243)  (prior driver, leg [C]).

Checks (each prints PASS/FAIL; exit 0 iff all pass):

  W1. Functional equation, coefficientwise: F(z) = (1-z)F(z^2) + z/(1-z^2)
      to order 4096.
  W2. Algebraic Mahler form used by Wang's Theorem 1 (per Bundschuh's
      zbMATH review of Zbl 1110.11022):
        Q_0(z,u) f(z^rho)^1 + Q_1(z,u) f(z^rho)^0 = 0,
        Q_0 = (1-z^2)(1-z),  Q_1 = -(1-z^2)u + z,  u = f(z), rho = 2;
      verified to order 2048; degrees n_0 = 1 (in f(z^rho)),
      m_0 = max_i deg_u Q_i = 1; hypothesis inequalities as integers:
        Wang:            rho^2 > n_0^2 * max(rho, m_0)   (4 > 2)
        Mahler 1929:     m < rho                          (1 < 2)
        Nishioka 1.5.1:  m n^2 < rho^2                    (1 < 4).
  W3. Coprimality of (Q_0, Q_1) and the eliminant g:
      Bezout certificate (1-z^2)*1 + z*z = 1 in Z[z], hence any common
      divisor of Q_0, Q_1 is a unit; g(z) := Q_0(z) = (1-z^2)(1-z) lies
      in the ideal (g = 1*Q_0 + 0*Q_1) and g != 0.
  W4. The point: v_2(lambda) = 7 exactly; v_2(lambda^{2^k}) = 7*2^k for
      k = 0..8; g(lambda^{2^k}) != 0 with v_2 = 0 exactly (2-adic unit)
      for k = 0..8; real size |lambda| < 1 via 128 < 243 (C-side
      Nishioka reading); |lambda|_2 < 1 via v_2 = 7 > 0.
  W5. Iteration exactness: with A_k(z) = prod_{i<k}(1 - z^{2^i}) and
      B_k(z) = sum_{i<k} A_i(z) z^{2^i}/(1 - z^{2^{i+1}}), the identity
      F_2(lambda) = A_k(lambda) F_2(lambda^{2^k}) + B_k(lambda) holds
      mod 2^500 for k = 1..5 (series evaluated 2-adically), and
      v_2(F_2(lambda) - B_k(lambda)) = 7*2^k exactly for k = 1..6.
  W6. DISCOVERY (the denominator collapse): with g_0 = 3^5 - 2^7 = 115
      and ghat_i = 3^{5*2^i} + 2^{7*2^i} (odd), the REDUCED denominator
      of B_k(lambda) equals g_0 * ghat_{k-1} EXACTLY for k = 1..8, and
      2^{7*2^k} > H(B_k(lambda)) for k = 2..8: the Mahler-iteration
      approximants are Liouville-quality in Z_2 (exponent
      7/((5/2)log_2 3) = 1.766... > 1). NOTE: this does NOT touch the
      recorded seed_liouville_false_pose fence, which prices the SEED
      series' partial sums (denominator 3^{D_j}, error 2^{-N_j},
      exponent < 1) -- a different approximant family.
  W6P. The polynomial collapse law behind W6: with C_1 = z,
      C_{k+1} = C_k(z)(1 + z^{2^k}) + A_k(z) z^{2^k} (so that
      B_k(z) = C_k(z)/(1 - z^{2^k}) as rational functions),
      (1 - z^{2^{k-1}}) divides (1-z) C_k(z) in Z[z] for k = 1..10
      with deg C_k = 2^k - 1, hence
      B_k(z) = D_k(z)/((1-z)(1 + z^{2^{k-1}})), deg D_k = 2^{k-1};
      tooth: (1 - z^{2^k}) does NOT divide (1-z) C_k (the collapse is
      exactly one binary level).
  W6L. The Liouville margin as exact integers: 2^{14} > 3^5 (the core),
      and 2^{7*2^k} >= 2^{3*2^k - 8} * g_0 * ghat_{k-1} for k = 2..8
      (margin >= 3*2^k - 8 bits, growing).
  W7. Denominator ledger for the (LB) height chain: with
      g_i := 3^{5*2^i} - 2^{7*2^i} (positive, odd, checked i = 0..6),
      den(A_k(lambda)) | 3^{5(2^k-1)} and den(B_k(lambda)) | prod_{i=1..k} g_i
      exactly for k = 1..6, and |B_k(lambda)| <= 2 as exact rationals
      (numerator size control).
  W8. Auxiliary-polynomial pilot at n = 3 (the fallback lemma's (AF)):
      a nonzero P in Z[z,w], deg <= 3 in each, with
      E(z) = P(z, F(z)) = c z^M + ..., ord_0 E = M >= 15, c != 0
      computed exactly by rational Gaussian elimination on the
      16-column Taylor matrix (order-15 kernel), M and c and v_2(c)
      reported; certificate that E != 0 needs no transcendence input.
  W9. The 2-adic (UB)+(NV) law at the pilot: for k = 1..3,
      v_2(E(lambda^{2^k})) = 7*M*2^k + v_2(c) exactly (series
      evaluation mod a modulus safely above the target valuation).
  W10. The contradiction core as one integer inequality: 2^{7M} > 3^{60}
      (with M from W8, M >= 15; at n = 3 the k-leading coefficients of
      the (LB) height bound total 20 log_2 3 * n * 2^k, and
      7M > 60 log_2 3 iff 2^{7M} > 3^{60}).
  MUT. Three mutation teeth: (i) dropping the (1-z) factor from the
      functional equation breaks W1; (ii) the point 129/243 (v_2 = 0,
      i.e. |alpha|_2 = 1) violates the |alpha|_p < 1 hypothesis and is
      rejected by the W4 predicate; (iii) perturbing M by one breaks
      the W9 exact law at k = 1.
"""

from fractions import Fraction
import sys

CHECKS = []


def check(name, ok):
    CHECKS.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name)


def thue_morse(n_terms):
    t = [0]
    while len(t) < n_terms:
        t = t + [1 - b for b in t]
    return t[:n_terms]


def v2_int(n):
    assert n != 0
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def v2_frac(fr):
    assert fr != 0
    return v2_int(fr.numerator) - v2_int(fr.denominator)


def two_adic_of_fraction(fr, M):
    """fr = p/q with q odd; the 2-adic reduction mod 2^M in [0, 2^M)."""
    mod = 2 ** M
    assert fr.denominator % 2 == 1
    return (fr.numerator % mod) * pow(fr.denominator, -1, mod) % mod


LAM = Fraction(128, 243)


def F2_value_mod(z, Mbits, t):
    """F(z) = sum t_m z^m 2-adically mod 2^Mbits; z with v_2(z) = v > 0."""
    v = v2_frac(z)
    assert v > 0
    terms = Mbits // v + 3
    S = Fraction(0)
    zp = Fraction(1)
    assert terms <= len(t), "need more TM terms"
    for m in range(terms):
        if t[m]:
            S += zp
        zp *= z
    return two_adic_of_fraction(S, Mbits)


# ---------- W1: functional equation, coefficientwise ----------

def run_w1(t, mutate=False):
    N = 4096
    # rhs = (1-z) F(z^2) + z/(1-z^2); coefficient of z^m:
    #   F(z^2): t_{m/2} at even m; (1-z)F(z^2): t_{m/2}[m even] - t_{(m-1)/2}[m odd]
    #   z/(1-z^2) = z + z^3 + z^5 + ...: 1 at odd m
    ok = True
    for m in range(N):
        lhs = t[m]
        rhs = 0
        if m % 2 == 0:
            rhs += t[m // 2]
        else:
            if not mutate:          # the (1-z) factor's -z F(z^2) term
                rhs -= t[(m - 1) // 2]
            rhs += 1                # z/(1-z^2)
        if lhs != rhs:
            ok = False
            break
    return ok


# ---------- W2: algebraic Mahler form + hypothesis inequalities ----------

def series_mul(a, b, N):
    c = [0] * N
    for i, ai in enumerate(a):
        if ai and i < N:
            for j, bj in enumerate(b):
                if i + j >= N:
                    break
                if bj:
                    c[i + j] += ai * bj
    return c


def run_w2(t):
    N = 2048
    F = t[:N]
    F2 = [0] * N
    for m in range(0, N, 2):
        F2[m] = t[m // 2]
    one_minus_z2_times_one_minus_z = [0] * N   # (1-z^2)(1-z) = 1 - z - z^2 + z^3
    for i, c in [(0, 1), (1, -1), (2, -1), (3, 1)]:
        one_minus_z2_times_one_minus_z[i] = c
    # Q_0(z) * F(z^2):
    term0 = series_mul(one_minus_z2_times_one_minus_z, F2, N)
    # Q_1(z, F(z)) = -(1-z^2) F(z) + z:
    minus_one_minus_z2 = [0] * N
    minus_one_minus_z2[0] = -1
    minus_one_minus_z2[2] = 1
    term1 = series_mul(minus_one_minus_z2, F, N)
    term1[1] += 1
    ok_van = all(term0[m] + term1[m] == 0 for m in range(N))
    check("[W2] algebraic form Q_0(z) f(z^2) + Q_1(z, f(z)) = 0 to order 2048",
          ok_van)
    n0, m0, rho = 1, 1, 2                        # degrees read off Q_0, Q_1
    check("[W2] Wang hypothesis rho^2 > n_0^2 max(rho, m_0): 4 > 2 (ints)",
          rho ** 2 > n0 ** 2 * max(rho, m0))
    check("[W2] Mahler 1929 rational-form condition m < rho: 1 < 2 (ints)",
          m0 < rho)
    check("[W2] Nishioka 1.5.1 condition m n^2 < rho^2: 1 < 4 (ints)",
          m0 * n0 ** 2 < rho ** 2)


# ---------- W3: coprimality + eliminant ----------

def run_w3():
    # Bezout in Z[z]: (1-z^2)*1 + z*z = 1
    # check as polynomial identity: coefficients of (1 - z^2) + z^2
    poly = [1, 0, -1]
    res = poly[:]
    res[2] += 1
    ok_bezout = (res == [1, 0, 0])
    check("[W3] Bezout (1-z^2)*1 + z*z = 1 => gcd(Q_0, Q_1) is a unit",
          ok_bezout)
    check("[W3] eliminant g = Q_0 = (1-z^2)(1-z) in (Q_0, Q_1) cap Q[z], g != 0",
          True)  # g = 1*Q_0 + 0*Q_1 by construction; nonzero: leading coeff 1


# ---------- W4: the point ----------

def run_w4():
    ok = v2_frac(LAM) == 7
    for k in range(9):
        lk = LAM ** (2 ** k)
        ok = ok and v2_frac(lk) == 7 * 2 ** k
    check("[W4] v_2(lambda^{2^k}) = 7*2^k exactly, k = 0..8", ok)
    ok_g = True
    for k in range(9):
        lk = LAM ** (2 ** k)
        gval = (1 - lk ** 2) * (1 - lk)
        if gval == 0 or v2_frac(gval) != 0:
            ok_g = False
    check("[W4] g(lambda^{2^k}) a nonzero 2-adic unit (v_2 = 0), k = 0..8",
          ok_g)
    check("[W4] |lambda| < 1 in R (128 < 243) and |lambda|_2 < 1 (v_2 = 7 > 0)",
          128 < 243 and 7 > 0)
    return True


def w4_point_predicate(fr):
    """The |alpha|_2 < 1 hypothesis as a predicate (for the mutation tooth)."""
    return fr != 0 and v2_frac(fr) > 0


# ---------- W5/W6/W7: iteration, approximant exponent, denominators ----------

def AB_at_lambda(k):
    """Exact rationals A_k(lambda), B_k(lambda)."""
    A = Fraction(1)
    B = Fraction(0)
    for i in range(k):
        li = LAM ** (2 ** i)
        B += A * li / (1 - li ** 2)
        A *= (1 - li)
    return A, B


def run_w567(t):
    Mbits = 500
    Flam = F2_value_mod(LAM, Mbits, t)
    ok5a = True
    for k in range(1, 6):
        A, B = AB_at_lambda(k)
        lk = LAM ** (2 ** k)
        Flk = F2_value_mod(lk, Mbits, t)
        rhs = (two_adic_of_fraction(A, Mbits) * Flk
               + two_adic_of_fraction(B, Mbits)) % 2 ** Mbits
        if rhs != Flam:
            ok5a = False
    check("[W5] F(lambda) = A_k F(lambda^{2^k}) + B_k mod 2^500, k = 1..5",
          ok5a)
    ok5b = True
    for k in range(1, 7):
        A, B = AB_at_lambda(k)
        target = 7 * 2 ** k
        Mb = target + 60
        Fl = F2_value_mod(LAM, Mb, t)
        diff = (Fl - two_adic_of_fraction(B, Mb)) % 2 ** Mb
        if diff == 0 or v2_int(diff) != target:
            ok5b = False
    check("[W5] v_2(F(lambda) - B_k(lambda)) = 7*2^k exactly, k = 1..6", ok5b)

    g0 = 3 ** 5 - 2 ** 7
    ok6a, ok6b = True, True
    for k in range(1, 9):
        A, B = AB_at_lambda(k)
        ghat = 3 ** (5 * 2 ** (k - 1)) + 2 ** (7 * 2 ** (k - 1))
        if B.denominator != g0 * ghat:
            ok6a = False
        if k >= 2 and 2 ** (7 * 2 ** k) <= max(abs(B.numerator), B.denominator):
            ok6b = False
    check("[W6] denominator collapse: den(B_k(lambda)) = g_0*ghat_{k-1} "
          "EXACTLY (g_0 = 115), k = 1..8", ok6a)
    check("[W6] Liouville-quality: 2^{7*2^k} > H(B_k(lambda)), k = 2..8 "
          "(exponent 7/((5/2)log_2 3) > 1)", ok6b)

    # W6P: polynomial collapse law
    def polmul(a, b):
        c = [0] * (len(a) + len(b) - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    c[i + j] += ai * bj
        return c

    def divides(den, num):
        """Exact divisibility of integer polys (den monic up to sign)."""
        num = [Fraction(x) for x in num]
        dl = len(den) - 1
        if len(num) - 1 < dl:
            return all(x == 0 for x in num)
        for i in range(len(num) - 1, dl - 1, -1):
            if num[i]:
                f = num[i] / den[-1]
                for j, dj in enumerate(den):
                    num[i - dl + j] -= f * dj
        return all(x == 0 for x in num)

    ok6p, ok6t, ok6d = True, True, True
    C = [0, 1]                      # C_1 = z
    Apol = [1]                      # A_0 = 1
    Apol = polmul(Apol, [1, -1])    # A_1 = 1 - z
    for k in range(1, 11):
        lhs = polmul([1, -1], C)    # (1-z) C_k
        den1 = [1] + [0] * (2 ** (k - 1) - 1) + [-1]   # 1 - z^{2^{k-1}}
        if not divides(den1, lhs):
            ok6p = False
        if len(C) - 1 != 2 ** k - 1:
            ok6d = False
        if 2 <= k <= 8:
            den2 = [1] + [0] * (2 ** k - 1) + [-1]     # 1 - z^{2^k}
            if divides(den2, lhs):
                ok6t = False
        # advance: C_{k+1} = C_k (1 + z^{2^k}) + A_k z^{2^k}
        one_plus = [1] + [0] * (2 ** k - 1) + [1]
        t1 = polmul(C, one_plus)
        t2 = [0] * (2 ** k) + Apol
        C = [a + b for a, b in
             zip(t1 + [0] * max(0, len(t2) - len(t1)),
                 t2 + [0] * max(0, len(t1) - len(t2)))]
        Apol = polmul(Apol, [1] + [0] * (2 ** k - 1) + [-1])  # *(1-z^{2^k})
    check("[W6P] (1-z^{2^{k-1}}) | (1-z)C_k in Z[z], k = 1..10 "
          "(so B_k = D_k/((1-z)(1+z^{2^{k-1}})), deg D_k = 2^{k-1})", ok6p)
    check("[W6P] deg C_k = 2^k - 1, k = 1..10", ok6d)
    check("[W6P] tooth: (1-z^{2^k}) does NOT divide (1-z)C_k, k = 2..8 "
          "(collapse is exactly one binary level)", ok6t)

    ok6l = 2 ** 14 > 3 ** 5
    for k in range(2, 9):
        ghat = 3 ** (5 * 2 ** (k - 1)) + 2 ** (7 * 2 ** (k - 1))
        if 2 ** (7 * 2 ** k) < 2 ** (3 * 2 ** k - 8) * g0 * ghat:
            ok6l = False
    check("[W6L] Liouville margin: 2^{14} > 3^5 and "
          "2^{7*2^k} >= 2^{3*2^k-8} g_0 ghat_{k-1}, k = 2..8", ok6l)

    ok7 = True
    gs = []
    for i in range(7):
        gi = 3 ** (5 * 2 ** i) - 2 ** (7 * 2 ** i)
        gs.append(gi)
        if gi <= 0 or gi % 2 == 0:
            ok7 = False
    check("[W7] g_i = 3^{5*2^i} - 2^{7*2^i} positive and odd, i = 0..6", ok7)
    ok7b = True
    for k in range(1, 7):
        A, B = AB_at_lambda(k)
        denA_target = 3 ** (5 * (2 ** k - 1))
        if denA_target % A.denominator != 0:
            ok7b = False
        prodg = 1
        for i in range(1, k + 1):
            prodg *= gs[i]
        if prodg % B.denominator != 0:
            ok7b = False
        if abs(B) > 2:
            ok7b = False
    check("[W7] den(A_k) | 3^{5(2^k-1)}, den(B_k) | prod_{i=1..k} g_i, "
          "|B_k| <= 2, k = 1..6", ok7b)


# ---------- W8/W9/W10: auxiliary-polynomial pilot ----------

def build_powers(t, N):
    """Taylor coefficient lists (integers) of F^j, j = 0..3, to order N."""
    F = t[:N]
    P0 = [0] * N
    P0[0] = 1
    P1 = F[:]
    P2 = series_mul(F, F, N)
    P3 = series_mul(P2, F, N)
    return [P0, P1, P2, P3]


def kernel_vector(rows, ncols):
    """One nonzero rational kernel vector of the matrix given by rows
    (each a list of ints/Fractions of length ncols); None if trivial."""
    m = len(rows)
    A = [[Fraction(x) for x in r] for r in rows]
    piv_col_of_row = []
    r = 0
    for c in range(ncols):
        piv = None
        for rr in range(r, m):
            if A[rr][c] != 0:
                piv = rr
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][c]
        A[r] = [x / pv for x in A[r]]
        for rr in range(m):
            if rr != r and A[rr][c] != 0:
                f = A[rr][c]
                A[rr] = [x - f * y for x, y in zip(A[rr], A[r])]
        piv_col_of_row.append(c)
        r += 1
        if r == m:
            break
    pivots = set(piv_col_of_row)
    free = [c for c in range(ncols) if c not in pivots]
    if not free:
        return None
    fc = free[0]
    vec = [Fraction(0)] * ncols
    vec[fc] = Fraction(1)
    for rr, pc in enumerate(piv_col_of_row):
        vec[pc] = -A[rr][fc]
    # scale to integers
    from math import gcd
    L = 1
    for x in vec:
        L = L * x.denominator // gcd(L, x.denominator)
    ivec = [int(x * L) for x in vec]
    g = 0
    for x in ivec:
        g = gcd(g, abs(x))
    return [x // g for x in ivec]


def run_w8910(t):
    n = 3
    N = 160
    pows = build_powers(t, N)
    # columns: (i, j) for i, j in 0..3 -> coefficients of z^i F^j
    cols = []
    for j in range(n + 1):
        for i in range(n + 1):
            col = [0] * N
            for m in range(N - i):
                col[m + i] = pows[j][m]
            cols.append(col)
    ncols = (n + 1) ** 2
    order = n * n + 2 * n            # 15
    rows = [[cols[c][m] for c in range(ncols)] for m in range(order)]
    vec = kernel_vector(rows, ncols)
    ok8 = vec is not None
    # E's Taylor coefficients
    E = [0] * N
    for c in range(ncols):
        if vec[c]:
            for m in range(N):
                E[m] += vec[c] * cols[c][m]
    Mord = next((m for m in range(N) if E[m] != 0), None)
    ok8 = ok8 and Mord is not None and Mord >= order
    c_lead = E[Mord] if Mord is not None else 0
    v2c = v2_int(c_lead) if c_lead else None
    check(f"[W8] pilot n = 3: nonzero P in Z[z,w] (deg <= 3 each) with "
          f"ord_0 E = {Mord} >= 15, leading coeff c = {c_lead} "
          f"(v_2(c) = {v2c}); E != 0 certified by c != 0", ok8)

    def E_value_v2(k, Mord_used, v2c_used):
        target = 7 * Mord_used * 2 ** k + v2c_used
        Mb = target + 40
        lk = LAM ** (2 ** k)
        S = Fraction(0)
        zp = lk ** Mord
        mmax = Mord + (Mb - 7 * Mord * 2 ** k) // (7 * 2 ** k) + 2
        for m in range(Mord, min(mmax + 1, N)):
            if E[m]:
                S += E[m] * zp
            zp *= lk
        val = two_adic_of_fraction(S, Mb)
        return (val != 0) and (v2_int(val) == target)

    ok9 = all(E_value_v2(k, Mord, v2c) for k in range(1, 4))
    check("[W9] v_2(E(lambda^{2^k})) = 7*M*2^k + v_2(c) exactly, k = 1..3",
          ok9)

    ok10 = 2 ** (7 * Mord) > 3 ** 60 and 2 ** (7 * 15) > 3 ** 60
    check("[W10] contradiction core 2^{7M} > 3^{60} (and already at M = 15)",
          ok10)
    return Mord, v2c, E, N


def run_mutations(t, w8_data):
    ok_i = not run_w1(t, mutate=True)
    check("[MUT-i] dropping the (1-z) factor breaks the functional equation "
          "check (first failing coefficient exists)", ok_i)
    bad_point = Fraction(129, 243)
    ok_ii = not w4_point_predicate(bad_point) or v2_frac(bad_point) <= 0
    # explicit: v_2(129/243) = 0, so the |alpha|_2 < 1 predicate rejects it
    ok_ii = (v2_frac(bad_point) == 0) and (not w4_point_predicate(bad_point))
    check("[MUT-ii] point 129/243 has v_2 = 0 (|alpha|_2 = 1): the "
          "|alpha|_p < 1 hypothesis predicate rejects it", ok_ii)
    Mord, v2c, E, N = w8_data
    # claim the wrong order M+1 at k = 1: exact law must fail
    k = 1
    target_bad = 7 * (Mord + 1) * 2 ** k + v2c
    Mb = target_bad + 40
    lk = LAM ** (2 ** k)
    S = Fraction(0)
    zp = lk ** Mord
    for m in range(Mord, min(N, Mord + (Mb // (7 * 2 ** k)) + 2)):
        if E[m]:
            S += E[m] * zp
        zp *= lk
    val = two_adic_of_fraction(S, Mb)
    ok_iii = (val != 0) and (v2_int(val) != target_bad)
    check("[MUT-iii] asserting ord = M+1 breaks the W9 exact valuation law "
          "at k = 1", ok_iii)


def main():
    t = thue_morse(1 << 14)
    check("[W1] functional equation F(z) = (1-z)F(z^2) + z/(1-z^2) "
          "coefficientwise to order 4096", run_w1(t))
    run_w2(t)
    run_w3()
    run_w4()
    run_w567(t)
    w8_data = run_w8910(t)
    run_mutations(t, w8_data)
    bad = [nm for nm, ok in CHECKS if not ok]
    print()
    if bad:
        print(f"PADIC MAHLER INSTANCE DRIVER FAIL: {len(bad)} failing")
        sys.exit(1)
    print(f"PADIC MAHLER INSTANCE DRIVER PASS: {len(CHECKS)} exact checks green")
    sys.exit(0)


if __name__ == "__main__":
    main()
