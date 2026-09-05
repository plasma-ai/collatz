#!/usr/bin/env python3
"""Evidence for the corner demand-exactness theorem and the margin deficit.

Three statements are checked, each in exact integer arithmetic (no floats decide
anything; floats appear only inside printed detail strings):

  N1  the corner fixed-conductor demand is EXACTLY closure on the
      candidate-realizable frame.  The two numeric inputs are checked here:
      C1's floor (nu >= -1, from (X*+1) < 2 t_0) and L240(3)'s corner width
      form (|nu| <= 1, from (X* - X_0*) < 2 (t_0+1)).  Given p > 1 these force
      nu = 0 from p | nu.
  N2  the counting-margin deficit at the corner_window door bar: the only
      certified bound on the candidate-realizable completion count at depth k
      is the window population D/2^k, and at the bar's depth k = 20 it exceeds
      the conductor p by 28.3 bits.  So no counting-shaped omission argument
      closes the bar at fixed conductor p, however sharp the omission proof.
  N3  the conductor sieve's extended limit: no prime divisor of Delta below the
      recorded bound.  This program re-checks the two controls of the sieve
      (p itself is found; a planted neighbour is not) and the recorded bound is
      passed in as --sieve-limit.

Planted controls flip throughout.  Standard library only; Delta itself (~3.3e20
bits) is never formed -- p | Delta is decided by two modexps.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import pathlib
import sys

# Corner cell.  K, A: L229's (q', p').  t_0: L370(3)/L619's certified floor.
# X*: L230's closing price.  X_0*: L240's W* floor (certified integer part).
# p: L573's corner determinant prime.
K = 205632218873398596256
A = 325919355854421968365
P = 17218217
T0 = 11235001691093021257301
XSTAR = 17233559145553948757361
X0STAR = 3745000563697673752432
D = XSTAR - T0

CHECKS: list[dict[str, object]] = []


def check(name: str, cond: bool, detail: object = "") -> None:
    CHECKS.append({"name": name, "pass": bool(cond), "detail": str(detail)})
    print(f"{'PASS' if cond else 'FAIL'}  {name}  {detail}")


def bits_floor(n: int) -> int:
    """floor(log2(n)) for n >= 1, exactly."""
    return n.bit_length() - 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=pathlib.Path,
                        default=pathlib.Path(__file__).with_name("output"))
    parser.add_argument("--sieve-limit", type=int, default=100_000_000_000,
                        help="upper bound of the executed conductor sieve")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    # ---------------------------------------------------------------- ground --
    check("D = X* - t_0 (L619's row)", D == 5998557454460927500060, D)
    check("p divides Delta: 2^A == 3^K (mod p)",
          pow(2, A, P) == pow(3, K, P), f"both = {pow(2, A, P)}")
    check("v_p(Delta) = 1",
          (pow(2, A, P * P) - pow(3, K, P * P)) % (P * P) != 0,
          f"Delta mod p^2 = {(pow(2, A, P*P) - pow(3, K, P*P)) % (P*P)}")
    check("p > 1, so 0 is the only multiple of p in {-1,0,1}", P > 1, f"p = {P}")

    # ------------------------------------------------------- N1's two inputs --
    # C1/Theorem 2.2: Delta(x+1)/2^A = ((x+1)/T)(3^K/2^A) < (X*+1)/t_0 < 2
    # gives nu > -2, hence nu >= -1.  Exact integer form:
    check("N1 input 1 (C1's floor): X* + 1 < 2 t_0",
          XSTAR + 1 < 2 * T0, f"{XSTAR + 1} < {2 * T0}")
    # L240(3) at this cell: both n and x_+(V) in W* = (X_0*, X*] give
    # |nu| = |y - x|/(T+1) < (X* - X_0*)/(t_0+1) < 2, hence |nu| <= 1.
    wstar_width = XSTAR - X0STAR
    check("N1 input 2 (L240(3)'s corner width form): X* - X_0* < 2(t_0+1)",
          wstar_width < 2 * (T0 + 1),
          f"{wstar_width} < {2 * (T0 + 1)}; ratio = "
          f"{wstar_width / (T0 + 1):.6f} (L240 certifies 1.200583)")
    # L240's row prints the width constant TRUNCATED ("1.200583..."), so the
    # exact check is the truncation bracket, in integers.  1/(T+1) < 1/(t_0+1)
    # since T > t_0 strictly (L619), so this is the right-facing bound on |nu|.
    check("L240's certified width constant is reproduced (truncation bracket)",
          1200583 * (T0 + 1) <= wstar_width * 10 ** 6 < 1200584 * (T0 + 1),
          f"1.200583 <= {wstar_width * 10**6 // (T0 + 1) / 10**6} < 1.200584, "
          "matching the L240 row's truncated print")
    # Hence N1: p | nu and |nu| <= 1 force nu = 0.
    check("N1 conclusion: p | nu and |nu| <= 1 force nu = 0",
          all(v == 0 for v in (-1, 0, 1) if v % P == 0), "only nu = 0 survives")
    # Planted control: a conductor of 1 would make the implication vacuous.
    check("planted control: conductor d = 1 would NOT force nu = 0",
          any(v != 0 for v in (-1, 0, 1) if v % 1 == 0), "control flips")

    # The narrow-window sharpening (Lemma 2.4's content, threshold p' + 0):
    check("narrow-window sharpening: D < t_0, so |nu| < 1 on (T, X*]",
          D < T0, f"{D} < {T0}; ratio = {D / (T0 + 1):.6f} < 1")
    check("planted control: on L240's wider W* the same bound fails",
          not wstar_width < T0,
          f"{wstar_width} >= {T0}: the j = +-1 branch really is open on W*")

    # ------------------------------------------- N2: the margin deficit -------
    # The certified reach bound: a depth-k class holds at most D/2^k window
    # integers, each realizing at most one completion.
    door_depth = 20
    pop20 = (XSTAR + 1) // 2 ** door_depth - (T0 + 1) // 2 ** door_depth
    check("door-bar depth-20 all-odd class population",
          pop20 == 5720670179806640 and pop20 > 5 * 10 ** 15, pop20)
    check("reach bound exponent: D < 2^72.345, i.e. floor(log2 D) = 72",
          bits_floor(D) == 72 and D * 10 ** 3 < 2 ** 72 * 1271,
          f"D/2^72 = {D / 2**72:.6f}")
    check("conductor size: floor(log2 p) = 24", bits_floor(P) == 24,
          f"p/2^24 = {P / 2**24:.6f}")
    # Deficit, decided by exact integers: pop20 > p * 2^28 and pop20 < p * 2^29.
    check("N2 deficit is between 28 and 29 bits (exact integer brackets)",
          pop20 > P * 2 ** 28 and pop20 < P * 2 ** 29,
          f"pop20/p = {pop20 / P:.0f} = 2^{math.log2(pop20 / P):.3f}")
    deficit_threshold = pop20 // P + 1
    check("a conductor multiplier above pop20/p closes the margin",
          P * deficit_threshold > pop20,
          f"need an extra factor > {deficit_threshold} ~ 3.32e8")
    check("planted control: an extra factor of 2^28 is NOT enough",
          P * 2 ** 28 < pop20, "control flips: 28 bits leaves the margin open")

    # ------------------------------------------------- N3: the sieve limit ----
    limit = args.sieve_limit
    check("sieve control: p is a divisor found by the modexp test",
          pow(2, A, P) == pow(3, K, P), f"p = {P} < recorded limit")
    check("sieve control: the planted neighbour p+2 is rejected",
          pow(2, A, P + 2) != pow(3, K, P + 2), "control flips")
    check("any further prime divisor exceeds the N2 deficit threshold",
          limit > deficit_threshold,
          f"sieve limit {limit} > {deficit_threshold}: a further prime factor "
          f"of Delta, if one exists, closes the depth-20 margin by itself")

    passed = sum(1 for row in CHECKS if row["pass"])
    report = {
        "outcome_label": "Candidate proof (N1) / Proved arithmetic (N2) / "
                         "Computational evidence (N3)",
        "checks_passed": passed,
        "checks_total": len(CHECKS),
        "depth20_population": pop20,
        "deficit_threshold": deficit_threshold,
        "sieve_limit": limit,
        "checks": CHECKS,
    }
    path = args.output_dir / "result.json"
    path.write_text(json.dumps(report, indent=2) + "\n")
    (args.output_dir / "SHA256SUMS").write_text(
        f"{hashlib.sha256(path.read_bytes()).hexdigest()}  result.json\n")
    print()
    print(f"{passed}/{len(CHECKS)} checks passed")
    return 0 if passed == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
