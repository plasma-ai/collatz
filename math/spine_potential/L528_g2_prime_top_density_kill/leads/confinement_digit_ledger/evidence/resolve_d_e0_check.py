# 138.2
# RESOLVE's own independent verification of CONVERGE's THEOREM D and Lemma E0.
# Fresh implementation from the statements alone; shares no code with the
# attack driver or CONVERGE's scripts. Stdlib only, exact arithmetic.
#
# THEOREM D (unit-gap words, all depths >= 2; R_N = least residue of nu mod 2^N,
# S_N = sum_{k<N, w_k=1} 2^k 3^{-O_{k+1}}, y_N the anchor of R_N's orbit):
#   (D1) 0 < S_{N_j} < 5, and S equals the telescoped closed form
#        1 + sum_{i<j-1} q_i - q_{j-1}, q_i = 2^{p_i} 3^{-D_{i+1}}
#   (D2) R_{N_j} odd and R_{N_j} <= 2^{N_j} - 5 for all j >= 1
#        (v2(nu+1) = d_0, v2(nu+3) = 1 checked as the proof's route)
#   (D3) y_{N_j} = 3^{D_j} (R_{N_j} + S_{N_j}) / 2^{N_j} exactly, lies in
#        [1, 3^{D_j}), and equals rep_{3^{D_j}}(C_{N_j} * 2^{-N_j}) computed by
#        an independent modular inverse  [= L647's A1 on the word]
#        Phi_j := R + S strictly increasing
#   (D4) for the constructed realizer n = R_{N_J}: Phi_j <= n + 5, j <= J
#        [= L647's B1 on the word, no threshold]
# LEMMA E0 (actual positive orbits): 2^{N_j} z_{N_j} = 3^{D_j} (n+1) P_j with
#   P_j = prod_{i<j} (1 + 1/z_{p_i}) exactly, and sum_i 1/z_{p_i} <= 4/(n+1).
#
# Mutation controls (teeth): (M1) tightening D2 to <= 2^N - 7 must FAIL on the
# zero code (nu = -5 attains 2^N - 5); (M2) A1's rep identity with the carry
# shifted by one must FAIL.

import random
import sys
from fractions import Fraction

CHECKS = 0


