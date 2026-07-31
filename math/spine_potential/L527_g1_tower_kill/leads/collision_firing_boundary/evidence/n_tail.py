#!/usr/bin/env python3
"""THEOREM N tail lemma: the argued-not-tabulated K > 90 range, closed.

Stdlib only; exact integers/Fractions; imports nothing from any other driver.

For the sqrt-schedule family (D_i = 22 + ceil(sqrt(i+1))), with n*(K) = the
first position n with P_n >= 2^K (choice-independent: filler interiors keep
P < 8/3 * 3/2 < 4, so the first crossing is on a main run and the block data
(D_i, m_i) are identical across {100,010}-fillers):

  LEMMA T1 (explicit envelope):  n*(K) <= F(K) for every K >= 40, where
      u(K) = q*K - 22,  q = certified upper bound on 1/lambda,
      F(K) = (2/3)*Lam*(u+1)^3 + (23*Lam + 2)*u^2 + u + 24,
      Lam  = certified upper bound on 1 + 3*lambda/(2 - lambda).
    Proof shape (walked on the lead page): the peak of block i is
    >= (3/2)^{D_i}, so the first block with D_i >= K/lambda has peak >= 2^K;
    for the sqrt schedule that block index is i* <= u^2, its start is
    r_{i*} <= sum_{j<i*} (Lam*D_j + 2), and D_j <= 23 + sqrt(j+1) gives the
    displayed cubic via sum sqrt <= (2/3)(u+1)^3.

  LEMMA T2 (tail domination):  F(K) < 2^{floor((K-2)/3)} for every K >= 65.
    Proof: exact check K = 65..210; for K >= 208, F(K+3) <= (u'/u)^3 F(K)
    <= 2 F(K) (checked exactly at the worst point K = 208, ratio decreasing
    in K), while the RHS exactly doubles every +3; induction.

  CONSEQUENCE (with THEOREM N's free-filler construction): any free-filler
  member whose complexity satisfies p_w(K) >= 2^{floor((K-2)/3)} has
  p_w(K) >= n*(K) for every K >= 65, hence Phi_{w,M}(p_w(K)) >= 2^K + 2 for
  every M >= 1 (P_{n*} >= 2^K and S >= 1/8 past block one), i.e. NO K >= 65
  fires: sup_K Theta_w(K) <= 2^{64} + 1 < infinity, with no argued gap.

Run: python3 n_tail.py
"""
import sys
from fractions import Fraction

NCHECK, FAIL = 0, []


def check(name, cond, extra=""):
    global NCHECK
    NCHECK += 1
    tag = "PASS" if cond else "FAIL"
    print(f"{tag} {name}" + (f" -- {extra}" if extra else ""))
    if not cond:
        FAIL.append(name)
    return cond


# ------------------------------------------------- certified constant brackets
CANDS = [(2, 1), (84, 53), (485, 306), (1054, 665), (24727, 15601),
         (176251, 111202), (301994, 190537)]
LO = max((Fraction(p, q) for p, q in CANDS if 3 ** q > 2 ** p))
HI = min((Fraction(p, q) for p, q in CANDS if 3 ** q < 2 ** p))
check("log2(3) bracket certified", LO < HI, f"{LO} < log2 3 < {HI}")
LAM_LO = LO - 1                    # lambda = log2(3/2) = log2(3) - 1
LAM_HI = HI - 1
Q_HI = 1 / LAM_LO                  # upper bound on 1/lambda
LAMBIG_HI = 1 + 3 * LAM_HI / (2 - LAM_HI)   # upper bound on Lam = 1 + 3l/g
check("q = 1/lambda upper bound < 1.70952", Q_HI < Fraction(170952, 100000),
      f"q_hi = {float(Q_HI):.6f}")
check("Lam upper bound < 2.2404", LAMBIG_HI < Fraction(22404, 10000),
      f"Lam_hi = {float(LAMBIG_HI):.6f}")
LO_N, LO_D = LO.numerator, LO.denominator
HI_N, HI_D = HI.numerator, HI.denominator


def ge3(O, n):
    if O * LO_N >= n * LO_D:
        return True
    if O * HI_N < n * HI_D:
        return False
    return 3 ** O >= 2 ** n


def u_of(K):
    return Q_HI * K - 22


def F_of(K):
    u = u_of(K)
    return (Fraction(2, 3) * LAMBIG_HI * (u + 1) ** 3
            + (23 * LAMBIG_HI + 2) * u * u + u + 24)


# ------------------------------------------------------- build (rigid variant)
def build_sqrt(nblocks):
    """Greedy rigid word on D_i = 22 + ceil(sqrt(i+1)); returns blocks with
    (D, m, start, peak_n, peak_O) -- choice-independent data."""
    blocks, N, O = [], 0, 0
    v = 1
    for i in range(nblocks):
        while v * v < i + 1:
            v += 1
        D = 22 + v
        m = 0
        while ge3(O + D + m + 1, N + D + 1 + 3 * (m + 1)):
            m += 1
        blocks.append(dict(D=D, m=m, start=N, peak_n=N + D, peak_O=O + D))
        N += D + 1 + 3 * m
        O += D + m
    return blocks


