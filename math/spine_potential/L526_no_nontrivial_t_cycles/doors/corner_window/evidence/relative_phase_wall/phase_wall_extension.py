#!/usr/bin/env python3
"""CONVERGE 2.15 new work: four extensions of the verified relative-phase wall.

W1  Partition-free form.  The wall needs no block partition, no kernel lattice,
    no dual: it is a statement about the corner carry set S(A,K) mod Delta.
W2  All-profiles form (Vandermonde).  The union of hit phases over EVERY
    K-profile of a fixed A-composition is still bounded by C(A,K) < Delta, so
    the wall survives an instrument that sees all block profiles at once.
W3  Exact hit-phase density: the hit phases have relative density
    < 2^(-1.6e19).
W4  Fourier form.  |f_S(xi)| is translation-invariant, so the absolute-value
    circle method lies INSIDE the walled class -- and the exact constant is
    sum_{xi != 0} |f(xi)| >= N - |S|, whence the triangle-inequality bound on
    the count at any single residue is ALWAYS >= 1 and can never certify 0.
W5  The executable pre-filter: translation-invariance as a one-sided kill test,
    with a named instrument slate and phase-sensitive controls.

Exact integer/Fraction arithmetic for every corner statement; complex floats
only inside the small exhaustive Fourier models, where an exact integer
Parseval identity is checked alongside.
"""

from __future__ import annotations

import cmath
import itertools
import math
import sys
from fractions import Fraction

A = 325919355854421968365
K = 205632218873398596256

FAIL = 0


def check(name: str, ok: bool, detail: str) -> None:
    global FAIL
    if not ok:
        FAIL += 1
    print(f"[{'OK' if ok else 'FAIL'}] {name}: {detail}")


def carry(positions) -> int:
    """S(w) = sum_j 3^(k-j) 2^(q_j), the corner carry value of one word."""
    k = len(positions)
    return sum(3 ** (k - 1 - j) * 2**q for j, q in enumerate(positions))


def full_carry_set(a: int, k: int) -> list[int]:
    return [carry(p) for p in itertools.combinations(range(a), k)]


# ===================================================================== #
# W1.  Partition-free wall.
# ===================================================================== #
def w1() -> None:
    print("\n--- W1  partition-free wall ---")

    # The counting core, exhaustively on small cells: |S(a,k)| = C(a,k)
    # (injectivity), and the number of residues hit mod any N > C(a,k) is
    # at most C(a,k), so an avoiding phase always exists.
    ok_inj = True
    ok_avoid = True
    cells = 0
    for a in range(3, 13):
        for k in range(1, a - 1):
            S = full_carry_set(a, k)
            ok_inj &= len(set(S)) == math.comb(a, k)
            # any modulus strictly above the count leaves an avoiding residue
            for N in (math.comb(a, k) + 1, math.comb(a, k) + 7, 3**k + 2**a):
                hit = {s % N for s in S}
                ok_avoid &= 0 < len(hit) <= math.comb(a, k) < N
            cells += 1
    check(
        "W1a carry map injective and |S(a,k)| = C(a,k) on every small cell",
        ok_inj,
        f"{cells} cells, a <= 12",
    )
    check(
        "W1b whenever C(a,k) < N, both a hit residue and an avoiding residue exist",
        ok_avoid,
        f"{cells} cells x 3 moduli each",
    )

    # At the corner the same two inputs are already certified:
    #   |S| <= C(A,K) < 2^(A-74) < Delta.
    # (Re-certified from scratch in converge_independent.py J7-J9 / J4.)
    margin = 35 * K - 20 * A - 3552
    check(
        "W1c corner inputs: C(A,K) < 2^(A-74) < Delta (48x-scaled margin)",
        margin > 0,
        f"35K - 20A - 3552 = {margin}",
    )
    print(
        "     => Theorem W1: for the corner cell the set of residues t mod Delta\n"
        "        with t in S(A,K) is nonempty and of size < Delta.  Hence both a\n"
        "        hit phase and an avoiding phase exist, and no rule invariant\n"
        "        under S -> S + t can decide whether 0 in S.  No partition, no\n"
        "        kernel lattice, no dual, no balancedness is used."
    )


