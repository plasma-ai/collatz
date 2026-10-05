#!/usr/bin/env python3
"""Sum-modulus selection (SM) driver for the steady-drift lead (stdlib only,
exact integers and Fractions; about two minutes).

Checks, in order:

  A. SM0: for every admissible seed z (z = 0 mod 4) below 10^5, the forced
     2-adic value beta_z = -(27/2)(z + 154/115) equals A/230 with
     A = -27(115z+154), v_2(115z+154) = 1, and gcd(A/2, 115) = 1.
  B. SM2 on kernel bases: for the source families at r = 1..R, every Z-basis
     vector Q of Lambda_r (degree <= 2r, [QF]_j = 0 for 2r+1 <= j <= 3r)
     satisfies N_Q = 128^(2r) Q(1) (mod 115), 115 | N_Q iff 115 | Q(1), Q(1)
     even, and v_2(N_Q F_2 - N_P) >= 7(3r+1) against the true 2-adic value
     of F computed modulo 2^BITS (the order input to SM1).
  C. SM conclusion on witnesses: for every basis vector with 115 !| Q(1),
     A N_Q - 230 N_P != 0 for every admissible z below 4000.
  D. Lemma J (jump levels) over F_5 and F_23: jumps of the linear-complexity
     profile of Delta a give levels r* = ceil((N_1+1)/2) with full rank and
     the all-ones vector outside the row space, and a Z-kernel vector with
     p !| Q(1); the implication (linear-complexity condition => full rank and
     untrapped) is checked at every level; over Q the implication
     (trapped => some truncation has low linear complexity) is checked
     exhaustively on all +-1 windows for r <= 4.
  E. Spanning certificates: LLL-reduced Z-bases of Lambda_r at r in
     {4, 8, 16, 24}; heights, rank r+1, the effective realizer bound, and a
     115-witness in the basis.
  F. Controls and mutations: all_plus trapped at every level (g_r = 0) with
     the exact rational forcing identity satisfied; alternating untrapped;
     modulus 113 breaks the congruence; a corrupted kernel vector breaks the
     order check.
  G. Skew witnesses: windows periodic with period r on [1, 3r-1] whose last
     letter breaks the period (r = 9, 12, 16, fixed seeds) are full and
     untrapped, carry the r height-one kernel vectors z^i (1 - z^r), and
     have lambda_(r+1)(Lambda_r) >= g_0 = gcd{q_0 : Q in Lambda_r} with
     g_0 = 27, 234, 6208 dividing |det circ(pattern)| / 2^(r-1).
  H. Interior defects unskew: the same periodic windows with the single
     defect moved to position floor(3r/2) (r = 14, 18, two seeds each) are
     full and untrapped and have an LLL basis of height at most 2, so
     lambda_(r+1) <= 2 there.
  I. CM: construct minor spanning sets on the twenty full-rank inputs of E,
     checking integral divisibility, kernel membership, rank and the squared
     Hadamard bound. Check the exact SH lower bounds z > 2^100, 2^182,
     2^1310 conditional on jump levels r = 32, 64, 1800, respectively.
  J. EF28: a specified period-28 end-defect window is full and untrapped
     over F_5, but every exact SP pair there has Q(1)=0. An exact inverse
     circulant certificate forces 13306782 | q_0, exceeding S_28=380190.
     These are finite statements, not an asymptotic obstruction at jumps.

Usage: python3 sum_modulus_selection.py [report.json]
Exit 0 iff every check passes; verdict line printed last.
"""
import itertools
import json
import math
import random
import sys
from fractions import Fraction

MODULUS = 115
R_MAX = 24
R_JUMP = 40
BITS = 7 * (3 * R_MAX + 1) + 64
FAMILIES = ("pb4", "thue_morse", "pseudorandom", "fibonacci", "paperfolding")


