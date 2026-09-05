#!/usr/bin/env python3
"""Exact-arithmetic checks for the survey 03_phi_j_growth_shapes.

Everything is exact integer / Fraction arithmetic; no floats anywhere.
Checks (each prints PASS/FAIL; exit 0 iff all pass):

  A. Block-word engine vs forward T-run: the j-prefix cylinder is one
     residue class mod 2^{N_j}; its least positive member n_min(j) is
     realized (its T-orbit follows the block word for j blocks with
     exact depths and gaps); nesting and monotonicity of n_min.
  B. Seed-series identity: n_min(j) = (-Gamma_j read 2-adically) mod
     2^{N_j}, where Gamma_j = c_j/3^{D_j} and the increment form
     Gamma_j = sum_{i<j} 2^{N_i}(3^{d_{i+1}}-2^{d_{i+1}})/3^{D_{i+1}}.
  C. Thue-Morse immune-family reduction: with eps_{i+1} = t_i (TM),
     the 2-adic seed satisfies
        n*(W_TM) = -287/115 + (4/27) F(128/243)  in Z_2,
     F(z) = sum_m t_m z^m the TM generating function.
  D. Corner (gap-one, depth {1,2}) TM-reset reduction:
        n*corner(TM resets) = 319/13 - (16/81) F(256/243)  in Z_2.
  E. Fire-set / n_min growth table for W_TM (digit non-stabilization
     through the computed horizon; corroboration only, never proof).
  F. Mutation teeth: (i) twin deposit sign gives exactly the negated
     seed (negation transport) and breaks the plus identity;
     (ii) dropping the (2/3)^{E_i} factor breaks B;
     (iii) mis-stating the TM balance (s_{2m}=m+1) breaks C.
"""

from fractions import Fraction
import sys

CHECKS = []


def check(name, ok):
    CHECKS.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name)


# ---------- generic block-word machinery (L647 conventions) ----------

def block_data(blocks):
    """blocks: list of (d, g). Returns lists c_j, N_j, D_j for j=0..J."""
    c, N, D = [0], [0], [0]
    for (d, g) in blocks:
        c.append(3 ** d * c[-1] + 2 ** N[-1] * (3 ** d - 2 ** d))
        N.append(N[-1] + d + g)
        D.append(D[-1] + d)
    return c, N, D


def cylinder_min(c_j, N_j, D_j):
    """least positive member of the j-prefix cylinder:
    n == -c_j * 3^{-D_j} (mod 2^{N_j})."""
    M = 2 ** N_j
    inv3 = pow(3 ** D_j, -1, M)
    r = (-c_j * inv3) % M
    return r if r != 0 else M


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def follows_blocks(n, blocks):
    """Does the T-orbit of n follow the block word exactly
    (d odd steps then g even steps per block)?"""
    x = n
    for (d, g) in blocks:
        for _ in range(d):
            if x % 2 == 0:
                return False
            x = T(x)
        for _ in range(g):
            if x % 2 == 1:
                return False
            x = T(x)
    return True


# ---------- A + B on assorted words ----------

def thue_morse(n_terms):
    t = [0]
    while len(t) < n_terms:
        t = t + [1 - b for b in t]
    return t[:n_terms]


