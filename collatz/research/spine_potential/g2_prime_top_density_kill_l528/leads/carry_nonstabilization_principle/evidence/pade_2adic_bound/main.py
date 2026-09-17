"""The successor-Pade bar for the 2-adic value T_pf(128/243): transfer
identities, the corrected crossing criterion, and an unconditional
certified height bound.

Proposed evidence home:
collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/
carry_nonstabilization_principle/evidence/pade_2adic_bound/main.py

Everything is exact integer/Fraction arithmetic; floats appear only in
printed log2 displays, never in an inequality.

PART 1 — the affine transfer (the prior-art bridge).  With xi = xi^pf
(this page's word: xi_{4k}=0, xi_{4k+2}=1, xi_{2k+1}=xi_k) and u the
regular-paperfolding 0/1 code of `routes/moved_corner_residue_pincer`
(u_{4n}=1, u_{4n+2}=0, u_{2n+1}=u_n), G(z) = sum u_n z^n:

  (a) u_n = 1 - xi_n            (checked to n = 2000);
  (b) G = 1/(1-z^4) + z G(z^2)  (Bugeaud-Yao (4.6) at (alpha,beta)=(0,2),
                                 checked to z^2000);
  (c) T_pf = 2G - 1/(1-z)       (checked to z^2000);
  (d) 1/(1 - 128/243) = 243/115, so T_pf(128/243) = 2 G(128/243) - 243/115
      is a Q-affine bijection: T_pf(alpha) is irrational (transcendental)
      in Q_2 iff G(alpha) is;
  (e) xi_n = [oddpart(n+1) mod 4 == 3] on 2^17 letters — the page's
      textbook-equivalence sentence, at its 0-indexed alignment.  (The
      same-index rendering xi_n = [oddpart(n) mod 4 != 1] fails at n = 2;
      any cross-check must use the (n+1) alignment.)

PART 2 — the corrected criterion, 2-adic value only.  The page defines
T_xi(alpha) as the 2-ADIC sum (a unit in Z_2).  A rational equal to that
2-adic sum need NOT equal the real sum, so a crossing argument may use
the series' 2-adic valuation but only plain integer sizes on the
archimedean side — the alpha^R smallness of the REAL remainder is not
available.  Correct form:

  CRITERION.  Let A_d, B_d in Z[z], deg <= d, R_d = B_d T_pf - A_d =
  sum_{n>=R} r_n z^n with R > d (automatic when A_d is the degree-<=d
  truncation of B_d T_pf).  Put a_d := 3^{5d} A_d(alpha) in Z,
  b_d := 3^{5d} B_d(alpha) in Z.  If v_2(r_R) <= 6 and the 2-adic value
  T_pf(alpha) = p/q in lowest terms (p, q odd, since the value is a
  2-adic unit), then m_d := p b_d - q a_d is a NONZERO integer with

     v_2(m_d) = 7R + v_2(r_R),   |m_d| <= max(|p|,|q|) (|a_d|+|b_d|),

  hence  max(|p|,|q|) >= 2^{7R + v_2(r_R)} / (|a_d| + |b_d|) =: B*(d).

  PROOF.  2-adically p/q = T_pf(alpha) gives m_d = q 3^{5d} R_d(alpha),
  and v_2(r_n alpha^n) = v_2(r_n) + 7n, so v_2(R_d(alpha)) = 7R + v_2(r_R)
  exactly when v_2(r_R) <= 6 (every later term has v_2 >= 7(R+1)); v_2(q)=0.
  Finite valuation forces m_d != 0, so |m_d| >= 2^{v_2(m_d)}.  The size
  bound is the triangle inequality on integers.  QED

  NONVANISHING is needed and is not supplied by the page's own remark
  (B T - A != 0 as a SERIES gives nothing at the point); v_2(r_R) <= 6 is
  a pointwise certificate.

  RATE.  log2 B*(d) = 7R + v_2(r_R) - log2(|a_d|+|b_d|), and
  |a_d|+|b_d| <= 3^{5d} * S * (1 + 243/115) with S = sum_i |b_i|, so the
  operative quantity is 7R - d log2(243) - log2 S: with the generic Pade
  order R = 2d+1 the height budget is log2 S < (14 - log2 243) d
  = 6.0752 d.  The page's stated bar (ord/deg > log2(243)/7 = 1.1321...
  with e^{o(d)} heights) is exactly the o(d)-height corner of this
  two-parameter region.

  (For comparison the script also prints the JOINT-hypothesis figure
  3^{5(R-d)} 115/(243 S) — valid only for a rational equal to BOTH the
  real and the 2-adic sums, where the real remainder supplies alpha^R;
  that stronger reading is NOT the page's instance.)

PART 3 — measurement.  For d = 1..110 the primitive integer [d/d] Pade
denominators of T_pf: order conditions re-checked directly (independent
of the solver), v_2(r_R) in {1,...,6} at every d (110/110 certified),
R = 2d+1 for d >= 6, log2 S <= d, and the best certified bound printed.

Run:  python3 main.py
"""

from fractions import Fraction
from math import log2

N = 2000


