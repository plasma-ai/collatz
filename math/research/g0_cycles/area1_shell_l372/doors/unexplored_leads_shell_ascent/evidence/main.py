"""Evidence entry point for the unexplored_leads_shell_ascent door.

Re-verifies every exact identity the door's entries record, in L618's own
conventions (CF digits of log2 3, conductors D_j = 2^p_j - 3^q_j, ladder
weights rho_j by the literal Bohm-Sontacchi sum, collapse coefficients
K_{r,j} by the shared recurrence):

  (1) CF certification a_0..a_14 (sign alternation + mediant maximality);
  (2) unit conductors D_0 = -1, D_1 = 1, D_2 = -1;
  (3) rho_j by recurrence agrees with the literal word sum for j <= 10;
  (4) the three unit-depth reconstructions
      rho_j = 2 K_{0,j} - D_j = D_j + 8 K_{1,j} = 2^9 K_{2,j} - 7 D_j
      for j <= 14 (j <= 13 under --quick);
  (5) the two-term conductor expansion
      D_j = K_{r,j} D_{r+1} + B_{r+2} K_{r+1,j} D_r for all r < j <= 13;
  (6) the peel identity rho_j = 32 D_j + 39*2^16 K_{3,j} + 5 K_{2,j}
      at j = 8 and j = 13.

Deterministic; stdlib only (uses gmpy2 when importable, which speeds up
the j = 14 leg). Exit 0 iff every check passes. Runtime: ~2-4 minutes for
the full run in pure Python; seconds with gmpy2 or under --quick.
"""

import argparse
import json
import pathlib
import sys

try:
    from gmpy2 import mpz as Z
except ImportError:
    Z = int

CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]  # a_0..a_14

checks = []


def check(name, ok, detail=""):
    checks.append({"name": name, "pass": bool(ok), "detail": str(detail)})
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="stop the reconstruction leg at j <= 13")
    args = ap.parse_args()
    jmax = 13 if args.quick else 14

    # --- ladder: convergents, conductors, CF certification --------------------
    p = [0] * len(CF)
    q = [0] * len(CF)
    for n, a in enumerate(CF):
        if n == 0:
            p[n], q[n] = a, 1
        elif n == 1:
            p[n], q[n] = a * p[0] + 1, a * q[0]
        else:
            p[n], q[n] = a * p[n - 1] + p[n - 2], a * q[n - 1] + q[n - 2]
    D = [Z(2) ** p[n] - Z(3) ** q[n] for n in range(len(CF))]
    check("cf_sign_alternation", all((D[n] > 0) == (n % 2 == 1) for n in range(len(CF))))
    check(
        "cf_mediant_maximality",
        all(
            ((Z(2) ** (p[n] + p[n + 1]) - Z(3) ** (q[n] + q[n + 1])) > 0) == (D[n] > 0)
            for n in range(len(CF) - 1)
        ),
    )
    check("unit_conductors_D0_D1_D2", (D[0], D[1], D[2]) == (-1, 1, -1))

    # --- rho: literal sum at j <= 10, recurrence beyond ------------------------
    words = [(1,), (2,)]
    for n in range(2, 11):
        words.append(words[n - 1] * CF[n] + words[n - 2])

    def rho(w):
        tot, pw2 = Z(0), Z(1)  # Horner: rho = 3*rho + 2^{E_i}, left to right
        for letter in w:
            tot = 3 * tot + pw2
            pw2 <<= letter
        return tot

    R_lit = [rho(w) for w in words]

    def H(n):
        return sum(Z(3) ** ((CF[n] - 1 - t) * q[n - 1]) * Z(2) ** (t * p[n - 1]) for t in range(CF[n]))

    A = {n: Z(3) ** q[n - 2] * H(n) for n in range(2, jmax + 1)}
    B = {n: Z(2) ** (CF[n] * p[n - 1]) for n in range(2, 15)}  # B_14 is a shift; the expansion leg reads it
    R = [R_lit[0], R_lit[1]]
    for n in range(2, jmax + 1):
        R.append(A[n] * R[n - 1] + B[n] * R[n - 2])
    check("rho_recurrence_matches_literal_j_le_10", all(R[j] == R_lit[j] for j in range(11)))

    def K(r, j):
        lo, hi = Z(0), Z(1)  # K_{r,r}, K_{r,r+1}
        for n in range(r + 2, j + 1):
            lo, hi = hi, A[n] * hi + B[n] * lo
        return lo if j == r else hi

    # --- the three unit-depth reconstructions ----------------------------------
    check(
        "reconstruction_rho_eq_2K0_minus_D",
        all(R[j] == 2 * K(0, j) - D[j] for j in range(2, jmax + 1)),
        f"j = 2..{jmax}",
    )
    check(
        "reconstruction_rho_eq_D_plus_8K1",
        all(R[j] == D[j] + 8 * K(1, j) for j in range(2, jmax + 1)),
        f"j = 2..{jmax}",
    )
    check(
        "reconstruction_rho_eq_512K2_minus_7D",
        all(R[j] == Z(2) ** 9 * K(2, j) - 7 * D[j] for j in range(3, jmax + 1)),
        f"j = 3..{jmax}",
    )

    # --- the two-term conductor expansion ---------------------------------------
    check(
        "two_term_expansion_all_pairs",
        all(
            D[j] == K(r, j) * D[r + 1] + B[r + 2] * K(r + 1, j) * D[r]
            for r in range(0, 13)
            for j in range(r + 1, 14)
        ),
        "all r < j <= 13",
    )

    # --- the peel identity -------------------------------------------------------
    check(
        "peel_identity_j8_j13",
        all(R[j] == 32 * D[j] + 39 * Z(2) ** 16 * K(3, j) + 5 * K(2, j) for j in (8, 13)),
    )

    # --- report -------------------------------------------------------------------
    out = pathlib.Path(__file__).resolve().parent / "output"
    out.mkdir(exist_ok=True)
    n_fail = sum(1 for c in checks if not c["pass"])
    report = {"checks": checks, "total": len(checks), "failed": n_fail, "jmax": jmax}
    (out / "report.json").write_text(json.dumps(report, indent=2) + "\n")

    print()
    if n_fail:
        print(f"FAILS: {n_fail}")
        sys.exit(1)
    print(f"ALL {len(checks)} CHECKS PASSED")


if __name__ == "__main__":
    main()