def run_engine_checks():
    tm = thue_morse(4096)
    words = {
        "immune_tm": [(2 + tm[i], 1) for i in range(40)],
        "immune_alt": [(2 + (i % 2), 1) for i in range(40)],
        "corner_tm_resets": None,  # built below
        "mixed": [(1, 1), (2, 1), (3, 2), (1, 3), (2, 1), (5, 1),
                  (2, 2), (1, 1), (4, 1), (2, 1)],
    }
    # corner word from TM resets: per return one depth-2 block then r_K
    # depth-1 blocks, all gaps 1
    corner = []
    for K in range(24):
        corner.append((2, 1))
        for _ in range(tm[K]):
            corner.append((1, 1))
    words["corner_tm_resets"] = corner

    for name, blocks in words.items():
        c, N, D = block_data(blocks)
        J = len(blocks)
        ok_nest, ok_real, ok_mono, ok_ser = True, True, True, True
        prev = None
        # seed series partial sums as exact fractions
        S = Fraction(0)
        for j in range(1, J + 1):
            nm = cylinder_min(c[j], N[j], D[j])
            # MASTER: x = (3^D n + c)/2^N must be a positive integer
            num = 3 ** D[j] * nm + c[j]
            if num % 2 ** N[j] != 0 or num <= 0:
                ok_real = False
            if prev is not None:
                if nm % 2 ** N[j - 1] != prev % 2 ** N[j - 1]:
                    ok_nest = False
                if nm < prev:
                    ok_mono = False
            prev = nm
            # series increment: 2^{N_{j-1}} (3^{d_j}-2^{d_j}) / 3^{D_j}
            d = blocks[j - 1][0]
            S += Fraction(2 ** N[j - 1] * (3 ** d - 2 ** d), 3 ** D[j])
            # check S == Gamma_j = c_j / 3^{D_j} exactly
            if S != Fraction(c[j], 3 ** D[j]):
                ok_ser = False
            # 2-adic reduction of -S equals the cylinder rep
            M = 2 ** N[j]
            r = (-S.numerator * pow(S.denominator, -1, M)) % M
            if r == 0:
                r = M
            if r != nm:
                ok_ser = False
        # forward realization for a shortened prefix (values get big fast)
        jj = min(J, 12)
        c2, N2, D2 = block_data(blocks[:jj])
        nm = cylinder_min(c2[jj], N2[jj], D2[jj])
        ok_follow = follows_blocks(nm, blocks[:jj])
        check(f"[A] {name}: cylinder realized + nested + n_min monotone",
              ok_real and ok_nest and ok_mono and ok_follow)
        check(f"[B] {name}: Gamma series identity + 2-adic reduction = n_min",
              ok_ser)


# ---------- C: the TM immune-family Mahler-value identity ----------

def two_adic_of_fraction(fr, M):
    """fr = p/q with q odd; return the 2-adic reduction mod 2^M in [0,2^M)."""
    mod = 2 ** M
    return (fr.numerator % mod) * pow(fr.denominator, -1, mod) % mod


def F_value_mod(z, M, t):
    """F(z) = sum t_m z^m 2-adically mod 2^M; z Fraction with |z|_2 = 2^-v."""
    v = 0
    zn = Fraction(z)
    while zn.numerator % 2 == 0:
        zn = zn / 2
        v += 1
    terms = M // v + 3
    S = Fraction(0)
    zp = Fraction(1)
    for m in range(terms):
        if t[m]:
            S += zp
        zp *= z
    return two_adic_of_fraction(S, M)


def run_tm_identity():
    tm = thue_morse(4096)
    # immune family word: eps_{i+1} = t_i, blocks (2+eps, 1)
    J = 220
    blocks = [(2 + tm[i], 1) for i in range(J)]
    c, N, D = block_data(blocks)
    nm = cylinder_min(c[J], N[J], D[J])
    M = min(N[J], 700)
    lhs = nm % 2 ** M
    lam = Fraction(128, 243)
    Fv = F_value_mod(lam, M, tm)
    rhs_fr_const = Fraction(-287, 115)
    rhs = (two_adic_of_fraction(rhs_fr_const, M)
           + two_adic_of_fraction(Fraction(4, 27), M) * Fv) % 2 ** M
    check(f"[C] TM immune identity mod 2^{M}: "
          f"n* = -287/115 + (4/27) F(128/243)", lhs == rhs)

    # h-constant re-derivation guard (the pair-collapse coefficients)
    h0 = (1 - Fraction(4, 9)) + Fraction(8, 9) * (1 - Fraction(8, 27))
    h1 = (1 - Fraction(8, 27)) + Fraction(8, 9) * Fraction(2, 3) * (1 - Fraction(4, 9))
    check("[C] pair coefficients h0=287/243, h1=251/243, h0-h1=4/27... "
          "(h0-h1 = 36/243)",
          h0 == Fraction(287, 243) and h1 == Fraction(251, 243)
          and h0 - h1 == Fraction(36, 243))
    return blocks, c, N, D, nm


# ---------- D: corner TM-reset identity ----------

def run_corner_identity():
    tm = thue_morse(4096)
    K = 150  # returns
    blocks = []
    for k in range(K):
        blocks.append((2, 1))
        for _ in range(tm[k]):
            blocks.append((1, 1))
    c, N, D = block_data(blocks)
    J = len(blocks)
    nm = cylinder_min(c[J], N[J], D[J])
    M = min(N[J], 560)
    lhs = nm % 2 ** M
    mu = Fraction(256, 243)
    Fv = F_value_mod(mu, M, tm)
    rhs = (two_adic_of_fraction(Fraction(319, 13), M)
           - two_adic_of_fraction(Fraction(16, 81), M) * Fv) % 2 ** M
    check(f"[D] corner TM-reset identity mod 2^{M}: "
          f"n* = 319/13 - (16/81) F(256/243)", lhs == rhs)
    # H-coefficients
    H0 = Fraction(5, 9) + Fraction(8, 9) * Fraction(23, 27)
    H1 = Fraction(23, 27) + Fraction(8, 9) * Fraction(4, 3) * Fraction(5, 9)
    check("[D] corner pair coefficients H0=319/243, H1=367/243",
          H0 == Fraction(319, 243) and H1 == Fraction(367, 243))