# ----------------------------------------------------------------- algebra
def int_kernel(matrix):
    """Saturated Z-basis of {q : M q = 0}, by unimodular column operations."""
    rows = [list(r) for r in matrix]
    n = len(rows[0])
    unimod = [[int(i == j) for j in range(n)] for i in range(n)]

    def colop(c1, c2, a, b, c, d):
        for block in (rows, unimod):
            for row in block:
                x, y = row[c1], row[c2]
                row[c1], row[c2] = a * x + b * y, c * x + d * y

    piv = 0
    for i in range(len(rows)):
        cols = [c for c in range(piv, n) if rows[i][c] != 0]
        if not cols:
            continue
        while len(cols) > 1:
            cols.sort(key=lambda c: abs(rows[i][c]))
            c0 = cols[0]
            for c in cols[1:]:
                colop(c0, c, 1, 0, -(rows[i][c] // rows[i][c0]), 1)
            cols = [c for c in range(piv, n) if rows[i][c] != 0]
        if cols[0] != piv:
            colop(piv, cols[0], 0, 1, 1, 0)
        piv += 1
    return [[unimod[i][c] for i in range(n)] for c in range(piv, n)]


def sp_matrix(a, r):
    return [[a[j - k] for k in range(2 * r + 1)] for j in range(2 * r + 1, 3 * r + 1)]


def truncation(q, a, degree):
    return [sum(q[k] * a[j - k] for k in range(j + 1)) for j in range(degree + 1)]


def n_value(poly, r):
    return sum(c * 128 ** k * 243 ** (2 * r - k) for k, c in enumerate(poly))


def v2(x):
    return (x & -x).bit_length() - 1 if x else None


def rank_mod_p(matrix, p):
    rows = [[x % p for x in row] for row in matrix]
    rank = 0
    width = len(rows[0]) if rows else 0
    for col in range(width):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inv = pow(rows[rank][col], -1, p)
        rows[rank] = [(x * inv) % p for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][col]:
                f = rows[i][col]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def rank_q(matrix):
    rows = [[Fraction(x) for x in row] for row in matrix]
    rank = 0
    width = len(rows[0]) if rows else 0
    for col in range(width):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        rows[rank] = [x / rows[rank][col] for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][col]:
                f = rows[i][col]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def rref_with_minor(matrix):
    """Rational RREF, pivot columns, and determinant of their original minor."""
    rows = [[Fraction(x) for x in row] for row in matrix]
    pivots, determinant = [], Fraction(1)
    for col in range(len(rows[0])):
        rank = len(pivots)
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        if pivot != rank:
            rows[rank], rows[pivot] = rows[pivot], rows[rank]
            determinant = -determinant
        coefficient = rows[rank][col]
        determinant *= coefficient
        rows[rank] = [x / coefficient for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][col]:
                factor = rows[i][col]
                rows[i] = [x - factor * y for x, y in zip(rows[i], rows[rank])]
        pivots.append(col)
    return rows, pivots, determinant


def minor_spanning(matrix):
    """CM's rational spanning set, requiring a full-rank +/-1 matrix."""
    rows, pivots, determinant = rref_with_minor(matrix)
    r, n = len(matrix), len(matrix[0])
    if len(pivots) != r or determinant.denominator != 1:
        raise ArithmeticError("CM requires full row rank and an integer minor")
    scale = determinant / 2 ** (r - 1)
    basis = []
    for free in range(n):
        if free in pivots:
            continue
        q = [Fraction(0)] * n
        q[free] = scale
        for i, col in enumerate(pivots):
            q[col] = -rows[i][free] * scale
        if any(x.denominator != 1 for x in q):
            raise ArithmeticError("CM determinant divisibility failed")
        basis.append([int(x) for x in q])
    return basis


def minor_height_ceiling(r):
    """ceil(r^(r/2)/2^(r-1)), by integer square comparisons only."""
    power, divisor = r ** r, 2 ** (r - 1)
    floor = math.isqrt(power) // divisor
    return floor + int((floor * divisor) ** 2 != power)


def berlekamp_massey(seq, zero, one, add, sub, mul, inv):
    """Linear-complexity profile L(1..N) of a finite sequence over a field."""
    conn = [one]
    prev = [one]
    L = 0
    m = 1
    b = one
    profile = []
    for n, s_n in enumerate(seq):
        d = s_n
        for i in range(1, L + 1):
            if i < len(conn):
                d = add(d, mul(conn[i], seq[n - i]))
        if d == zero:
            m += 1
        else:
            coef = mul(d, inv(b))
            new = conn + [zero] * max(0, len(prev) + m - len(conn))
            for i, c in enumerate(prev):
                new[i + m] = sub(new[i + m], mul(coef, c))
            if 2 * L <= n:
                prev, b, L, m = conn, d, n + 1 - L, 1
            else:
                m += 1
            conn = new
        profile.append(L)
    return profile


def bm_mod_p(seq, p):
    return berlekamp_massey([x % p for x in seq], 0, 1,
                            lambda x, y: (x + y) % p, lambda x, y: (x - y) % p,
                            lambda x, y: (x * y) % p, lambda x: pow(x, -1, p))


def bm_q(seq):
    return berlekamp_massey([Fraction(x) for x in seq], Fraction(0), Fraction(1),
                            lambda x, y: x + y, lambda x, y: x - y,
                            lambda x, y: x * y, lambda x: 1 / x)


def lll_reduce(basis, delta=Fraction(3, 4)):
    """Textbook LLL on integer row vectors (exact Fractions)."""
    b = [list(v) for v in basis]
    n = len(b)

    def dot(u, v):
        return sum(Fraction(x) * y for x, y in zip(u, v))

    def gram_schmidt():
        bstar, mu = [], [[Fraction(0)] * n for _ in range(n)]
        for i in range(n):
            v = [Fraction(x) for x in b[i]]
            for j in range(i):
                mu[i][j] = dot(b[i], bstar[j]) / dot(bstar[j], bstar[j])
                v = [x - mu[i][j] * y for x, y in zip(v, bstar[j])]
            bstar.append(v)
        return bstar, mu

    bstar, mu = gram_schmidt()
    k = 1
    while k < n:
        for j in range(k - 1, -1, -1):
            q = round(mu[k][j])
            if q:
                b[k] = [x - q * y for x, y in zip(b[k], b[j])]
                bstar, mu = gram_schmidt()
        if dot(bstar[k], bstar[k]) >= (delta - mu[k][k - 1] ** 2) * dot(bstar[k - 1], bstar[k - 1]):
            k += 1
        else:
            b[k], b[k - 1] = b[k - 1], b[k]
            bstar, mu = gram_schmidt()
            k = max(k - 1, 1)
    return b


# ---------------------------------------------------------------- families
def xi_star(length):
    xi, n = [], 1
    while len(xi) <= length:
        xi += [1] * n + [0]
        n += 1
    return xi[:length + 1]


def family(name, length, seed=0x5350):
    """Coefficients a_0..a_length of F = sum a_j z^j, a_j in {-1, +1}."""
    if name == "pb4":
        return [(-1) ** bit for bit in xi_star(length)]
    if name == "thue_morse":
        return [(-1) ** (bin(j).count("1") % 2) for j in range(length + 1)]
    if name == "pseudorandom":
        rng = random.Random(seed)
        return [rng.choice((-1, 1)) for _ in range(length + 1)]
    if name == "fibonacci":
        w = "0"
        while len(w) <= length:
            w = "".join("01" if c == "0" else "0" for c in w)
        return [(-1) ** int(c) for c in w[:length + 1]]
    if name == "paperfolding":
        out = [1]
        for n in range(1, length + 1):
            m = n
            while m % 2 == 0:
                m //= 2
            out.append(1 if m % 4 == 1 else -1)
        return out
    if name == "all_plus":
        return [1] * (length + 1)
    if name == "alternating":
        return [(-1) ** j for j in range(length + 1)]
    raise ValueError(name)


def two_adic_value(a, bits):
    mod = 1 << bits
    alpha = (128 * pow(243, -1, mod)) % mod
    total, power = 0, 1
    for j in range(bits // 7 + 2):
        total = (total + a[j] * power) % mod
        power = (power * alpha) % mod
    return total


def seed_constant(z):
    return -27 * (115 * z + 154)


# ------------------------------------------------------------------ driver
def main():
    report = {"checks": []}
    failures = []

    def check(name, ok, detail=None):
        report["checks"].append({"name": name, "ok": bool(ok), "detail": detail})
        if not ok:
            failures.append(name)

    # A. SM0
    ok_a = True
    for z in range(4, 100_001, 4):
        A = seed_constant(z)
        ok_a &= (v2(115 * z + 154) == 1)
        ok_a &= (math.gcd(A // 2, MODULUS) == 1)
        ok_a &= (Fraction(A, 230) == -Fraction(27, 2) * (z + Fraction(154, 115)))
    check("A: SM0 forced value A/230, v2(115z+154)=1, gcd(A/2,115)=1 for z=0 mod 4 below 10^5", ok_a)
    check("A: 115z+154 is coprime to 5 and 23 for every integer z",
          all((115 * z + 154) % 5 and (115 * z + 154) % 23 for z in range(0, 2 * 115)))

    # B, C, E on the source families
    length = 3 * max(R_MAX, R_JUMP) + 2
    data = {name: family(name, max(length, BITS // 7 + 2)) for name in FAMILIES + ("all_plus", "alternating")}
    order_checks = congruence_checks = witness_checks = 0
    order_fail = congruence_fail = witness_fail = 0
    mutation_congruence_broken = mutation_order_broken = 0
    kernels = {}
    for name in FAMILIES:
        a = data[name]
        F2 = two_adic_value(a, BITS)
        mod = 1 << BITS
        kernels[name] = {}
        for r in range(1, R_MAX + 1):
            basis = int_kernel(sp_matrix(a, r))
            kernels[name][r] = basis
            for q in basis:
                p = truncation(q, a, 2 * r)
                NQ, NP = n_value(q, r), n_value(p, r)
                s = sum(q)
                congruence_checks += 1
                if (NQ - pow(128, 2 * r, MODULUS) * s) % MODULUS or ((NQ % MODULUS == 0) != (s % MODULUS == 0)) or s % 2:
                    congruence_fail += 1
                if (NQ - pow(128, 2 * r, 113) * s) % 113:
                    mutation_congruence_broken += 1
                order_checks += 1
                rem = (NQ * F2 - NP) % mod
                if rem and v2(rem) < 7 * (3 * r + 1):
                    order_fail += 1
                corrupted = list(q)
                corrupted[0] += 1
                pc = truncation(corrupted, a, 2 * r)
                rem_c = (n_value(corrupted, r) * F2 - n_value(pc, r)) % mod
                if rem_c and v2(rem_c) < 7 * (3 * r + 1):
                    mutation_order_broken += 1
                if s % MODULUS:
                    witness_checks += 1
                    if not all(seed_constant(z) * NQ - 230 * NP != 0 for z in range(4, 4000, 4)):
                        witness_fail += 1
    check(f"B: congruence N_Q = 128^(2r) Q(1) mod 115 and parity on {congruence_checks} basis vectors",
          congruence_fail == 0, congruence_fail)
    check(f"B: 2-adic order v2(N_Q F_2 - N_P) >= 7(3r+1) on {order_checks} basis vectors (F_2 mod 2^{BITS})",
          order_fail == 0, order_fail)
    check(f"C: forcing relation fails for every admissible z < 4000 on {witness_checks} witnesses with 115 !| Q(1)",
          witness_checks > 0 and witness_fail == 0, witness_fail)
    check("F: modulus mutation 113 breaks the congruence", mutation_congruence_broken > 0, mutation_congruence_broken)
    check("F: corrupted kernel vector breaks the order check", mutation_order_broken == order_checks,
          [mutation_order_broken, order_checks])

    # D. Lemma J over F_5 and F_23; implication at every level; exhaustive small windows over Q
    jump_report = {}
    implication_fail = 0
    implication_checks = 0
    jump_levels_total = 0
    jump_fail = 0
    for name in FAMILIES:
        a = data[name]
        g = [a[n] - a[n - 1] for n in range(2, 3 * R_JUMP + 1)]  # g_2 .. g_{3 R_JUMP}
        jump_report[name] = {}
        for p in (5, 23):
            Lg = bm_mod_p(g, p)  # Lg[N-1] = L_g(N) = LC(g_2..g_{N+1})
            jumps = [N for N in range(1, len(Lg)) if Lg[N] > Lg[N - 1]]  # Lg[N] = L_g(N+1) > L_g(N) = Lg[N-1]: jump index N_1 = N
            levels = sorted({math.ceil((N1 + 1) / 2) for N1 in jumps if math.ceil((N1 + 1) / 2) <= R_JUMP})
            good = []
            for r in range(1, R_JUMP + 1):
                M = sp_matrix(a, r)
                full = rank_mod_p(M, p) == r
                untrapped = rank_mod_p(M + [[1] * (2 * r + 1)], p) > rank_mod_p(M, p)
                lc_condition = all(Lg[3 * r - 2 - t] >= r - t for t in range(0, r))  # L_g(3r-1-t) >= r-t
                implication_checks += 1
                if lc_condition and not (full and untrapped):
                    implication_fail += 1
                if r in levels:
                    jump_levels_total += 1
                    basis = kernels[name].get(r) or int_kernel(M)
                    has_witness = any(sum(q) % p for q in basis)
                    if not (full and untrapped and has_witness):
                        jump_fail += 1
                    else:
                        good.append(r)
            jump_report[name][p] = {"jumps_N1": jumps[:12], "levels": levels, "verified": good}
    check(f"D: Lemma J at {jump_levels_total} jump levels (F_5, F_23; r <= {R_JUMP}): full rank, untrapped, witness",
          jump_levels_total >= 20 and jump_fail == 0, [jump_levels_total, jump_fail])
    check(f"D: implication (complexity condition => full rank and untrapped) at {implication_checks} levels",
          implication_fail == 0, implication_fail)
    exhaustive = {}
    exh_fail = 0
    for r in range(1, 5):
        trapped = 0
        for bits in itertools.product((1, -1), repeat=3 * r):
            a = [1] + list(bits)
            basis = int_kernel(sp_matrix(a, r))
            gcd_sum = 0
            for q in basis:
                gcd_sum = math.gcd(gcd_sum, sum(q))
            if gcd_sum == 0:
                trapped += 1
                gq = [a[n] - a[n - 1] for n in range(2, 3 * r + 1)]
                Lg = bm_q(gq)
                if not any(Lg[3 * r - 2 - t] <= r - 1 - t for t in range(0, r)):
                    exh_fail += 1
            elif gcd_sum % MODULUS == 0:
                exh_fail += 1  # a mod-115 trap that is not a rational trap would be new
        exhaustive[r] = trapped
    check("D: exhaustive r <= 4: trapped windows have a low-complexity truncation; no mod-115 trap beyond rational traps",
          exh_fail == 0 and exhaustive == {1: 2, 2: 6, 3: 22, 4: 66}, exhaustive)

    # E. Spanning certificates and effective bounds
    certificates = {}
    cert_fail = 0
    for name in FAMILIES:
        a = data[name]
        certificates[name] = {}
        for r in (4, 8, 16, 24):
            basis = lll_reduce(kernels[name][r])
            M = sp_matrix(a, r)
            in_kernel = all(all(sum(row[k] * q[k] for k in range(2 * r + 1)) == 0 for row in M) for q in basis)
            full_rank = rank_q(basis) == r + 1
            height = max(max(abs(x) for x in q) for q in basis)
            witness = any(sum(q) % MODULUS for q in basis)
            # every realizer z satisfies 27(115z+154)+230 >= 2^(21r+8) / ((2r+1)(2r+2) H 243^(2r))
            denominator = (2 * r + 1) * (2 * r + 2) * height * 243 ** (2 * r)
            rhs = Fraction(2 ** (21 * r + 8), denominator)
            z_min = math.ceil((rhs - 230) / (27 * 115) - Fraction(154, 115)) if rhs > 230 else 0
            certificates[name][r] = {"height": height, "log2_realizer_bound": z_min.bit_length() - 1 if z_min > 0 else None}
            if not (in_kernel and full_rank and witness):
                cert_fail += 1
            if r >= 16 and z_min <= 10 ** 6:
                cert_fail += 1
    check("E: LLL spanning certificates (rank r+1, in kernel, 115-witness) and realizer bounds beyond 10^6 for r >= 16",
          cert_fail == 0, certificates)

    # I. The elementary CM construction and exact numerical SH comparisons.
    minor_ok = 0
    for name in FAMILIES:
        for r in (4, 8, 16, 24):
            matrix = sp_matrix(data[name], r)
            basis = minor_spanning(matrix)
            height = max(abs(x) for q in basis for x in q)
            in_kernel = all(sum(x * y for x, y in zip(row, q)) == 0
                            for row in matrix for q in basis)
            minor_ok += (in_kernel and len(basis) == r + 1
                         and rank_q(basis) == r + 1
                         and height ** 2 * 4 ** (r - 1) <= r ** r)
    check("I: twenty CM minor spanning sets, integral, independent, in kernel, Hadamard bound",
          minor_ok == 20, minor_ok)
    check("I: CM small boundary r=1", minor_spanning([[1, -1, 1]]) == [[1, 1, 0], [-1, 0, 1]])
    minor_bounds = []
    bound_ok = 0
    for r, exponent in ((32, 100), (64, 182), (1800, 1310)):
        height = minor_height_ceiling(r)
        divisor, power = 2 ** (r - 1), r ** r
        ceiling_correct = ((height - 1) * divisor) ** 2 < power <= (height * divisor) ** 2
        lhs = (3105 * 2 ** exponent + 4388) * (2 * r + 1) * (2 * r + 2) * height * 243 ** (2 * r)
        comparison = lhs < 2 ** (21 * r + 8)
        bound_ok += ceiling_correct and comparison
        minor_bounds.append({"r": r, "excluded_z_through_power_of_two": exponent,
                             "height_bits": height.bit_length(), "ceiling_correct": ceiling_correct,
                             "integer_comparison": comparison})
    check("I: SH exact bounds conditional on r=32,64,1800 jump levels", bound_ok == 3, minor_bounds)

    # F. periodic controls
    a_plus = data["all_plus"]
    plus_trapped = all(all(sum(q) == 0 for q in int_kernel(sp_matrix(a_plus, r))) for r in range(1, R_MAX + 1))
    rational_identity = True
    for r in range(1, 9):
        for q in int_kernel(sp_matrix(a_plus, r)):
            p = truncation(q, a_plus, 2 * r)
            rational_identity &= (243 * n_value(q, r) - 115 * n_value(p, r) == 0)
    check("F: all_plus is trapped at every level (Q(1) = 0) and satisfies the exact rational forcing identity",
          plus_trapped and rational_identity)
    a_alt = data["alternating"]
    check("F: alternating admits 115-witnesses at every level",
          all(any(sum(q) % MODULUS for q in int_kernel(sp_matrix(a_alt, r))) for r in range(1, R_MAX + 1)))

    # G. skew witnesses: end-defect periodic windows
    def det_int(matrix):
        n = len(matrix)
        A = [row[:] for row in matrix]
        sign, prev = 1, 1
        for k in range(n - 1):
            if A[k][k] == 0:
                sw = next((i for i in range(k + 1, n) if A[i][k]), None)
                if sw is None:
                    return 0
                A[k], A[sw] = A[sw], A[k]
                sign = -sign
            for i in range(k + 1, n):
                for j in range(k + 1, n):
                    A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
            prev = A[k][k]
        return sign * A[n - 1][n - 1]

    skew = []
    skew_ok = 0
    for r, seed, pinned_g0 in ((9, 9000, 27), (12, 12005, 234), (16, 16005, 6208)):
        rng = random.Random(seed)
        pattern = [rng.choice((-1, 1)) for _ in range(r)]
        a = [1] + [pattern[(n - 1) % r] for n in range(1, 3 * r + 1)]
        a[3 * r] = -a[3 * r]
        M = sp_matrix(a, r)
        K = int_kernel(M)
        full = (2 * r + 1 - len(K) == r)
        g_r = g_0 = 0
        for q in K:
            g_r = math.gcd(g_r, sum(q))
            g_0 = math.gcd(g_0, q[0])
        untrapped = g_r != 0 and g_r % MODULUS != 0
        shifts = [[0] * i + [1] + [0] * (r - 1) + [-1] + [0] * (r - i) for i in range(1, r + 1)]
        shifts_in_kernel = all(all(sum(row[k] * v[k] for k in range(2 * r + 1)) == 0 for row in M) for v in shifts)
        sub_rank = len(int_kernel(M + [[1] + [0] * (2 * r)]))
        circulant = [[pattern[(i - j) % r] for j in range(r)] for i in range(r)]
        D = abs(det_int(circulant))
        divides = D % 2 ** (r - 1) == 0 and g_0 > 0 and (D // 2 ** (r - 1)) % g_0 == 0
        ok = full and untrapped and shifts_in_kernel and sub_rank == r and divides and g_0 == pinned_g0
        skew_ok += ok
        skew.append({"r": r, "seed": seed, "g_r": g_r, "g_0": g_0, "det_over_2^(r-1)": D // 2 ** (r - 1) if D else 0,
                     "lambda_r_plus_1_lower_bound": g_0, "sp_box": 4 * r + 3})
    check("G: three end-defect skew witnesses: full, untrapped, r height-1 shifts, q_0=0 sublattice of rank r, "
          "lambda_(r+1) >= g_0 = 27, 234, 6208 dividing |det circ|/2^(r-1)", skew_ok == 3, skew)

    # H. interior defects unskew
    interior = []
    interior_ok = 0
    for r, seed in ((14, 1401), (14, 1402), (18, 1801), (18, 1802)):
        rng = random.Random(seed)
        pattern = [rng.choice((-1, 1)) for _ in range(r)]
        a = [1] + [pattern[(n - 1) % r] for n in range(1, 3 * r + 1)]
        a[3 * r // 2] = -a[3 * r // 2]
        M = sp_matrix(a, r)
        K = int_kernel(M)
        full = (2 * r + 1 - len(K) == r)
        g_r = 0
        for q in K:
            g_r = math.gcd(g_r, sum(q))
        untrapped = g_r != 0 and g_r % MODULUS != 0
        basis = lll_reduce(K)
        in_kernel = all(all(sum(row[k] * q[k] for k in range(2 * r + 1)) == 0 for row in M) for q in basis)
        height = max(max(abs(x) for x in q) for q in basis)
        ok = full and untrapped and in_kernel and rank_q(basis) == r + 1 and height <= 2
        interior_ok += ok
        interior.append({"r": r, "seed": seed, "g_r": g_r, "lll_height": height})
    check("H: four interior-defect windows (r = 14, 18): full, untrapped, LLL basis height <= 2", interior_ok == 4, interior)

    # J. An exact-SP modular selection obstruction, at one specified level.
    r = 28
    pattern = [1, -1, -1, -1, 1, -1, 1, 1, 1, -1, -1, -1, 1, -1,
               -1, -1, 1, 1, -1, -1, -1, 1, -1, 1, -1, -1, 1, -1]
    a = [1] + [pattern[(n - 1) % r] for n in range(1, 3 * r + 1)]
    a[3 * r] = -a[3 * r]
    matrix = sp_matrix(a, r)
    circulant = [[pattern[(i - j) % r] for j in range(r)] for i in range(r)]
    delta = -2 * pattern[-1]
    rhs = [0] * (r - 1) + [-delta]
    reduced, pivots, determinant = rref_with_minor([row + [b] for row, b in zip(circulant, rhs)])
    check("J: EF28 circulant invertible", pivots == list(range(r)) and determinant != 0)
    folded_unit = [row[-1] for row in reduced]
    check("J: EF28 exact inverse-column certificate",
          all(sum(x * y for x, y in zip(row, folded_unit)) == b for row, b in zip(circulant, rhs)))
    g0 = math.lcm(*(x.denominator for x in folded_unit))
    pinned_w = [2438387, 3311675, -1048741, -1467509, 3680951, 2375357, -5177143,
                1830055, 5736101, -1212529, -1759603, 4020847, 2830619, -3756727,
                1562861, 5059357, -2215435, -2560063, 4584785, -1190777, -7168813,
                -1395709, 3635243, -4394483, -3084013, 5455793, 420395, -6075287]
    check("J: EF28 displayed integer certificate and invertibility modulo 5",
          all(sum(x * y for x, y in zip(row, pinned_w)) == g0 * b
              for row, b in zip(circulant, rhs))
          and math.gcd(g0, *pinned_w) == 1
          and determinant.denominator == 1 and int(determinant) % 5 == 3
          and sum(pattern) == -6)
    bound = (2 * r + 1) * (2 * r + 2) * (4 * r + 3)
    ef28_ok = (g0 == 13306782 and bound == 380190 and g0 > bound
               and rank_mod_p(matrix, 5) == r
               and rank_mod_p(matrix + [[1] * (2 * r + 1)], 5) == r + 1)
    kernel = int_kernel(matrix)
    check("J: EF28 folded system on a saturated integer kernel basis",
          all(sum(row[k] * q[k] for k in range(2 * r + 1)) == 0 for row in matrix for q in kernel)
          and math.gcd(*(q[0] for q in kernel)) == g0
          and all(sum(circulant[i][s] * sum(q[k] for k in range(s, 2 * r + 1, r)) for s in range(r))
                  == -delta * q[0] * int(i == r - 1) for q in kernel for i in range(r)))
    check("J: EF28 full and untrapped over F_5, but q_0 divisibility exceeds exact SP norm", ef28_ok)
    report["EF28"] = {"r": r, "pattern": pattern, "g0": g0, "SP_norm_bound": bound,
                      "inverse_column": [str(x) for x in folded_unit]}

    report["jump_levels"] = jump_report
    report["certificates"] = certificates
    report["skew_witnesses"] = skew
    report["interior_witnesses"] = interior
    report["minor_bounds"] = minor_bounds
    report["failures"] = failures
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as handle:
            json.dump(report, handle, indent=1, default=str)
    for c in report["checks"]:
        print(("ok   " if c["ok"] else "FAIL ") + c["name"])
    if failures:
        print(f"FAIL sum_modulus_selection: {len(failures)} failing checks")
        return 1
    print(f"PASS sum_modulus_selection: {congruence_checks} congruences, {order_checks} order checks, "
          f"{witness_checks} witnesses, {jump_levels_total} jump levels, exhaustive r<=4, "
          f"certificates at r=4,8,16,24, skew witnesses {skew_ok}/3, interior witnesses {interior_ok}/4, "
          f"CM certificates {minor_ok}/20, SH bounds {bound_ok}/3, EF28 {int(ef28_ok)}/1, mutations detected 2/2")
    return 0


if __name__ == "__main__":
    sys.exit(main())