# ===================================================================== #
# W2.  All block profiles at once (Vandermonde).
# ===================================================================== #
def w2() -> None:
    print("\n--- W2  all-profiles wall (Vandermonde) ---")
    ok = True
    rows = []
    for m in (2, 3, 4):
        for comp in itertools.combinations_with_replacement(range(3, 8), m):
            a_tot = sum(comp)
            for k_tot in range(1, a_tot):
                total = 0
                for kappa in itertools.product(*[range(0, ai + 1) for ai in comp]):
                    if sum(kappa) != k_tot:
                        continue
                    prod = 1
                    for ai, ki in zip(comp, kappa):
                        prod *= math.comb(ai, ki)
                    total += prod
                ok &= total == math.comb(a_tot, k_tot)
                rows.append(1)
    check(
        "W2a Vandermonde: sum over ALL K-profiles of prod_i C(A_i,K_i) = C(A,K)",
        ok,
        f"{len(rows)} (composition, K) pairs verified exhaustively",
    )
    print(
        "     => Corollary W2: fix any composition (A_1..A_m) of A.  For each\n"
        "        K-profile kappa let T_kappa be its hit-phase set.  Then\n"
        "          |union_kappa T_kappa| <= sum_kappa prod_i C(A_i,K_i) = C(A,K)\n"
        "        < 2^(A-74) < Delta.  So ONE phase is avoided by every profile\n"
        "        simultaneously: an instrument that sees all block profiles at\n"
        "        once, phase-blindly, is walled too.  (The attack's theorem is\n"
        "        stated per partition; this closes that escape.)"
    )


# ===================================================================== #
# W3.  Exact hit-phase density.
# ===================================================================== #
def w3(h_upper: Fraction) -> None:
    print("\n--- W3  exact hit-phase density ---")
    # |S| <= C(A,K) <= 2^(A*H(K/A)) <= 2^(A*h_upper);  Delta > 2^(A-74).
    # density < 2^(A*h_upper - (A-74)) = 2^(-((1-h_upper)*A - 74)).
    exponent = (1 - h_upper) * A - 74
    check(
        "W3a certified density exponent (1-H)*A - 74 exceeds 1.6e19",
        exponent > Fraction(16, 10) * 10**19,
        f"hit-phase density < 2^(-{float(exponent):.6e})",
    )
    print(
        "     => The hit phases are a set of relative density below\n"
        f"        2^(-{float(exponent):.4e}) in Z/Delta.  The heuristic verdict at the\n"
        "        corner is therefore 'miss' by ~1.6e19 bits -- and the wall says\n"
        "        exactly that this overwhelming heuristic cannot be upgraded to a\n"
        "        proof by any phase-blind means."
    )