# ---------- E: fire set / n_min growth ----------

def run_fire_table(blocks, c, N, D):
    J = len(blocks)
    rows = []
    fires_hi = 0
    prev = None
    for j in range(1, J + 1):
        nm = cylinder_min(c[j], N[j], D[j])
        if prev is not None and nm != prev:
            fires_hi = nm.bit_length() - 1
        prev = nm
        if j % 20 == 0 or j == J:
            rows.append((j, N[j], nm.bit_length()))
    print("    j    N_j   bits(n_min)")
    for r in rows:
        print("  %4d  %5d  %6d" % r)
    # non-stabilization through horizon: top fire within last 60 positions
    check("[E] TM fire set reaches within 60 bits of horizon "
          f"(top fire at bit {fires_hi}, horizon N_J={N[J]})",
          fires_hi >= N[J] - 60)


# ---------- F: mutation teeth ----------

def run_mutations():
    tm = thue_morse(4096)
    J = 40
    blocks = [(2 + tm[i], 1) for i in range(J)]

    # (i) twin deposit sign: c^- has the deposit subtracted; seed negates
    c, N, D = block_data(blocks)
    cm, Nm, Dm = [0], [0], [0]
    for (d, g) in blocks:
        cm.append(3 ** d * cm[-1] - 2 ** Nm[-1] * (3 ** d - 2 ** d))
        Nm.append(Nm[-1] + d + g)
        Dm.append(Dm[-1] + d)
    ok = True
    for j in (10, 25, 40):
        M = 2 ** N[j]
        plus = (-c[j] * pow(3 ** D[j], -1, M)) % M
        minus = (-cm[j] * pow(3 ** Dm[j], -1, M)) % M
        if (plus + minus) % M != 0:
            ok = False
    check("[F] twin tooth: minus-lane seed is exactly the negated seed "
          "(negation transport; plus identity fails on the twin)", ok)

    # (ii) drop the (2/3)^{E_i} factor from the series -> mismatch
    S = Fraction(0)
    Ei = 0
    bad_matches = 0
    for i in range(J):
        d = 2 + tm[i]
        # WRONG series: use exponents 3i (dropping E_i) in the 2-power
        S += Fraction(2 ** (3 * i) * (3 ** d - 2 ** d), 3 ** D[i + 1])
        Ei += tm[i]
    M = 2 ** N[J]
    r = (-S.numerator * pow(S.denominator, -1, M)) % M
    nm = cylinder_min(c[J], N[J], D[J])
    check("[F] dropped-(2/3)^E tooth: mutated series no longer matches n_min",
          r != nm)

    # (iii) wrong TM balance s_{2m} = m+1 -> identity constants shift, fails
    Mm = 300
    lam = Fraction(128, 243)
    Fv = F_value_mod(lam, Mm, tm)
    nm_big_blocks = [(2 + tm[i], 1) for i in range(140)]
    cb, Nb, Db = block_data(nm_big_blocks)
    nmb = cylinder_min(cb[140], Nb[140], Db[140]) % 2 ** Mm
    # mutate: multiply the F-coefficient by the spurious extra (2/3)
    rhs_bad = (two_adic_of_fraction(Fraction(-287, 115), Mm)
               + two_adic_of_fraction(Fraction(4, 27) * Fraction(2, 3), Mm)
               * Fv) % 2 ** Mm
    check("[F] balance tooth: s_{2m}=m+1 variant (extra 2/3 on the "
          "F-coefficient) fails the identity", rhs_bad != nmb)


def main():
    run_engine_checks()
    blocks, c, N, D, nm = run_tm_identity()
    run_corner_identity()
    run_fire_table(blocks, c, N, D)
    run_mutations()
    bad = [n for n, ok in CHECKS if not ok]
    print()
    if bad:
        print(f"SEED SERIES DRIVER FAIL: {len(bad)} failing check(s)")
        sys.exit(1)
    print(f"SEED SERIES DRIVER PASS: {len(CHECKS)} exact checks green")
    sys.exit(0)


if __name__ == "__main__":
    main()
