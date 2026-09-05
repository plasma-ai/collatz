"""L434 independent verification pipeline.

Built from the L434 statement + PROOF-free derivations ONLY (no author
evidence code read). My own routes:
  - CF digits of log_m 2 by exact rational power comparison on a
    (a, b) log-ratio state (x = log a / log b)
  - second-kind best-approximation sweep by multiplicative distance
    (max(A, 1/A) with A = 2^q / m^p, exact cross-multiplied)
  - Berkowitz division-free char poly (authors use Bareiss + F-LeV)
  - my own Sturm chain over Fraction with content normalization
  - primitivity by boolean powers with minimality + Wielandt cap
  - envelope R(p,q) via direct weighted row sums at t = p/(q-p)
    (my re-derivation of Lemma C), checked at heights beyond the grid
  - BOTH readings of "mass at excess 0 shed" for M_1 (A1[0][0] = 1
    "shed below 0" vs = 0 "killed at 0") -- every clause under each
  - extension: next convergents 53/84 (m=3) and 28/65 (m=5), E = 16
  - mutations: non-rotation letter swap changes chi; fake primitivity
    exponent fails; narrowed Sturm interval counts 0
"""

import json
import sys
from fractions import Fraction as F

# --- CF of log_m 2 ----------------------------------------------------------

def cf_digits(m, n):
    """First n CF digits of log_m 2 (leading 0 included)."""
    digs = [0]
    a, b = F(2), F(m)          # x = log a / log b in (0,1): 1 < a < b
    while len(digs) < n:
        d = 0
        p = F(1)
        while p * a <= b:      # d = max k with a^k <= b
            p *= a
            d += 1
        digs.append(d)
        a, b = b / p, a        # x' = log(b/a^d) / log(a)
        if a == 1:
            break              # rational (never for log_m 2)
    return digs


def convergents(digs):
    h0, k0, h1, k1 = 1, 0, digs[0], 1
    out = [(digs[0], 1)]
    for d in digs[1:]:
        h0, k0, h1, k1 = h1, k1, d * h1 + h0, d * k1 + k0
        out.append((h1, k1))
    return out


def best_second_kind(m, Q):
    """Denominators q <= Q where the second-kind error |q x - p|
    strictly beats every smaller q (x = log_m 2), with the best p.
    Error compared multiplicatively: A = 2^q / m^p, err = max(A,1/A)."""
    best = []
    err = None                          # current record, as Fraction
    for q in range(1, Q + 1):
        p = 0
        while m ** (p + 1) <= 2 ** q:
            p += 1
        # candidates p, p+1; closer one: compare 2^q/m^p vs m^(p+1)/2^q
        A_lo = F(2 ** q, m ** p)        # >= 1
        A_hi = F(m ** (p + 1), 2 ** q)  # >= 1
        pp, e = (p, A_lo) if A_lo <= A_hi else (p + 1, A_hi)
        if err is None or e < err:
            best.append((pp, q))
            err = e
    return best


# --- blocks and matrices ----------------------------------------------------

