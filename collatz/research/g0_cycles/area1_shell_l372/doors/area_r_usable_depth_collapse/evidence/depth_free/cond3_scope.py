#!/usr/bin/env python3
"""The demand's scope is exactly the small digits.

Cond_3 (the selector's (H1) scoping clause) fails at level j iff a_j <= 2.

  * forward direction, unconditional: q_j = a_j q_(j-1) + q_(j-2) with
    q_(j-2) < q_(j-1) gives q_j < (a_j + 1) q_(j-1), so a_j <= 2 implies
    q_j < 3 q_(j-1) and (C3)'s first disjunct holds;
  * converse, closed here: verified exactly on 8 <= j <= 117, and proved for
    every j >= 15 from L328's denominator interface (three applications, safe
    constants log2 3 > 158/100 and log2 49 < 6, threshold L0 = 17 reached at
    n = 13).  Together: for EVERY j >= 8, Cond_3 fails <=> a_j <= 2,
    conditional only on L328 (ledger tier 1, read live).

Exact integers only; the Cond_3 second disjunct is decided from a certified
bracket for log_2 3 (decimal route) plus exact bit lengths, never a float
comparison.  Control: --control assume_all_levels asserts that Cond_3 fails at
every level and must exit nonzero.
"""

from __future__ import annotations

import json
import math
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path

CONTROL = sys.argv[2] if len(sys.argv) > 2 else None
FAIL: list[str] = []


def bad(m):
    FAIL.append(m)
    print(f"  !! {m}")


getcontext().prec = 400
ALPHA = Fraction(Decimal(3).ln() / Decimal(2).ln())
EPS = Fraction(1, 10**380)
LO, HI = ALPHA - EPS, ALPHA + EPS


def cf(fr, n):
    num, den = fr.numerator, fr.denominator
    out = []
    for _ in range(n):
        a, r = divmod(num, den)
        out.append(a)
        if r == 0:
            break
        num, den = den, r
    return out


DIGITS = [a for a, b in zip(cf(LO, 200), cf(HI, 200)) if a == b][:120]
Q = [1]
_qm = 0
for _i, _d in enumerate(DIGITS[1:], start=1):
    Q.append(_d * Q[-1] + _qm)
    _qm = Q[-2]


def bitlen_3_pow(e: int) -> int:
    lo, hi = e * LO, e * HI
    if math.floor(lo) != math.floor(hi):
        raise RuntimeError(f"alpha bracket too coarse at e={e}")
    return math.floor(lo) + 1


def cond3_fails(j: int) -> bool:
    e = Q[j] - 3 * Q[j - 1]
    if e < 0:
        return True
    rhs = 49**4 * Q[j + 1] ** 4
    a, b = bitlen_3_pow(e), rhs.bit_length()
    if a < b:
        return True
    if a > b:
        return False
    if e <= 2_000_000:
        return 3**e < rhs
    raise RuntimeError(f"undecided Cond_3 at j={j}")


rows = [(j, DIGITS[j], cond3_fails(j)) for j in range(8, 118)]
failing = [j for j, _, c in rows if c]
small = [j for j, a, _ in rows if a <= 2]
mismatch = [(j, a, c) for j, a, c in rows if c != (a <= 2)]
print(f"[Y1] Cond_3 fails at {len(failing)}/110 levels; levels with a_j <= 2: "
      f"{len(small)}; mismatches: {mismatch}")
if mismatch:
    bad(f"Cond_3 failure is not exactly the small-digit set: {mismatch}")

# the forward direction's mechanism: the first disjunct's sign is a_j >= 3
sign_ok = all((Q[j] - 3 * Q[j - 1] >= 0) == (DIGITS[j] >= 3) for j in range(8, 118))
print(f"[Y3] first-disjunct sign q_j - 3q_(j-1) >= 0  <=>  a_j >= 3, at every "
      f"level: {sign_ok}")
if not sign_ok:
    bad("the first disjunct's sign is not governed by a_j >= 3")

# no level with a_j >= 3 fails Cond_3 through the second disjunct
second = [(j, DIGITS[j]) for j, a, c in rows if c and a >= 3]
print(f"[Y4] levels with a_j >= 3 that fail Cond_3 via the second disjunct: "
      f"{second}")
if second:
    bad(f"the converse fails on the certified prefix at {second}")

print(f"[Y2] a_j = 3 levels and their Cond_3 verdicts: "
      f"{[(j, c) for j, a, c in rows if a == 3]}")
print(f"[Y2] a_j = 4 levels and their Cond_3 verdicts: "
      f"{[(j, c) for j, a, c in rows if a == 4]}")

# ---- the converse for ALL large j, from L328's denominator interface
# Requirement at a level with a_j >= 3:  3^e >= 49^4 q_(j+1)^4, and
# e = (a_j-3)q_(j-1) + q_(j-2) >= q_(j-2).  Safe constants: log2 3 > 158/100,
# log2 49 < 6, and L328's interface log2 q_(n+1) < 9 + (133/10) log2 q_n applied
# three times (q_(j+1) <- q_j <- q_(j-1) <- q_(j-2)).
A158, C133 = Fraction(158, 100), Fraction(133, 10)
c0, c1 = 9 * (1 + C133 + C133**2), C133**3
need = lambda L: 24 + 4 * (c0 + c1 * L)
L0 = next(L for L in range(1, 60) if A158 * 2**L >= need(L))
print(f"[Y6] three-fold L328 chain: log2 q_(j+1) < {c0} + {c1} * L, L = log2 q_(j-2);"
      f" smallest L with (158/100)2^L >= 24 + 4(c0 + c1 L) is L0 = {L0}")
print(f"[Y6]   at L={L0-1}: {float(A158*2**(L0-1)):.0f} < {float(need(L0-1)):.0f};"
      f" at L={L0}: {float(A158*2**L0):.0f} >= {float(need(L0)):.0f}"
      f"  (LHS exponential, RHS linear, so it holds for every L >= {L0})")
first = next(n for n in range(1, 118) if Q[n].bit_length() >= L0 + 1)
print(f"[Y6] bitlen(q_n) >= {L0+1} (so log2 q_n >= {L0}) first at n = {first}"
      f" (bitlen q_{first} = {Q[first].bit_length()}); Q increases, so all n >= {first}")
print(f"[Y6] => the converse holds for every j >= {first+2} from L328 alone; the finite"
      f" part is j = 8..{first+1}, decided exactly above. Combined with the forward"
      f" theorem: for EVERY j >= 8, Cond_3 fails <=> a_j <= 2.")
if L0 != 17 or first + 2 > 8 + 110:
    bad(f"the L328 threshold moved: L0={L0}, first={first}")

if CONTROL == "assume_all_levels":
    if len(failing) != 110:
        bad("planted control assume_all_levels: asserting Cond_3 fails at all 110 "
            f"levels, but it fails at only {len(failing)}")

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output") / "cond3_scope_output.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(
    json.dumps({"cond3_failing": failing, "small_digit_levels": small,
                "mismatches": mismatch, "second_disjunct_levels": second,
                "failures": FAIL, "control": CONTROL},
               indent=2, sort_keys=True) + "\n")
print(f"[N6] {'PASS' if not FAIL else 'FAIL'} ({len(FAIL)} failures)")
raise SystemExit(0 if not FAIL else 1)
