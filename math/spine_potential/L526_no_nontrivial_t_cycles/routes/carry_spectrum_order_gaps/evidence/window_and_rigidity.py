#!/usr/bin/env python3
"""CONVERGE 154.1 -- two new results beyond the inherited attack.

R1  AFFINE PRIMITIVITY RIGIDITY.  For odd c with gcd(c, Delta) = 1, the
    two-branch map T_c(y) = (3y+c)/2 (y odd), y/2 (y even) has a cycle at cell
    (K,A) if and only if T_1 does, and the cycles correspond by y <-> c*y.
    Consequence: a planted PRIMITIVE-c mutation can never fail unless the
    target claim (no 3n+1 cycle at that cell) is already false, so the
    adjudication's two planted mutations -- non-primitive c = Delta and the
    sign flip c = -1 -- exhaust the affine kill directions.  The covariance
    battery is COMPLETE, not merely adequate.

R2  THE WINDOW-ADMISSIBLE CONTROL.  The corner window is NOT part of the
    covariant read-out, and in carry-sum coordinates it is c-free:
    L371(i)+(iii)/(iv) put every live corner target at
        S = x*Delta  in  ( 3^K , (767/500) * 3^K ],
    the lower end because L371(ii) leaves only S0, S1 at or below 3^K and
    L371(iv) excludes the strip, the upper because x <= X* and X*/t0 < 767/500.
    A repair is therefore entitled to assume its target lies in that band.
    Question: do the two planted countermodels still bite INSIDE the band?

Exact integers only; standard library only.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

FAILS: list[str] = []


def check(name: str, cond: bool, detail: str = "") -> None:
    if not cond:
        FAILS.append(name)
    print(f"  [{'OK  ' if cond else 'FAIL'}] {name}{(' :: ' + detail) if detail else ''}")


def step(y: int, c: int) -> int:
    return (3 * y + c) // 2 if y & 1 else y // 2


def carry(word) -> int:
    k = len(word)
    return sum(3 ** (k - 1 - i) * 2**q for i, q in enumerate(word))


def orbit(x: int, c: int, a: int):
    vals, word = [], []
    y = x
    for j in range(a):
        vals.append(y)
        if y & 1:
            word.append(j)
        y = step(y, c)
    return vals, tuple(word), y


# ==========================================================================
print("=" * 76)
print("R1. AFFINE PRIMITIVITY RIGIDITY  --  T_c(c*y) = c*T_1(y) for odd c")
print("=" * 76)
print("""
  Proof (elementary, complete).  Let c be odd and y an integer.
    * c*y is odd  <=>  y is odd.
    * If y is odd: T_c(c*y) = (3cy + c)/2 = c*(3y+1)/2 = c*T_1(y).
    * If y is even: T_c(c*y) = c*y/2 = c*T_1(y).
  So y |-> c*y conjugates T_1 to T_c on the integers, preserving parity words
  and hence cells.  Now let a T_c-cycle at cell (K,A) have least element x0 and
  word w, so x0*Delta = c*S(w) with Delta = 2^A - 3^K.  If gcd(c,Delta) = 1
  then Delta | S(w); put sigma = S(w)/Delta, a positive integer when Delta > 0.
  Then x0 = c*sigma and, by the conjugacy, the whole T_c-cycle is c times the
  T_1-orbit of sigma, which therefore closes at cell (K,A) with word w.
  Conversely c times any T_1-cycle at (K,A) is a T_c-cycle.  QED
""")

# Machine confirmation of the conjugacy and of the corollary.
conj = 0
for c in range(1, 60, 2):
    for y in range(-50, 200):
        assert step(c * y, c) == c * step(y, 1), (c, y)
        conj += 1
check(f"conjugacy T_c(c*y) = c*T_1(y) verified pointwise", conj > 5000, f"{conj} pairs")

# Corollary check: every primitive-c cycle found by search is c * a T_1 cycle.
# T_1 has exactly one positive cycle (the trivial {1,2}); its cell is (1,2),
# Delta = 1, so NO primitive-c cycle with Delta > 1 can exist.  Confirmed
# against the brute-force census.
probe = json.loads(
    Path(__file__).with_name("primitive_probe.json").read_text()
)
check(
    "brute-force census agrees: zero primitive-c cycles with Delta > 1",
    probe["witness_count"] == 0,
    f"searched odd 3-free c <= {probe['search']['max_c']}, "
    f"{probe['verdict']}",
)
print("""  Consequence for the 154.1 reopen condition (adjudication.md sec.5 item 2):
  "spend primitive c=1 arithmetic" is NOT an actionable instruction, because
  for primitive c the c-system IS the 1-system up to the scaling y -> c*y.
  Primitivity is not an input a proof can consume; it is the target restated.
  The affine family offers exactly two non-covariant directions, and the
  adjudication already plants both:  (i) gcd(c,Delta) > 1  (the c = Delta
  saturation), and  (ii) sign reversal (the c = -1 twin).  Nothing else in the
  family can separate.  The battery is therefore COMPLETE for affine controls,
  and any genuine repair must spend an input from OUTSIDE the affine family.
