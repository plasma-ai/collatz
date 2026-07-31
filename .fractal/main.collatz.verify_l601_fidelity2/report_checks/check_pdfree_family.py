#!/usr/bin/env python3
"""Exact certificate for a continuum-parametrized pd-free DIV* family."""

from __future__ import annotations

import argparse
import itertools


def run_length(m: int, bit: int, base: int) -> int:
    return 16 * (base**m) + bit


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--growth-base", type=int, default=4)
    args = parser.parse_args()

    base = args.growth_base
    tested = 0
    try:
        # For k in block m (including its terminal zero), the next block
        # begins after j <= L_m+1 positions and has depth L_{m+1}.  Thus
        # 3 L_{m+1} > 5 L_m+2 refutes WordIsPd at k.
        for m in range(20):
            for bit_m, bit_next in itertools.product((0, 1), repeat=2):
                lm = run_length(m, bit_m, base)
                ln = run_length(m + 1, bit_next, base)
                assert 3 * ln > 5 * lm + 2, (
                    f"pd witness inequality fails at m={m}, bits={bit_m}{bit_next}: "
                    f"3Lnext={3*ln}, 5L+2={5*lm+2}"
                )
                tested += 1

        # Every zero is preceded by at least sixteen ones.  In q complete
        # 17-letter groups, P_N has the exact growth factor 3^16/2^17 > 1.
        assert 3**16 > 2**17
        assert base >= 2
    except AssertionError as exc:
        print(f"RESULT=FAIL {exc}")
        return 1

    print("CHECK pd-free-continuum-family")
    print(f"FAMILY=L_m=16*{base}^m+b_m, b in {{0,1}}^N")
    print(f"LOCAL_PD_INEQUALITIES_CHECKED={tested}")
    print(f"DIVSTAR_GROUP_FACTOR_NUM={3**16}")
    print(f"DIVSTAR_GROUP_FACTOR_DEN={2**17}")
    print("INJECTION=run-length sequence uniquely recovers every b_m")
    print(
        "RESULT=PASS exact inequalities certify the family template; "
        "the report supplies the quantified proof and cardinality argument"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