def xi_word(n):
    xi = [0] * n
    for i in range(n):
        if i % 2 == 1:
            xi[i] = xi[i // 2]
        elif i % 4 == 0:
            xi[i] = 0
        else:
            xi[i] = 1
    return xi


def u_word(n):
    u = [0] * n
    for i in range(n):
        if i % 2 == 1:
            u[i] = u[i // 2]
        elif i % 4 == 0:
            u[i] = 1
        else:
            u[i] = 0
    return u


def oddpart(n):
    while n % 2 == 0:
        n //= 2
    return n


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def pade_denominator(tt, d):
    """Primitive integer B, deg <= d, killing z^{d+1}..z^{2d} of B*T;
    exact rational elimination."""
    rows = [[Fraction(tt[d + k - i]) if 0 <= d + k - i < len(tt)
             else Fraction(0) for i in range(d + 1)]
            for k in range(1, d + 1)]
    ncols, pivots, r = d + 1, [], 0
    for c in range(ncols):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = rows[r][c]
        rows[r] = [x / inv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        pivots.append(c)
        r += 1
        if r == len(rows):
            break
    free = [c for c in range(ncols) if c not in pivots]
    if not free:
        return None
    fc = free[0]
    sol = [Fraction(0)] * ncols
    sol[fc] = Fraction(1)
    for i, c in enumerate(pivots):
        sol[c] = -rows[i][fc]
    den = 1
    for x in sol:
        den = den * x.denominator // gcd(den, x.denominator)
    ints = [int(x * den) for x in sol]
    g0 = 0
    for x in ints:
        g0 = gcd(g0, abs(x))
    return [x // g0 for x in ints] if g0 else None


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def main():
    fails = 0

    def check(label, ok):
        nonlocal fails
        print(f"{label} : {ok}")
        if not ok:
            fails += 1

    xi = xi_word(N)
    u = u_word(N)
    check("(a) u_n = 1 - xi_n, n < %d" % N,
          all(u[i] == 1 - xi[i] for i in range(N)))

    g = u[:]
    gz2 = [0] * N
    for s in range(N):
        if 2 * s + 1 < N:
            gz2[2 * s + 1] = g[s]
    diff = [g[i] - gz2[i] for i in range(N)]
    lhs = [0] * N
    for i in range(N):
        lhs[i] += diff[i]
        if i + 4 < N:
            lhs[i + 4] -= diff[i]
    check("(b) (1-z^4)(G - zG(z^2)) == 1 to z^%d" % N,
          lhs[0] == 1 and all(c == 0 for c in lhs[1:]))

    t = [1 if b == 0 else -1 for b in xi]
    check("(c) T_pf = 2G - 1/(1-z) to z^%d" % N,
          all(t[i] == 2 * g[i] - 1 for i in range(N)))

    check("(d) 1/(1-128/243) == 243/115",
          Fraction(1) / (1 - Fraction(128, 243)) == Fraction(243, 115))

    M = 1 << 17
    xibig = xi_word(M)
    check("(e) xi_n == [oddpart(n+1) mod 4 == 3] on 2^17 letters",
          all(xibig[i] == (1 if oddpart(i + 1) % 4 == 3 else 0)
              for i in range(M)))

    # ---- Part 3: the sweep ----
    DMAX = 110
    NTERMS = 4 * DMAX + 40
    tt = t[:NTERMS] if len(t) >= NTERMS else t + [0] * (NTERMS - len(t))
    assert len(t) >= NTERMS

    print()
    print("d, R, v2(rR), log2 S, log2(|a_d|+|b_d|), log2 B*(2-adic), "
          "log2 q_joint (comparison only)")
    best = (0, 0.0)
    ncert = 0
    nrows = 0
    v2seen = set()
    for d in range(1, DMAX + 1):
        B = pade_denominator(tt, d)
        if B is None:
            continue
        need = 3 * d + 20
        prod = [0] * need
        for i, bi in enumerate(B):
            if bi:
                for j in range(min(len(tt), need - i)):
                    prod[i + j] += bi * tt[j]
        A = prod[: d + 1]
        rem = prod[:]
        for i in range(d + 1):
            rem[i] = 0
        R = next((i for i, c in enumerate(rem) if c), need)
        if R >= need:
            continue
        nrows += 1
        rR = rem[R]
        assert all(rem[i] == 0 for i in range(d + 1, R))   # order re-check
        assert R > d
        S = sum(abs(b) for b in B)
        b_d = sum(bi * (2 ** (7 * i)) * (3 ** (5 * (d - i)))
                  for i, bi in enumerate(B))
        a_d = sum(ai * (2 ** (7 * i)) * (3 ** (5 * (d - i)))
                  for i, ai in enumerate(A))
        denom = abs(a_d) + abs(b_d)
        cert = v2(rR) <= 6
        v2seen.add(v2(rR))
        if cert:
            ncert += 1
        bstar_log = 7 * R + v2(rR) - log2(denom)
        joint = Fraction(3 ** (5 * (R - d)) * 115, 243 * S)
        joint_log = log2(joint.numerator) - log2(joint.denominator)
        if cert and bstar_log > best[1]:
            best = (d, bstar_log)
        if d <= 10 or d % 10 == 0 or d >= DMAX - 3:
            print(f"d={d:>4} R={R:>4} v2(rR)={v2(rR)} cert={str(cert):>5} "
                  f"log2S={log2(S):>8.3f} log2(|a|+|b|)={log2(denom):>9.3f} "
                  f"log2B*={bstar_log:>8.2f} joint={joint_log:>8.2f}")

    print()
    print(f"rows: {nrows}; certified nonvanishing (v2(rR)<=6): {ncert}; "
          f"v2(rR) values seen: {sorted(v2seen)}")
    print(f"BEST CERTIFIED 2-ADIC BOUND: at d={best[0]}: if the 2-adic value "
          f"T_pf(128/243) = p/q in lowest terms then "
          f"max(|p|,|q|) > 2^{best[1]:.1f}")
    print()
    print("ALL CHECKS PASS" if fails == 0 else f"FAILURES: {fails}")
    raise SystemExit(0 if fails == 0 else 1)


if __name__ == "__main__":
    main()