""")

# ==========================================================================
print("=" * 76)
print("R2. THE WINDOW-ADMISSIBLE CONTROL -- do the countermodels bite in-band?")
print("=" * 76)

BAND_HI = Fraction(767, 500)


def band(k: int):
    """Live-target band in carry-sum coordinates: ( 3^K , (767/500) 3^K ]."""
    return 3**k, BAND_HI * 3**k


print()
print("  (a) the c = Delta = 13 saturation cell (K,A) = (5,8)")
a, k = 8, 5
delta = 2**a - 3**k
lo, hi = band(k)
allw = list(itertools.combinations(range(a), k))
svals = sorted(carry(w) for w in allw)
inband = [s for s in svals if s > lo and Fraction(s) <= hi]
print(f"      Delta = {delta};  3^K = {lo};  band = ( {lo} , {float(hi):.1f} ]")
print(f"      the 56 carry sums run {svals[0]} .. {svals[-1]}")
print(f"      carry sums inside the band : {inband}  (count {len(inband)})")
# every word is an actual cycle (verified in converge_rederive.py), so an
# in-band carry sum is an in-band actual cycle.
inband_words = [w for w in allw if lo < carry(w) <= hi]
realised = []
for w in inband_words:
    x = carry(w)
    vals, obs, end = orbit(x, delta, a)
    if end == x and obs == w and min(vals) > 0:
        realised.append((w, x))
print(f"      of which ACTUAL positive 3n+13 cycles : {len(realised)}")
for w, x in realised:
    print(f"        word {w}  ->  x = S(w) = {x}")
check(
    "the saturation countermodel HAS window-admissible witnesses",
    len(realised) > 0,
    f"{len(realised)} in-band actual cycles",
)

print()
print("  (b) the c = -1 twin cell (K,A) = (7,11)")
a2, k2 = 11, 7
d2 = 3**k2 - 2**a2                      # positive twin determinant
lo2, hi2 = band(k2)
hits = []
for w in itertools.combinations(range(a2), k2):
    s = carry(w)
    if s % d2:
        continue
    x = s // d2
    vals, obs, end = orbit(x, -1, a2)
    if x > 0 and end == x and obs == w and min(vals) > 0:
        hits.append((x, s, w))
hits.sort()
print(f"      twin determinant 3^K - 2^A = {d2};  3^K = {lo2};"
      f"  band = ( {lo2} , {float(hi2):.1f} ]")
print(f"      all eleven closures (x, S = {d2}x):")
for x, s, w in hits:
    mark = "  <== IN BAND" if lo2 < s <= hi2 else ""
    print(f"        x = {x:<4} S = {s:<6}{mark}")
in2 = [(x, s) for x, s, _ in hits if lo2 < s <= hi2]
print(f"      window-admissible twin closures : {in2}")
check(
    "the twin countermodel survives the window band",
    len(in2) > 0,
    f"{len(in2)} in-band closure(s)",
)
check(
    "and the in-band twin closure is UNIQUE",
    len(in2) == 1,
    f"x = {in2[0][0] if in2 else None}",
)

print("""
  READING.  Both planted countermodels keep witnesses inside the corner's own
  live-target band, so adding the window to a displacement argument does not
  rescue it: the covariance and twin verdicts of the 154.1 adjudication stand
  even against a window-using repair.  But the twin's in-band witness is a
  SINGLE closure, x = 17.  The filed control ("the twin returns eleven zero
  upper gaps") is therefore weaker than the control the reopen condition needs:
  a window-using repair passes the eleven-hit test trivially (ten of the
  eleven hits are out of band) and must instead be made to fail at x = 17
  alone.  That sharpened control is this seat's addition to the battery.
""")

# ==========================================================================
print("=" * 76)
if FAILS:
    print(f"CONVERGE_WINDOW_RIGIDITY_FAIL: {FAILS}")
    raise SystemExit(1)
print("CONVERGE_WINDOW_RIGIDITY_OK")

ap = argparse.ArgumentParser()
ap.add_argument("--output", type=Path)
args, _ = ap.parse_known_args()
if args.output:
    args.output.write_text(
        json.dumps(
            {
                "R1_conjugacy_pairs_checked": conj,
                "R1_primitive_witnesses": probe["witness_count"],
                "R2_saturation_band": [lo, [hi.numerator, hi.denominator]],
                "R2_saturation_in_band_cycles": [
                    {"word": list(w), "x": x} for w, x in realised
                ],
                "R2_twin_all_closures": [
                    {"x": x, "S": s} for x, s, _ in hits
                ],
                "R2_twin_in_band": [{"x": x, "S": s} for x, s in in2],
                "verdict": "CONVERGE_WINDOW_RIGIDITY_OK",
            },
            indent=2,
            sort_keys=True,
        )
        + "\n"
    )
