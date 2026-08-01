#!/usr/bin/env python3
"""Exit-determining evidence for L651 (KS-ledger power saving).

Exact-integer / exact-rational arithmetic (stdlib only). Exit 0 with
the PASS lines = green; the first failing check exits nonzero naming
itself. Expected runtime: well under a second. The script writes no
files.

The gate machine-checks the proof's arithmetic legs only -- the census
input N_j <= 8(j+1)2^{(139/140)j} (j >= 29, the conservative
source-scope exponent of record) is consumed from the
ledger_census_power_saving lead and is not re-derived here; nothing
below says anything about orbits.

Checks:
  C1  Exponent certificate: 278^140 <= 2*277^140 by exact integer
      comparison, equivalently (278/277)^140 <= 2, so
      2^{-1/140} <= 277/278 =: r -- the rational majorant the tail
      rides.
  C2  Head: sum_{j=2}^{28} j/2 = 405/2 exactly (block capacity
      R_j <= 2^{j-1} pays the pre-census levels).
  C3  Tail: 8 * sum_{j>=29} j(j+1) r^j computed exactly as
      8 * (2r/(1-r)^3 - sum_{j=0}^{28} j(j+1) r^j), Fractions
      throughout, with 2r/(1-r)^3 = 2*277*278^2 = 42815336 at r;
      cross-checked against the exact boundary-term identity
      sum_{j>=N+1} j(j+1)x^j
        = x^{N+1}((N+1)(N+2) - 2N(N+2)x + N(N+1)x^2)/(1-x)^3
      at N = 28 (a polynomial identity, verified as equal Fractions).
  C4  Total: head + tail < 343000000.
  C5  Digit pin: floor(total * 10^10) = 3424627068922322983, i.e.
      total = 342462706.8922322983... (19 significant digits printed;
      reproducibility pin, not a proof step).
"""

import sys
from fractions import Fraction

BOUND = 343000000
HEAD = Fraction(405, 2)
R = Fraction(277, 278)
HEAD_LEVELS = range(2, 29)  # j = 2..28: the pre-census head
TAIL_START = 29  # census levels j >= 29
PINNED_DIGITS = 3424627068922322983  # floor(total * 10^10)


def fail(name: str, detail: str):
    print(f"FAIL {name}: {detail}")
    sys.exit(1)


def main():
    # C1: 278^140 <= 2*277^140, so 2^{-1/140} <= 277/278.
    if not 278**140 <= 2 * 277**140:
        fail("C1", "278^140 > 2*277^140")
    print("[PASS] C1 exponent certificate: 278^140 <= 2*277^140, so 2^(-1/140) <= 277/278")

    # C2: head = sum_{j=2}^{28} j/2 = 405/2 exactly.
    head = sum(Fraction(j, 2) for j in HEAD_LEVELS)
    if head != HEAD:
        fail("C2", f"head {head} != {HEAD}")
    print("[PASS] C2 head: sum_{j=2}^{28} j/2 = 405/2")

    # C3: tail = 8 sum_{j>=29} j(j+1) r^j, closed form minus partial sum.
    full = 2 * R / (1 - R) ** 3  # sum_{j>=0} j(j+1) r^j
    if full != 2 * 277 * 278**2:
        fail("C3", f"closed form {full} != 42815336")
    partial = sum(j * (j + 1) * R**j for j in range(TAIL_START))
    tail = 8 * (full - partial)
    # boundary-term identity cross-check at N = 28 (equal Fractions).
    n = TAIL_START - 1
    boundary = (
        R ** (n + 1)
        * ((n + 1) * (n + 2) - 2 * n * (n + 2) * R + n * (n + 1) * R**2)
        / (1 - R) ** 3
    )
    if tail != 8 * boundary:
        fail("C3", "closed-form subtraction and boundary identity disagree")
    print("[PASS] C3 tail: 8*sum_{j>=29} j(j+1)(277/278)^j exact; boundary-identity cross-check agrees")

    # C4: total < 343000000.
    total = head + tail
    if not total < BOUND:
        fail("C4", f"total {float(total)} >= {BOUND}")
    print(f"[PASS] C4 total: head + tail < {BOUND}")

    # C5: digit pin (floor at 10 decimal places).
    digits = total.numerator * 10**10 // total.denominator
    if digits != PINNED_DIGITS:
        fail("C5", f"digit pin {digits} != {PINNED_DIGITS}")
    s = str(digits)
    print(f"[PASS] C5 digit pin: total = {s[:-10]}.{s[-10:]}... (floor at 10 decimal places)")

    print(f"total = {s[:-10]}.{s[-10:]}...")
    print("PASS: 5/5 L651 checks green")


if __name__ == "__main__":
    main()
