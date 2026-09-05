#!/usr/bin/env python3
"""CONVERGE's own new results, beyond the inherited attack.

N1  Single-rung optimum.  The rung (A,0) -- satisfying the RAW WINDOW
    constraints (A_j strictly increasing, 1 < D_j < 2^{A_j},
    D_j = |2^{A_j} - 3^{K_j}|) but NOT admissible under the rung definition
    of record, which carries K_j >= 1 -- has, BY ITSELF, fibers = singletons
    plus the universal pair {0,1}.  Closed form: r_{A,0}(R) = 0 for R in
    {0,1} and 2^A - R otherwise.  A bookkeeping exhibit outside the
    admissible class; no anchor rung, no cofinal family, no chaining.

N2  Intrinsic compatibility.  The set K_T of valid tight coordinates is cut
    out of the raw product of residue rings by conditions each involving at
    most TWO rungs, computable in O(1) big-int operations per rung:
        (a) F_A(rho) nonempty, where F_A is read off the O(1) lift formula;
        (b) delta_{A'} mod 2^A in F_A(rho) for consecutive A < A'.
    This removes the last reference to Z_2 from the coordinate side of the
    composition, which COMPOSITION.md caveat 6 leaves open.

N3  The tight/lossy dichotomy, quantified: at a rung (A,K) the number of
    adjacent-collision pairs is exactly S = 2^A - D, and the generic fiber
    size of r_{A,K} is about 2^A/D.  The decoder lives where D ~ 2^A (window
    reads almost everything); the windowed-coset-minimum geometry lives where
    D << 2^A (window reads almost nothing).

Every printed row is exit-determining.
"""

from __future__ import annotations

ROWS: list[tuple[str, bool]] = []


def check(name: str, cond: bool, detail: str = "") -> None:
    ROWS.append((name, bool(cond)))
    print(("PASS" if cond else "FAIL"), name, detail, flush=True)


def D_of(A: int, K: int) -> int:
    return abs((1 << A) - 3 ** K)


def r_of(z: int, A: int, K: int) -> int:
    M = 1 << A
    D = D_of(A, K)
    return ((D * (z % M)) % M) % D


# ------------------------------------------------------------------ N1

def n1_single_rung_optimum() -> None:
    # raw window constraints only; official admissibility carries K >= 1
    adm = all(1 < D_of(A, 0) < (1 << A) and D_of(A, 0) % 2 == 1
              for A in range(2, 40))
    check("N1_rung_A0_satisfies_raw_window_constraints", adm,
          "1 < 2^A-1 < 2^A and odd, for A = 2..39")
    def official_admissible(A: int, K: int) -> bool:
        # the rung definition of record: K_j >= 1 AND the window constraints
        return K >= 1 and 1 < D_of(A, K) < (1 << A) and D_of(A, K) % 2 == 1

    check("N1_rung_A0_NOT_admissible_of_record_K_must_be_positive",
          all(not official_admissible(A, 0) for A in range(2, 40))
          and official_admissible(19, 12) and official_admissible(8, 5),
          "K = 0 excluded by the K_j >= 1 ruling; (19,12), (8,5) still pass")
    tight = all((1 << (A - 1)) < D_of(A, 0) < (1 << A) for A in range(2, 40))
    check("N1_rung_A0_is_tight_Q_equals_1", tight,
          "2^{A-1} < 2^A-1 < 2^A, so Q = floor(2^A/D) = 1")
    bad = []
    for A in range(2, 19):
        b: dict[int, list[int]] = {}
        for R in range(1 << A):
            b.setdefault(r_of(R, A, 0), []).append(R)
        doubles = sorted(tuple(v) for v in b.values() if len(v) == 2)
        big = [v for v in b.values() if len(v) > 2]
        closed = all(r_of(R, A, 0) == (0 if R in (0, 1) else (1 << A) - R)
                     for R in range(1 << A))
        if doubles != [(0, 1)] or big or not closed:
            bad.append((A, doubles[:3], big[:2], closed))
    check("N1_single_rung_A0_sole_fiber_is_0_1_and_closed_form",
          not bad, f"A = 2..18 exhaustive; bad={bad[:3]}")
    # ... and it is exactly the extreme point: #doubletons at (A,K) is 2^A - D
    bad2 = []
    for A in range(3, 15):
        for K in range(0, 12):
            D = D_of(A, K)
            if not 1 < D < (1 << A):
                continue
            n_pairs = sum(1 for z in range(1 << A)
                          if r_of(z + 1, A, K) == r_of(z, A, K))
            if n_pairs != (1 << A) - D:
                bad2.append((A, K, n_pairs, (1 << A) - D))
    check("N3_adjacent_pair_count_equals_2powA_minus_D", not bad2,
          f"all admissible (A,K), A=3..14, K=0..11; bad={bad2[:3]}")


# ------------------------------------------------------------------ N2

def F_A(rho4: int, rhoA: int, A: int) -> list[int]:
    """O(1) fiber: the at most two canonical lifts, filtered by the anchor."""
    M = 1 << A
    D = M - 3
    R = (rhoA * pow(D, -1, M)) % M          # numerator rho_A  -> seed
    cands = [R] + ([(R + 1) % M] if rhoA + D < M else [])
    return sorted(x for x in cands if r_of(x, 4, 3) == rho4)