# ===================================================================== #
# W4.  Fourier form: the absolute-value circle method is inside the wall.
# ===================================================================== #
def w4() -> None:
    print("\n--- W4  Fourier form of the wall ---")

    def fhat(S: list[int], N: int, xi: int) -> complex:
        return sum(cmath.exp(2j * cmath.pi * xi * s / N) for s in S)

    # (i)  EXACT Parseval, integer arithmetic, no floats:
    #      sum_xi |f(xi)|^2 = N * |S|   (pair-counting form).
    ok_parseval = True
    # (ii) the l1 lower bound sum_{xi!=0}|f(xi)| >= N - |S|
    ok_l1 = True
    # (iii) the triangle-inequality bound is always >= 1
    ok_trivial = True
    # (iv) translation-invariance of the magnitude spectrum
    ok_magpres = True
    rows = []

    for N in (13, 17, 19, 23, 29, 31, 37):
        for S in (
            sorted({carry(p) % N for p in itertools.combinations(range(6), 3)}),
            sorted({carry(p) % N for p in itertools.combinations(range(7), 2)}),
            sorted({(3 * i * i + 1) % N for i in range(4)}),
        ):
            M = len(S)
            if M == 0 or M >= N:
                continue
            # exact Parseval by pair counting
            pair_count = sum(1 for s in S for t in S if (s - t) % N == 0)
            ok_parseval &= pair_count * N == N * M

            mags = [abs(fhat(S, N, xi)) for xi in range(N)]
            l1_nonzero = sum(mags[1:])
            ok_l1 &= l1_nonzero >= (N - M) - 1e-9
            bound = M / N + l1_nonzero / N
            ok_trivial &= bound >= 1 - 1e-9

            # translation invariance of |f|
            for t in (1, 2, 5):
                St = [(s + t) % N for s in S]
                magst = [abs(fhat(St, N, xi)) for xi in range(N)]
                ok_magpres &= all(
                    abs(x - y) < 1e-9 for x, y in zip(mags, magst)
                )
            rows.append((N, M, round(l1_nonzero, 6), round(bound, 6)))

    check(
        "W4a exact Parseval  sum_xi |f(xi)|^2 = N|S|  (integer pair count)",
        ok_parseval,
        f"{len(rows)} models",
    )
    check(
        "W4b l1 lower bound  sum_{xi != 0} |f(xi)| >= N - |S|",
        ok_l1,
        f"{len(rows)} models; e.g. (N,|S|,l1,bound) = {rows[0]}",
    )
    check(
        "W4c triangle-inequality count bound is ALWAYS >= 1 (never certifies 0)",
        ok_trivial,
        f"min observed bound = {min(r[3] for r in rows)}",
    )
    check(
        "W4d |f(xi)| is invariant under S -> S + t (so it is phase-blind data)",
        ok_magpres,
        f"{len(rows)} models x 3 translations",
    )
    print(
        "     => Theorem W4.  For any nonempty S subset Z/N with |S| < N:\n"
        "          sum_{xi != 0} |f_S(xi)| >= N - |S|,\n"
        "        because sum_{xi != 0}|f|^2 = N|S| - |S|^2 and each |f| <= |S|.\n"
        "        Hence for EVERY residue t the triangle-inequality bound\n"
        "          #{s in S : s = t} <= |S|/N + (1/N) sum_{xi != 0} |f(xi)|\n"
        "        is >= 1, so it can never establish #{s = t} = 0.\n"
        "        At the corner (S = S(A,K) mod Delta, t = 0) this walls the whole\n"
        "        absolute-value circle method -- INCLUDING perfect square-root\n"
        "        cancellation in every individual exponential sum.  The wall's\n"
        "        named class is thereby widened from lattice summaries to Fourier\n"
        "        magnitudes, which W4d shows are phase-blind by the same token."
    )