def require(cond, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        print(f"FAIL: {label}")
        sys.exit(1)


def word_arrays(depths):
    """Parity word of the unit-gap block word 1^{d_0} 0 1^{d_1} 0 ... ."""
    w = []
    for d in depths:
        w.extend([1] * d)
        w.append(0)
    return w


def cylinder_data(w):
    """C_t, R_t per THEOREM.md section 0, my own recursion."""
    C, O = 0, 0
    Cs, Os = [0], [0]
    for t, wt in enumerate(w):
        C = 3**wt * C + wt * 2**t
        O += wt
        Cs.append(C)
        Os.append(O)
    return Cs, Os


def R_at(Cs, Os, t):
    """Least residue in [0, 2^t) of -C_t 3^{-O_t}."""
    m = 2**t
    inv3 = pow(3, -Os[t], m) if t > 0 else 0
    return (-Cs[t] * inv3) % m if t > 0 else 0


def orbit_T(x, steps):
    xs = [x]
    for _ in range(steps):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        xs.append(x)
    return xs


def check_word(depths, label, mutate_a1=None):
    J = len(depths)
    w = word_arrays(depths)
    Nj = [0]
    for d in depths:
        Nj.append(Nj[-1] + d + 1)
    Dj = [0]
    for d in depths:
        Dj.append(Dj[-1] + d)
    Cs, Os = cylinder_data(w)
    NJ = Nj[J]

    # deep residue once; prefix residues by reduction (limit consistency)
    R_deep = R_at(Cs, Os, NJ)

    # (D2) valuation route: v2(nu+1) = d_0, v2(nu+3) = 1  (computed mod 2^NJ)
    v1 = ((R_deep + 1) % 2**NJ)
    require(v1 != 0 and (v1 & -v1) == 2 ** depths[0], f"{label}: v2(nu+1)=d_0")
    v3 = ((R_deep + 3) % 2**NJ)
    require(v3 != 0 and (v3 & -v3) == 2, f"{label}: v2(nu+3)=1")

    # S series and q telescope, exact
    S = Fraction(0)
    S_at = {}
    for t, wt in enumerate(w):
        if wt:
            S += Fraction(2**t, 3 ** (Os[t] + 1))
        if t + 1 in Nj:
            S_at[t + 1] = S
    q = [Fraction(2 ** (Nj[i] + depths[i]), 3 ** Dj[i + 1]) for i in range(J)]

    prev_phi = None
    n_real = R_deep  # realizer of the whole J-block prefix
    for jx in range(1, J + 1):
        N, D = Nj[jx], Dj[jx]
        R = R_deep % 2**N
        require(R % 2 == 1, f"{label}: R odd at j={jx}")
        bound = 2**N - (7 if (mutate_a1 == "tight") else 5)
        if not R <= bound:
            if mutate_a1 == "tight":
                return "MUTATION_CAUGHT"
            require(False, f"{label}: R <= 2^N-5 at j={jx}")
        SN = S_at[N]
        require(0 < SN < 5, f"{label}: 0 < S < 5 at j={jx}")
        tele = 1 + sum(q[: jx - 1]) - q[jx - 1]
        require(SN == tele, f"{label}: telescope at j={jx}")
        # anchor: y = 3^D (R + S)/2^N exact and integral
        y = Fraction(3**D) * (R + SN) / 2**N
        require(y.denominator == 1, f"{label}: y integral at j={jx}")
        y = int(y)
        require(1 <= y < 3**D, f"{label}: y in [1,3^D) at j={jx}")
        # A1 by independent modular inverse
        M3 = 3**D
        carry = Cs[N] + (2**N if mutate_a1 == "shift" else 0)
        rep = (carry * pow(2, -N, M3)) % M3
        rep = rep if rep != 0 else M3
        if y != rep:
            if mutate_a1 == "shift":
                return "MUTATION_CAUGHT"
            require(False, f"{label}: A1 rep identity at j={jx}")
        # direct orbit cross-check of the anchor
        require(orbit_T(R, N)[N] == y, f"{label}: anchor by orbit at j={jx}")
        phi = R + SN
        require(prev_phi is None or phi > prev_phi, f"{label}: Phi strict incr")
        prev_phi = phi
        # (D4) B1 with the constructed realizer
        require(phi <= n_real + 5, f"{label}: B1 Phi <= n+5 at j={jx}")
    if mutate_a1:
        return "MUTATION_MISSED"

    # LEMMA E0 on the actual orbit of n_real over the realized prefix
    z0 = n_real + 1
    xs = orbit_T(n_real, NJ)
    P = Fraction(1)
    recip = Fraction(0)
    for jx in range(1, J + 1):
        # even step of block jx-1 sits at p = N_{jx-1} + d_{jx-1}
        p = Nj[jx - 1] + depths[jx - 1]
        zp = xs[p] + 1
        P *= 1 + Fraction(1, zp)
        recip += Fraction(1, zp)
        zN = xs[Nj[jx]] + 1
        require(
            Fraction(2 ** Nj[jx]) * zN == Fraction(3 ** Dj[jx]) * z0 * P,
            f"{label}: E0 factorisation at j={jx}",
        )
    require(recip <= Fraction(4, z0), f"{label}: E0 bank sum <= 4/(n+1)")
    return "OK"


def main():
    rng = random.Random(1382)
    words = []
    # corner family: 220 random codes over d in {2,3}, 24 blocks
    for i in range(220):
        words.append(([2 + rng.randint(0, 1) for _ in range(24)], f"rand{i}"))
    # the zero code (nu = -5, attains R = 2^N - 5) and the one code
    words.append(([2] * 24, "zero-code"))
    words.append(([3] * 20, "one-code"))
    # beyond the corner family: unbounded depths, still unit gap, d >= 2
    words.append(([2 + (j % 5) for j in range(20)], "mod5"))
    words.append(([2 + j for j in range(14)], "growing"))
    words.append(([2, 7, 2, 2, 11, 2, 3, 2, 2, 13, 2, 2], "spiky"))

    for depths, label in words:
        require(all(d >= 2 for d in depths), f"{label}: depths >= 2")
        require(check_word(depths, label) == "OK", f"{label}: main pass")

    # mutation controls
    require(
        check_word([2] * 24, "zero-code", mutate_a1="tight") == "MUTATION_CAUGHT",
        "M1: R <= 2^N-7 must fail on the zero code",
    )
    require(
        check_word([2, 3, 2, 2, 3], "m2", mutate_a1="shift") == "MUTATION_CAUGHT",
        "M2: shifted-carry A1 must fail",
    )

    print("138.2")
    print(f"resolve D/E0 independent check: {len(words)} words "
          f"({sum(len(d) for d, _ in words)} blocks), {CHECKS} checks")
    print("D1 telescope+range, D2 residue floor, D3 A1 rep identity + anchor-"
          "by-orbit + Phi strict, D4 B1, E0 exact factorisation + bank: all held")
    print("mutations caught: 2/2 (tightened floor on zero code; shifted carry)")
    print("RESOLVE D/E0 CHECK PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