def n2_intrinsic_compatibility() -> None:
    # (0) the O(1) fiber agrees with brute force
    bad = []
    for A in (5, 6, 7, 8, 9, 12):
        M = 1 << A
        brute: dict[tuple[int, int], list[int]] = {}
        for R in range(M):
            brute.setdefault((r_of(R, 4, 3), r_of(R, A, 1)), []).append(R)
        for key, fib in brute.items():
            if F_A(key[0], key[1], A) != sorted(fib):
                bad.append((A, key))
        # and on unrealised readings the O(1) formula must return empty
        for rho4 in range(11):
            for rhoA in range(M - 3):
                if (rho4, rhoA) not in brute and F_A(rho4, rhoA, A):
                    bad.append(("spurious", A, rho4, rhoA))
                    break
    check("N2_O1_fiber_formula_agrees_with_brute_force_and_is_empty_off_image",
          not bad, f"A=5,6,7,8,9,12 exhaustive over all (rho4,rhoA); bad={bad[:3]}")

    # (1) soundness: a genuine seed satisfies (a) and (b)
    heights = [5, 7, 11, 16, 19]
    bad = []
    for z in [0, 1, 2, 3, 17, 12345, (1 << 11) + 1, (1 << 16) + 1, -1, -7]:
        rho4 = r_of(z, 4, 3)
        rho = {A: r_of(z, A, 1) for A in heights}
        Fs = {A: F_A(rho4, rho[A], A) for A in heights}
        if any(not Fs[A] for A in heights):
            bad.append(("empty", z))
            continue
        for A, Ap in zip(heights, heights[1:]):
            if (min(Fs[Ap]) % (1 << A)) not in Fs[A]:
                bad.append(("incoherent", z, A, Ap, Fs[A], Fs[Ap]))
    check("N2_soundness_every_real_seed_passes_the_two_rung_test", not bad,
          f"seeds incl. 2^11+1 and 2^16+1 (the delta_A=0 / delta_A'=1 case); bad={bad[:2]}")

    # (2) completeness: any rho passing (a)+(b) on a prefix of heights is
    #     realised by an actual seed at the top height.
    passing = realised = 0
    bad = []
    for rho4 in range(11):
        for r5 in range((1 << 5) - 3):
            F5 = F_A(rho4, r5, 5)
            if not F5:
                continue
            for r7 in range((1 << 7) - 3):
                F7 = F_A(rho4, r7, 7)
                if not F7 or (min(F7) % 32) not in F5:
                    continue
                for r9 in range((1 << 9) - 3):
                    F9 = F_A(rho4, r9, 9)
                    if not F9 or (min(F9) % 128) not in F7:
                        continue
                    passing += 1
                    hit = [z for z in F9
                           if r_of(z, 4, 3) == rho4 and r_of(z, 5, 1) == r5
                           and r_of(z, 7, 1) == r7 and r_of(z, 9, 1) == r9]
                    if hit:
                        realised += 1
                    else:
                        bad.append((rho4, r5, r7, r9))
    check("N2_completeness_every_passing_coordinate_is_realised",
          not bad and passing > 0,
          f"heights 5,7,9: passing={passing} realised={realised} bad={bad[:3]}")

    # (3) the test is not vacuous: incoherent coordinates are rejected
    rejected = 0
    tested = 0
    for rho4 in range(11):
        for r5 in range(29):
            F5 = F_A(rho4, r5, 5)
            if not F5:
                continue
            for r7 in range(125):
                F7 = F_A(rho4, r7, 7)
                tested += 1
                if not F7 or (min(F7) % 32) not in F5:
                    rejected += 1
    check("N2_test_is_not_vacuous", rejected > 0 and rejected < tested,
          f"(rho4,r5,r7) triples tested={tested} rejected={rejected}")


# ------------------------------------------------------------------ N3

def n3_lossiness_of_the_transport_spine() -> None:
    SPINE = [(5, 3), (8, 5), (19, 12), (27, 17), (46, 29), (65, 41),
             (84, 53), (149, 94)]
    rows = []
    for A, K in SPINE:
        D = D_of(A, K)
        rows.append((A, K, D, (1 << A) // D))
    # every spine rung is massively lossy: Q = floor(2^A/D) is large
    lossy = all(q >= 6 for *_, q in rows)
    check("N3_transport_spine_rungs_are_lossy_Q_ge_6", lossy,
          "(A,K,D,Q)=" + str([(A, K, q) for A, K, _, q in rows]))
    # while every tight rung used by the decoder loses at most one bit
    tightQ = all((1 << A) // (D_of(A, 1)) == 1 for A in range(5, 30))
    check("N3_tight_rungs_A1_have_Q_equals_1", tightQ,
          "floor(2^A/(2^A-3)) = 1 for A = 5..29")


def main() -> int:
    n1_single_rung_optimum()
    n2_intrinsic_compatibility()
    n3_lossiness_of_the_transport_spine()
    ok = all(c for _, c in ROWS)
    print(("PASS" if ok else "FAIL"), f"converge new results ({len(ROWS)} rows)")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