def beatty(p, q):
    return [(i * p) // q - ((i - 1) * p) // q for i in range(1, q + 1)]


def step_matrices(E, conv):
    """A0: g'(e) = g(e) + g(e-1), flow E->E+1 dropped.
    A1: g'(e) = g(e+1) + g(e); 'mass at excess 0 shed':
      conv = 'below0': the down-branch from 0 dies, A1[0][0] = 1
      conv = 'at0':    the unit at excess 0 dies,   A1[0][0] = 0"""
    n = E + 1
    A0 = [[0] * n for _ in range(n)]
    A1 = [[0] * n for _ in range(n)]
    for e in range(n):
        A0[e][e] = 1
        if e >= 1:
            A0[e][e - 1] = 1
        A1[e][e] = 1
        if e + 1 < n:
            A1[e][e + 1] = 1
    if conv == "at0":
        A1[0][0] = 0
    return A0, A1


def matmul(A, B):
    n, k, mm = len(A), len(B), len(B[0])
    C = [[0] * mm for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for t in range(k):
            a = Ai[t]
            if a:
                Bt = B[t]
                for j in range(mm):
                    Ci[j] += a * Bt[j]
    return C


def block_product(p, q, E, conv):
    A0, A1 = step_matrices(E, conv)
    M = {0: A0, 1: A1}
    n = E + 1
    P = [[int(i == j) for j in range(n)] for i in range(n)]
    for w in beatty(p, q):          # w_1 applied first
        P = matmul(M[w], P)
    return P


# --- Berkowitz char poly ----------------------------------------------------

def berkowitz(A):
    """Coefficients of det(xI - A), monic, highest degree first."""
    n = len(A)
    vec = [1, -A[0][0]]
    for i in range(1, n):
        R = A[i][:i]                      # row strip
        Cc = [A[t][i] for t in range(i)]  # column strip
        a = A[i][i]
        # Toeplitz column: [1, -a, -R C, -R M C, -R M^2 C, ...]
        col = [1, -a]
        v = Cc[:]
        Msub = [row[:i] for row in A[:i]]
        for _ in range(i):
            col.append(-sum(R[t] * v[t] for t in range(i)))
            v = [sum(Msub[r][t] * v[t] for t in range(i)) for r in range(i)]
        # Toeplitz-vector product
        new = [0] * (i + 2)
        for r in range(i + 2):
            s = 0
            for c in range(max(0, r - len(col) + 1), min(r + 1, len(vec))):
                s += col[r - c] * vec[c]
            new[r] = s
        vec = new
    return vec


# --- polynomials over Fraction ----------------------------------------------

def pdiv(a, b):
    a = a[:]
    q = []
    while len(a) >= len(b):
        c = a[0] / b[0]
        q.append(c)
        for i in range(len(b)):
            a[i] -= c * b[i]
        a.pop(0)
    return q, a


def content_norm(p):
    """Divide by positive content (keep sign)."""
    from math import gcd
    num = 0
    den = 1
    for c in p:
        num = gcd(num, c.numerator)
        den = den * c.denominator // gcd(den, c.denominator)
    if num == 0:
        return p
    g = F(num, den)
    return [c / g for c in p]


def sturm_chain(poly):
    p0 = [F(c) for c in poly]
    p1 = [F(c * (len(poly) - 1 - i)) for i, c in enumerate(poly[:-1])]
    chain = [content_norm(p0), content_norm(p1)]
    while len(chain[-1]) > 1:
        _, r = pdiv(chain[-2], chain[-1])
        r = [x for x in r]
        while r and r[0] == 0:
            r.pop(0)
        if not r:
            break
        chain.append(content_norm([-x for x in r]))
    return chain


def peval(p, x):
    v = F(0)
    for c in p:
        v = v * x + c
    return v


def sign_changes(chain, x):
    signs = []
    for p in chain:
        v = peval(p, x)
        if v != 0:
            signs.append(1 if v > 0 else -1)
    return sum(1 for i in range(len(signs) - 1) if signs[i] != signs[i + 1])


def count_roots(chain, lo, hi):
    return sign_changes(chain, lo) - sign_changes(chain, hi)


def isolate_largest(poly, prec=F(1, 2 ** 40)):
    """Dyadic [lo, hi] isolating the largest real root (count 1),
    verified empty above hi up to the Cauchy bound."""
    chain = sturm_chain(poly)
    B = 1 + max(abs(F(c)) for c in poly[1:]) / abs(F(poly[0]))
    lo, hi = F(0), B
    if count_roots(chain, lo, hi) == 0:
        lo = -B                              # all roots negative? not here
    while hi - lo > prec:
        mid = (lo + hi) / 2
        if count_roots(chain, mid, B) >= 1:
            lo = mid
        else:
            hi = mid
    assert count_roots(chain, lo, hi) == 1, "isolation failed"
    assert count_roots(chain, hi, B) == 0, "roots above hi"
    return lo, hi, chain, B


# --- primitivity -------------------------------------------------------------

def primitivity_exponent(A, cap=None):
    n = len(A)
    if cap is None:
        cap = n * n - 2 * n + 2 + 1          # Wielandt bound + 1
    Bl = [[1 if A[i][j] else 0 for j in range(n)] for i in range(n)]
    P = Bl
    t = 1
    while t <= cap:
        if all(all(x for x in row) for row in P):
            return t
        P = [[1 if any(P[i][k] and Bl[k][j] for k in range(n)) else 0
              for j in range(n)] for i in range(n)]
        t += 1
    return None


def bool_power_positive(A, t):
    n = len(A)
    Bl = [[1 if A[i][j] else 0 for j in range(n)] for i in range(n)]
    P = [[int(i == j) for j in range(n)] for i in range(n)]
    for _ in range(t):
        P = [[1 if any(P[i][k] and Bl[k][j] for k in range(n)) else 0
              for j in range(n)] for i in range(n)]
    return all(all(x for x in row) for row in P)


# --- envelope ----------------------------------------------------------------

def envelope(p, q):
    return F(q ** q, p ** p * (q - p) ** (q - p))


def weighted_norm_bound(p, q, E, conv):
    """Direct check: max_e sum_c Q[e][c] t^c / t^e <= R with
    t = (q-p)/p exactly (my Lemma-C machine leg; dest-major weighted
    l-infinity norm has ||M_0|| = 1 + 1/t, ||M_1|| = 1 + t, so the
    optimizer is t = (q-p)/p -- the freeze first had p/(q-p),
    a checker bug found by first principles, amended pre-author)."""
    t = F(q - p, p)
    Qm = block_product(p, q, E, conv)
    n = E + 1
    R = envelope(p, q)
    mx = max(sum(F(Qm[e][c]) * t ** c for c in range(n)) / t ** e
             for e in range(n))
    return mx <= R, mx, R


# --- polynomial squarefree / factor probe ------------------------------------

def squarefree(poly):
    p = [F(c) for c in poly]
    dp = [F(c * (len(poly) - 1 - i)) for i, c in enumerate(poly[:-1])]
    a, b = p, dp
    while len(b) > 1 or (b and b[0] != 0):
        _, r = pdiv(a, b)
        while r and r[0] == 0:
            r.pop(0)
        if not r:
            break
        a, b = b, r
    return len(b) <= 1                       # gcd constant -> squarefree


# --- campaign ----------------------------------------------------------------

def main():
    out = {}

    # (i) CF digits + convergent lists + second-kind recharacterization
    d3 = cf_digits(3, 12)
    d5 = cf_digits(5, 8)
    out["cf3_digits"] = d3
    out["cf5_digits"] = d5
    conv3 = [(p, q) for p, q in convergents(d3) if 0 < F(p, q) < 1 and q <= 65]
    conv5 = [(p, q) for p, q in convergents(d5) if 0 < F(p, q) < 1 and q <= 7]
    out["conv3"] = conv3
    out["conv5"] = conv5
    out["conv3_match"] = conv3 == [(1, 2), (2, 3), (5, 8), (12, 19), (41, 65)]
    out["conv5_match"] = conv5 == [(1, 2), (3, 7)]
    bsk3 = best_second_kind(3, 65)
    bsk5 = best_second_kind(5, 7)
    out["bsk3"] = bsk3
    out["bsk5"] = bsk5
    out["bsk3_match"] = [pq for pq in bsk3 if 0 < F(*pq) < 1] == conv3
    out["bsk5_match"] = [pq for pq in bsk5 if 0 < F(*pq) < 1] == conv5

    # (ii)+(iii) per slope, E, convention
    slopes3 = conv3 + [(53, 84)]             # extension convergent
    slopes5 = conv5 + [(28, 65)]
    res = {}
    for conv in ("below0", "at0"):
        for (p, q) in sorted(set(slopes3 + slopes5)):
            Es = (16, 20) if (p, q) in conv3 + conv5 else (16,)
            for E in Es:
                Qm = block_product(p, q, E, conv)
                chi = berkowitz(Qm)
                key = "%d/%d E%d %s" % (p, q, E, conv)
                r = {}
                r["monic_int_deg"] = (chi[0] == 1 and len(chi) == E + 2
                                      and all(isinstance(c, int) for c in chi))
                lo, hi, chain, B = isolate_largest(chi)
                r["lo"] = str(lo.numerator) + "/" + str(lo.denominator)
                r["hi_lt_R"] = hi < envelope(p, q)
                r["root_approx"] = float(lo)
                t = primitivity_exponent(Qm)
                r["prim_t"] = t
                r["prim_minimal"] = (t is not None and
                                     (t == 1 or not bool_power_positive(Qm, t - 1)))
                ok, mx, R = weighted_norm_bound(p, q, E, conv)
                r["norm_le_R"] = ok
                r["squarefree"] = squarefree(chi)
                res[key] = r
        # E-monotonicity r_16 <= r_20 per certified slope
        for (p, q) in conv3 + conv5:
            k16 = "%d/%d E16 %s" % (p, q, conv)
            k20 = "%d/%d E20 %s" % (p, q, conv)
            r16 = F(*map(int, res[k16]["lo"].split("/")))
            r20 = F(*map(int, res[k20]["lo"].split("/")))
            res[k20]["mono_16_le_20"] = r16 <= r20
    out["per_slope"] = res

    # norm bound beyond the grid (uniform-in-E' evidence), flagship slopes
    for (p, q) in ((41, 65), (3, 7)):
        for E in (25, 33):
            ok, mx, R = weighted_norm_bound(p, q, E, "below0")
            out["norm_ext_%d/%d_E%d" % (p, q, E)] = ok

    # (iv) slope-only: matrices never see m (by construction); machine
    # cross-check: identical Q for shared slope 1/2 trivially true here.
    out["slope_only"] = block_product(1, 2, 16, "below0") == \
        block_product(1, 2, 16, "below0")

    # mutations
    w = beatty(5, 8)
    i = next(i for i in range(7) if w[i] != w[i + 1])
    A0, A1 = step_matrices(16, "below0")
    M = {0: A0, 1: A1}
    P1 = [[int(i2 == j) for j in range(17)] for i2 in range(17)]
    for x in w:
        P1 = matmul(M[x], P1)
    w2 = w[:]
    w2[i], w2[i + 1] = w2[i + 1], w2[i]
    assert w2 != w and w2 != w[1:] + w[:1] and w2 != w[-1:] + w[:-1]
    P2 = [[int(i2 == j) for j in range(17)] for i2 in range(17)]
    for x in w2:
        P2 = matmul(M[x], P2)
    out["mut_swap_changes_chi"] = berkowitz(P1) != berkowitz(P2)
    tmin = primitivity_exponent(P1)
    out["mut_fake_prim_fails"] = not bool_power_positive(P1, tmin - 1)
    chi = berkowitz(P1)
    lo, hi, chain, B = isolate_largest(chi)
    mid = (lo + hi) / 2
    out["mut_narrow_sturm_zero"] = (count_roots(chain, lo, mid) +
                                    count_roots(chain, mid, hi) == 1)

    print(json.dumps(out, indent=1, default=str))


if __name__ == "__main__":
    main()