def n_star(blocks, K):
    """First position n with P_n >= 2^K: scan blocks for the first peak
    >= 2^K, then locate the exact crossing inside that run."""
    for b in blocks:
        if ge3(b["peak_O"], b["peak_n"] + K):
            r, Ob = b["start"], b["peak_O"] - b["D"]
            for t in range(1, b["D"] + 1):
                if ge3(Ob + t, r + t + K):
                    return r + t
            raise AssertionError("peak claimed but crossing not found")
    return None


# ================================================================== the checks
def main():
    # T1 empirically: n*(K) <= F(K) on the built word, K = 40..90, and the
    # values match entropy_wall.py's n*(K) table (choice-independence).
    conv_table = {40: 212700, 50: 522428, 60: 1009756, 63: 1194940,
                  65: 1316194, 70: 1726363, 80: 2717094, 90: 4026198}
    need_blocks = int((Q_HI * 90 - 21) ** 2) + 10
    blocks = build_sqrt(need_blocks)
    for K in sorted(conv_table):
        ns = n_star(blocks, K)
        check(f"T1 empirical: n*({K}) <= F({K})",
              ns is not None and Fraction(ns) <= F_of(K),
              f"n*={ns}, F={float(F_of(K)):.0f}")
        check(f"cross-check: n*({K}) == entropy_wall.py table value",
              ns == conv_table[K], f"mine={ns}, theirs={conv_table[K]}")

    # T1 structurally: the first block with D_i*lambda_lo >= K has index
    # i* <= u(K)^2 and peak >= 2^K, for K = 40..210 on the actual schedule.
    # Integer fast path: D*lam_lo >= K  <=>  D*(LO_N - LO_D) >= K*LO_D.
    ok_i, ok_peak = True, True
    big = build_sqrt(int((Q_HI * 210 - 21) ** 2) + 10)
    lam_num, lam_den = LO_N - LO_D, LO_D
    ptr = 0
    for K in range(40, 211):
        while big[ptr]["D"] * lam_num < K * lam_den:
            ptr += 1
        istar = ptr
        ok_i &= Fraction(istar) <= u_of(K) ** 2
        ok_peak &= ge3(big[istar]["peak_O"], big[istar]["peak_n"] + K)
        ok_peak &= big[istar]["start"] + big[istar]["D"] <= F_of(K)
    check("T1 structural: i* <= u(K)^2 and peak_{i*} >= 2^K and "
          "r_{i*}+D_{i*} <= F(K), K = 40..210", ok_i and ok_peak)

    # T2 direct: F(K) < 2^{floor((K-2)/3)} for K = 65..210 (exact Fractions).
    ok = all(F_of(K) < Fraction(2) ** ((K - 2) // 3) for K in range(65, 211))
    check("T2 direct: F(K) < 2^floor((K-2)/3) for K = 65..210", ok,
          f"F(65)={float(F_of(65)):.0f} vs 2^21={2 ** 21}")

    # T2 ratio: (u(K+3)/u(K))^3 <= 2 for all K >= 208 (ratio decreasing in K;
    # exact check at K = 208), and F(K+3) <= (u(K+3)/u(K))^3 * F(K) termwise.
    r208 = (u_of(211) / u_of(208)) ** 3
    check("T2 ratio at worst point: (u(211)/u(208))^3 <= 2", r208 <= 2,
          f"ratio^3 = {float(r208):.6f}")
    # decreasing: u(K+3)/u(K) = 1 + 3*q/u(K), u increasing in K
    check("T2 ratio decreasing: u increasing in K",
          u_of(209) > u_of(208) > 0)
    # termwise domination F(K+3) <= ratio^3 * F(K): each F term has degree
    # <= 3 in (u+1) or u with positive coefficient, and (u'+1)/(u+1) <= u'/u.
    okterm = True
    for K in (208, 300, 1000):
        u, up = u_of(K), u_of(K + 3)
        ratio3 = (up / u) ** 3
        okterm &= F_of(K + 3) <= ratio3 * F_of(K)
    check("T2 termwise: F(K+3) <= (u'/u)^3 F(K) at K = 208, 300, 1000",
          okterm)

    # The blocked-completion constants: S >= 1/8 after block one (from the
    # boundary bound P < 8/3), and x_{n*} >= 2^K(1 + 1/8) >= 2^K + 1 for
    # K >= 3 -- so Phi(p) >= 2^K + 2 whenever p >= n*(K), for every M >= 1.
    b0 = blocks[0]
    inc0 = Fraction(2 ** b0["start"], 3 * 3 ** 0)  # (1/3) P_{r_0}^{-1} = 1/3
    check("S increment at block 0 first one = 1/3 >= 1/8", inc0 >= Fraction(1, 8))

    print(f"CHECKS={NCHECK} FAILURES={len(FAIL)}")
    if FAIL:
        print("FAILED:", FAIL)
        sys.exit(1)


if __name__ == "__main__":
    main()
