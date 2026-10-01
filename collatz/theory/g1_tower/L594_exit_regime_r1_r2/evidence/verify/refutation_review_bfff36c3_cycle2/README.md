---
name: theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_bfff36c3_cycle2/README
title: L594 second-cycle legs
desc: |
  Run sheet for the second-cycle L594 legs: the exact rerun lines from
  the repository root, the expected output lines, the structural
  disjointness of the census recount from the author's probe, and the
  planted controls that make the checks fail.
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-09-17T20:45:00Z
---

# L594 second-cycle legs

***

Exact rerun from the repository root (standard library only, exact
integers throughout):

```sh
python3 collatz/theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_bfff36c3_cycle2/recount_c_map.py
python3 collatz/theory/g1_tower/L594_exit_regime_r1_r2/evidence/verify/refutation_review_bfff36c3_cycle2/math_checks.py
```

Neither leg writes a file. Both exit 0 on the frozen subject; the recount
exits 0 whether or not the counts match, so its verdict is the printed
`MATCH_PINNED` line, and the mathematical checks print their results as
lines to be read against the expectations below.

## Expected output

`recount_c_map.py` (about a second) prints exactly

```text
anchor_hops 1888645 failures 0 exits 1354874 {'g_ge_2_only': 790842, 'joint': 197827, 'bank_increase_g1': 366205} gcd>1 exits 202661 plus-control fires 202661
MATCH_PINNED True
```

`math_checks.py` (under a second) prints exactly

```text
162979 hops; THEOREM U failures 0 ; R-1 failures 0
regime hop violating m < 4m' (bracket is NOT claimed there): (9, 1, 5, 3, 1)
g=1 hops with m' == m below 20000 (only 1->1 is possible): set()
per-window family d=1..120 all clauses: True
staircase [3, 5, 8, 13, 21, 34, 54, 86, 137] every hop regime+bracket+coprime: True seed bits 369
```

The regime hop `(9, 1, 5, 3, 1)` (seed 9: d = 1, m = 5, d' = 3, m' = 1) is
expected: the lower bracket m < 4m' is claimed only on the near-critical
landing d' = ceil(d log2 3), so its failure on other regime hops shows the
statement's scoping is load-bearing, not a defect.

## Structural disjointness

The author's `exit_price_probe.py` iterates the shortcut map T, detects
anchors as maximal-odd-run starts, computes each hop through THEOREM U and
builds score and suffix arrays before classifying exits. The recount walks
the 3n+1 map C instead of T, never computes THEOREM U and builds no arrays:
an anchor of the T-orbit is an odd value that follows a run of at least two
halvings of C (or the seed's first odd value), the T-gap of the hop ending
there is the halving count minus one, and the mantissa is x + 1 with its
factors of two stripped. For every hop it checks gcd(m, m') | 2^g - 1
directly, classifies the complement of the regime {g = 1 and m' <= m}, and
counts the hops with gcd(m, m') > 1 not dividing 2^g + 1 as the
wrong-divisor control. A bug in the author's anchor detection, hop identity
or array bookkeeping cannot reproduce the same five counts by this route.

`math_checks.py` re-derives the claim's arithmetic on its own: THEOREM U and
R-1's coprimality by literal T-iteration over every anchor hop of all odd
seeds below 20,000; the bracket m_1 < m_0 < 4 m_1 with g = 1 and the landing
depth on the per-window family for every d = 1..120 (the family member
built as the least odd m with v2(3^d m + 1) = d' + 1); the search for a
regime hop violating the lower bracket outside the scoped landing; the
absence of m' = m at g = 1 below 20,000 (only the trivial hop 1 -> 1 is
possible); and the nine-depth near-critical staircase [3, 5, 8, 13, 21, 34,
54, 86, 137] realized by a bit-by-bit 2-adic lift of its parity word, every
hop checked for regime, bracket and coprimality.

## Failing inputs

The report's planted controls, each applied to a scratch copy of the frozen
`evidence/` folder, show the author's gate can fail: A, the pinned
`anchor_hops` count set to 1,888,644, gives `FAIL pinned:anchor_hops`,
`RESULT RED`, exit 1; B, the cofactor test `carry % s` changed to
`(carry + 2) % s`, gives `FAIL no_identity_or_scope_failures`,
`RESULT RED`, exit 1; D, the regime widened to `g <= 2`, fails three pinned
counts and the mutation check, `RESULT RED`, exit 1; C shows the witness
probe's bracket line is printed, not asserted (reviewer's Finding 1). For
the recount, any change to a pinned count or to the cofactor divisor flips
`MATCH_PINNED` to `False`; for the mathematical checks, a wrong hop
identity prints a nonzero failure count and a wrong landing depth prints
`False` on the family or staircase line.