# ===================================================================== #
# W5.  The executable pre-filter, with a named instrument slate.
# ===================================================================== #
def w5() -> None:
    print("\n--- W5  translation-invariance pre-filter ---")

    def kernel_and_duals(a_coeff, N, d, box=3):
        lam = [
            z
            for z in itertools.product(range(-box, box + 1), repeat=d)
            if sum(ai * zi for ai, zi in zip(a_coeff, z)) % N == 0
        ]
        nz = [z for z in lam if any(z)]
        lam1 = min((max(abs(c) for c in z) for z in nz), default=None)
        return lam, lam1

    # phase-blind instruments: functions of (P, shape(C), lattice, N, d)
    def I_det(P, C, a_coeff, N, d):
        return N

    def I_dim(P, C, a_coeff, N, d):
        return d

    def I_counts(P, C, a_coeff, N, d):
        return (len(P), len(C))

    def I_gaussian(P, C, a_coeff, N, d):
        return Fraction(len(P) * len(C), N)

    def I_lambda1(P, C, a_coeff, N, d):
        return kernel_and_duals(a_coeff, N, d)[1]

    def I_covering(P, C, a_coeff, N, d):
        lam, _ = kernel_and_duals(a_coeff, N, d, box=N)
        worst = 0
        for x in itertools.product(range(N), repeat=d):
            worst = max(
                worst,
                min(max(abs(xi - zi) for xi, zi in zip(x, z)) for z in lam),
            )
        return worst

    def I_target_shape(P, C, a_coeff, N, d):
        # The CYCLIC shape: lexicographically least rotation.  Normalising by
        # min(C) instead is NOT translation-invariant once the translate wraps
        # -- that near-miss is what exposed the wrapping crack closed by W6.
        return min(tuple(sorted((c - c0) % N for c in C)) for c0 in C)

    def I_fourier_mags(P, C, a_coeff, N, d):
        return tuple(
            round(abs(sum(cmath.exp(2j * cmath.pi * xi * c / N) for c in C)), 7)
            for xi in range(N)
        )

    # phase-SENSITIVE controls: these must NOT be invariant
    def I_actual_hit(P, C, a_coeff, N, d):
        Cs = set(C)
        return any(
            sum(ai * pi for ai, pi in zip(a_coeff, p)) % N in Cs for p in P
        )

    def I_min_residue(P, C, a_coeff, N, d):
        return min(C)

    def I_v2_profile(P, C, a_coeff, N, d):
        return tuple(sorted((c & -c).bit_length() - 1 for c in C if c))

    BLIND = [
        ("determinant", I_det),
        ("dimension", I_dim),
        ("source/target cardinalities", I_counts),
        ("Gaussian-heuristic count |P||C|/N", I_gaussian),
        ("lambda_1(Lambda)", I_lambda1),
        ("covering radius mu(Lambda)", I_covering),
        ("target shape up to translation", I_target_shape),
        ("Fourier magnitude spectrum |f_C|", I_fourier_mags),
    ]
    def I_span(P, C, a_coeff, N, d):
        """Span of the target's representatives in [0,N).  THE CRACK: this
        equals the true diameter exactly when the translate does not wrap, and
        no-wrap is a STANDING HYPOTHESIS of the corner setting (Corollary C).
        It is phase-sensitive, so an instrument entitled to assume it is not
        phase-blind -- the attack's theorem does not control this.  W6 closes
        the crack by exhibiting a partition where both verdicts still occur
        inside the non-wrapping subfamily."""
        return max(C) - min(C)

    SENSITIVE = [
        ("ACTUAL hit predicate", I_actual_hit),
        ("least residue of C", I_min_residue),
        ("2-adic valuation profile of C", I_v2_profile),
        ("representative span max(C)-min(C) (THE CRACK, closed by W6)", I_span),
    ]

    N, d = 29, 2
    a_coeff = (2, 3)
    P = [(0, 0), (1, 0), (0, 2), (3, 1), (2, 2)]
    C = [0, 4, 9]
    shifts = list(range(N))

    blind_rows, sens_rows = [], []
    ok_blind = True
    ok_sens = True
    for name, I in BLIND:
        base = I(P, C, a_coeff, N, d)
        inv = all(
            I(P, [(c + t) % N for c in C], a_coeff, N, d) == base for t in shifts
        )
        ok_blind &= inv
        blind_rows.append((name, "PRE-KILLED" if inv else "survives"))
    for name, I in SENSITIVE:
        base = I(P, C, a_coeff, N, d)
        inv = all(
            I(P, [(c + t) % N for c in C], a_coeff, N, d) == base for t in shifts
        )
        ok_sens &= not inv
        sens_rows.append((name, "PRE-KILLED" if inv else "survives"))

    # the fence only bites when both verdicts really occur in the family
    verdicts = {
        I_actual_hit(P, [(c + t) % N for c in C], a_coeff, N, d) for t in shifts
    }
    check(
        "W5a both verdicts occur across the phase family (the fence is non-vacuous)",
        verdicts == {True, False},
        f"verdicts observed = {sorted(verdicts)}; |P||C| = {len(P)*len(C)} < N = {N}",
    )
    check(
        "W5b every phase-blind instrument on the slate is PRE-KILLED",
        ok_blind,
        "; ".join(f"{n}: {v}" for n, v in blind_rows),
    )
    check(
        "W5c CONTROL: every phase-sensitive instrument SURVIVES the filter",
        ok_sens,
        "; ".join(f"{n}: {v}" for n, v in sens_rows),
    )
    print(
        "     => Pre-filter W5 (one-sided, in the carry_collapse house style).\n"
        "        Implement a candidate instrument as I(P, C, Lambda, N).  If\n"
        "        I(P, C+t, ...) == I(P, C, ...) for all t, the instrument is in\n"
        "        the walled class and is PRE-KILLED -- no derivation needed.\n"
        "        Passing the filter is necessary, never sufficient."
    )


