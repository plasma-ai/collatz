---
name: theory/g0_cycles/L574_corner_unit_interval_certificate/_refutation
desc: |
  Refutation of L574 as stated: Corollary G2's clause "exactly
  10395 pairs (t, t') are live" is false — (28, 400) is provably
  non-live (its fixed point sits below the L369-cleared 2^58
  slice), and exact reverse enumeration rules out 741 of the
  10395 pairs. Theorem G at depth 1 is untouched.
tags: []
sources: []
created: 2026-07-29T19:48:53Z
updated: 2026-10-07T19:29:02Z
---

# theory/g0_cycles/L574_corner_unit_interval_certificate/_refutation

***

## The false clause

The statement asserts, in Corollary G2:

> liveness forces t <= 28, exactly 10395 pairs (t, t') are live

together with its "complete" and "10395 unit intervals" consequence
sentences. The bound t <= 28, t' <= 400 is a necessary OUTER box
(from the envelope q^t + 2 q^{t'} <= (7/3) q^t); necessity does not
make every pair in the box live, and no liveness test was performed —
the count 10395 = |{2 <= t < t' <= 400, t <= 28}| labels every box
pair live.

## The counterexample

For any word Corollary G2 covers at (t, t') = (28, 400), the fixed
point x satisfies, using only the row's own coarse bound T < 2^74 and
q = 2/3 (the tail is < dist(b, Z) <= 1/2 and the correction is
subtracted):

```
x - F < 2^74 (q^28 + 2 q^400) + 1/2 < 2^58 ,
```

exactly checkable: 3^28 = 22876792454961 > 2^44 (since
3^7 = 2187 > 2^11), so 2^74 q^28 = 2^74 * 2^28 / 3^28 < 2^{102-44}
= 2^58, with the q^400 term and the 1/2 negligible beside
the margin (the exact floor of the displayed rational is
221648310657874607, between 2^57 and 2^58). But the corner
window's live population sits strictly above F + 2^58: the bottom
2^58 slice is cleared (L369). So (28, 400) cannot be live, while the
census calls it live. With the sharp certified bound
T < floor(T) + 1, exact reverse enumeration rules out 741 of the
10395 pairs; even the coarse T < 2^74 bound rules out 368.
Re-verified in exact rational arithmetic at adjudication, before this
label moved.

## Also recorded: the census leg is decoration

The depth-2 evidence leg (`evidence/util/depth2.py`) exits 0
unconditionally — it emits no PASS/FAIL assertion and cannot fail if
the pair count, worst pair, or interval endpoints differ from the
statement. A harness leg with no failing input certifies nothing;
the repair replaces it with a leg that fails on any census mismatch.

## Scope of the refutation

Only the depth-2 exact-census clause and its consequence sentences
fall. Theorem G at depth 1 — the interval decomposition
x = b_t + tail - corr with tail < 1/100 and corr < 2^{-15}, the
staircase endpoints (150, 302), and the 1692-digit coverage count —
survived the independent pass's re-derivation; the base off-integer
calculations for the outer-box pairs also stand. The repair restates
Corollary G2 over the outer box with liveness as a tested predicate
and awaits independent verification as the restated whole. The
statement's candidate-vacuity clause consumes L575's fence; L575 was
refuted as stated with its caps surviving as a fragment — the strict
batch rule makes that citation a defect the repair restates against
L575's repaired successor.

Since the reviews, the counterexample's chain has been corrected: it
read "< 2^{102-44} / 2^{14} < 2^58", whose middle term 2^44 is not an
upper bound, and the stray "/ 2^{14}" is removed.
