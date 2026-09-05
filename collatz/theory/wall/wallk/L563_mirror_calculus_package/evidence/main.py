#!/usr/bin/env python3
"""Machine evidence for L563: the mirror-calculus core and the Gibbs bound.

Legs, all exact integer / rational arithmetic, no third-party dependencies:

* the follower class, brute-forced over every odd residue modulo 2^(A+1) with
  no lifting recursion and no closed formula, both signs;
* SI: the shifted identity, ``Q_w >= 0``, the telescope, ``Q_w/3^tau <= 2 tau``
  (tight) and the exact ``c_0 = 2`` epsilon window;
* EP: the end-class unit, the follower's endpoint landing in it, exhaustive
  backward reconstruction on the binary alphabet, the smallest wider
  collision, and the repaired excess-pattern injection;
* LD: the tail count against its own right-hand side, for every threshold;
* the general-c_0 tails: the letterwise enablers, both epsilon windows, both
  tail counts at every fixed excess, and the wider-alphabet witness family on
  which the binary-strength enabler fails;
* NK: exact departure-class counts on a plain interval, plus the exact counts
  showing the 2-adic uniformity hypothesis cannot be refined by even one bit;
* the weak-duality (Gibbs) certificate ``theta* <= 0.3592`` on the stated
  ``B = 2`` block alphabet, as a rational inequality with a directed-rounding
  audit trail and one integer audit for the ``log2 3`` bound.

``--quick`` shortens the SI, EP, LD, and general-c_0 grids.  Both modes print
every claimed number.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))

import gibbs_certificate  # noqa: E402
import mirror_core  # noqa: E402


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true", help="reduce finite grids")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    si_tau, si_letter = (6, 5) if args.quick else (7, 6)
    ld_tau = 12 if args.quick else 16
    ldx_tau, ldx_letter, ldx_binary = (4, 5, 12) if args.quick else (5, 6, 16)
    ep_tau, ep_wide = (10, 6) if args.quick else (12, 7)
    summaries = [
        mirror_core.section_follower(),
        mirror_core.section_si(max_tau=si_tau, max_letter=si_letter),
        mirror_core.section_ep(binary_tau=ep_tau, wide_tau=ep_wide),
        mirror_core.section_ld(max_tau=ld_tau),
        mirror_core.section_ldx(
            max_tau=ldx_tau, max_letter=ldx_letter, binary_tau=ldx_binary
        ),
        mirror_core.section_nk(),
        mirror_core.section_census_induction(),
    ]
    if gibbs_certificate.main() != 0:
        print("[FAIL] no Gibbs certificate was produced")
        return 1
    print("\nSUMMARY")
    for line in summaries:
        print(f"[PASS] {line}")
    print("[PASS] Gibbs weak duality: theta* <= 449/1250 = 0.3592 certified")
    print(f"[PASS] {mirror_core.CHECKS} exact assertions")
    print("\nFINDINGS")
    for line in mirror_core.FINDINGS:
        print(f"* {line}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