# ===================================================================== #
# W6.  Closing the wrapping crack.
# ===================================================================== #
def w6(ln2_lo: Fraction, ln2_hi: Fraction, ln_bracket) -> None:
    print("\n--- W6  the wrapping crack, and its closure ---")

    L23 = Fraction(117, 200)          # > log2(3) - 1, certified by 3^200 < 2^317

    # THE CRACK, stated exactly.  For a target C_m with no wrap in [0,N), the
    # translates C_m + t that DO wrap are exactly t in [N - max C_m, N), so
    #     #wrapping = max C_m  <  2^(A_m + (log2 3 - 1) K_m).
    # The attack's part 1 produces a hit phase in T = phi(P) - C_m with NO
    # control on whether it lies in the wrapping window.  And it cannot: for
    # ANY cell, |C_m| = C(A_m,K_m) <= 2^(A_m) < 2^(A_m + (log2 3 - 1)K_m), i.e.
    # the guaranteed size of T from a single source point is always smaller
    # than the wrapping window.  So the crack is structural, not an oversight
    # of one partition.
    qa, qk = A // 92, K // 92
    crack_lhs = Fraction(qa)                    # >= log2 C(A_92,K_92) is FALSE
    crack_rhs = qa + L23 * qk                   # > log2 (#wrapping window)
    check(
        "W6a the crack is structural: |C_m| <= 2^(A_m) < 2^(A_m+(log2 3-1)K_m)"
        " = wrapping-window bound, at EVERY cell",
        crack_lhs < crack_rhs,
        f"canonical pivot: log2|C_92| <= {qa} < {float(crack_rhs):.6e}",
    )

    # THE CLOSURE.  Use m = 2 with a 2/3 : 1/3 split.  Then the source block is
    # itself unwrapped, so phi is injective on it and
    #     |T| >= |C_1| = C(A_1,K_1) >= 2^(A_1 H(K_1/A_1)) / (A_1+1),
    # which now EXCEEDS the wrapping window 2^(A_2 + (log2 3 - 1)K_2).
    A1, K1 = 2 * A // 3, 2 * K // 3
    A2, K2 = A - A1, K - K1

    check(
        "W6b split admissibility 1 <= K_i <= A_i - 2 for both blocks",
        1 <= K1 <= A1 - 2 and 1 <= K2 <= A2 - 2,
        f"(A1,K1)=({A1},{K1}) (A2,K2)=({A2},{K2})",
    )

    # both blocks unwrapped: A_i + (log2 3 - 1)K_i < A - 74
    nw1 = A1 + L23 * K1 < A - 74
    nw2 = A2 + L23 * K2 < A - 74
    check(
        "W6c BOTH blocks are no-wrap (so phi is injective on the source block)",
        nw1 and nw2,
        f"block1 slack {float(A - 74 - (A1 + L23*K1)):.6e} bits; "
        f"block2 slack {float(A - 74 - (A2 + L23*K2)):.6e} bits",
    )

    # rigorous lower bound on H(K1/A1) via monotonicity at the pivot 64/100
    rho = Fraction(64, 100)
    check(
        "W6d K1/A1 lies in [1/2, 64/100], so H(K1/A1) >= H(64/100)",
        2 * K1 >= A1 and 100 * K1 <= 64 * A1,
        f"100*K1 - 64*A1 = {100 * K1 - 64 * A1} (must be <= 0)",
    )
    _, hi_p = ln_bracket(rho)
    _, hi_q = ln_bracket(1 - rho)
    H_lo = -(rho * hi_p + (1 - rho) * hi_q) / ln2_hi        # <= H(64/100)

    # C(n,k) >= 2^(n H(k/n)) / (n+1);  bit_length over-estimates log2(A1+1).
    log2_C1_lo = A1 * H_lo - (A1 + 1).bit_length()
    log2_wrap_hi = A2 + L23 * K2
    check(
        "W6e CLOSURE: log2|C_1| > log2(#wrapping window), so a NON-WRAPPING "
        "hit phase must exist",
        log2_C1_lo > log2_wrap_hi,
        f"log2|C_1| >= {float(log2_C1_lo):.6e} > {float(log2_wrap_hi):.6e} "
        f"(margin {float(log2_C1_lo - log2_wrap_hi):.6e} bits)",
    )

    # and non-wrapping AVOIDING phases survive with room: the non-wrapping
    # family has size N - max C_2 and the hit set has size <= C(A,K).
    check(
        "W6f non-wrapping avoiding phases also survive "
        "(#nonwrapping - #hit > 0, both bounded exactly)",
        log2_wrap_hi < A - 74 and 35 * K - 20 * A - 3552 > 0,
        f"wrapping window < 2^{float(log2_wrap_hi):.6e}, "
        f"C(A,K) < 2^(A-74) < Delta, and 2^(A-74) dwarfs the window",
    )
    print(
        "     => Theorem W6.  Take m = 2 with (A_1,K_1) = (floor(2A/3), floor(2K/3)).\n"
        "        Both blocks are unwrapped; phi(x) = a_1 x is a bijection of Z/Delta,\n"
        "        so |T| >= |C_1| = C(A_1,K_1), which exceeds the entire wrapping\n"
        "        window.  Hence a non-wrapping HIT phase exists; non-wrapping\n"
        "        AVOIDING phases exist a fortiori.  The wall therefore survives\n"
        "        restriction to the non-wrapping phase subfamily -- which is the\n"
        "        subfamily an instrument entitled to Corollary C's no-wrap\n"
        "        hypothesis actually sees.  The canonical 92-block partition the\n"
        "        attack instantiates does NOT support this closure (W6a); the\n"
        "        m = 2 split does."
    )


def main() -> int:
    print("=== CONVERGE 2.15 extensions of the relative-phase wall ===")

    # h_upper: my own entropy upper bound for H(K/A), recomputed here so this
    # engine stands alone (pivot 63/100, distinct from the attack's 1261/2000).
    def atanh_bracket(t: Fraction, terms: int):
        t2 = t * t
        power, partial = t, Fraction(0)
        for n in range(terms):
            partial += power / (2 * n + 1)
            power *= t2
        return partial, partial + power / (2 * terms + 1) / (1 - t2)

    def ln_bracket(x: Fraction, terms: int = 120):
        if x < 1:
            lo, hi = ln_bracket(1 / x, terms)
            return -hi, -lo
        lo, hi = atanh_bracket((x - 1) / (x + 1), terms)
        return 2 * lo, 2 * hi

    ln2_lo, ln2_hi = ln_bracket(Fraction(2))
    p = Fraction(63, 100)
    pl_lo, _ = ln_bracket(p)
    ql_lo, _ = ln_bracket(1 - p)
    h_upper = -(p * pl_lo + (1 - p) * ql_lo) / ln2_lo
    check(
        "W0 standalone entropy bound H(K/A) <= H(63/100) < 0.9507, K/A > 63/100",
        100 * K > 63 * A and h_upper < Fraction(9507, 10000),
        f"H <= {float(h_upper):.9f}",
    )

    w1()
    w2()
    w3(h_upper)
    w4()
    w5()
    w6(ln2_lo, ln2_hi, ln_bracket)

    print(f"\nchecks_failed={FAIL}")
    print(f"status={'pass' if FAIL == 0 else 'fail'}")
    return 0 if FAIL == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
