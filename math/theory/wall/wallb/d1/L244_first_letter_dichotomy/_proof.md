---
name: theory/wall/wallb/d1/L244_first_letter_dichotomy/_proof
title: Proof of L244 (first-letter dichotomy)
desc: |
  Proof of L244 (first-letter dichotomy): qv odd makes qv + 1 and
  qv - 1 consecutive even integers; v_2 = 1 picks out the residue
  2 (mod 4), which exactly one neighbor occupies, and the owner
  congruence c == 2 - qv (mod 4) is the same residue statement
  read from c.
tags: []
sources: []
created: 2026-07-24T00:42:20Z
updated: 2026-07-24T00:42:20Z
---

# Proof of L244 (first-letter dichotomy)

***

Let v and q be odd integers with q >= 3. Then qv is odd, so qv + 1
and qv - 1 are consecutive even integers.

**Owner form.** For an even integer m, v_2(m) = 1 iff m == 2 (mod 4).
For c in {+1, -1}: qv + c == 2 (mod 4) iff c == 2 - qv (mod 4). Since
qv + c is even and nonzero (|qv| >= 3 excludes qv + c = 0), this is
exactly v_2(qv + c) = 1 <-> c == 2 - qv (mod 4).

**Dichotomy.** qv is odd, so qv == 1 or 3 (mod 4). If qv == 1
(mod 4) then 2 - qv == 1 (mod 4), so c = +1 satisfies the owner
congruence and c = -1 (== 3 mod 4) does not: v_2(qv + 1) = 1 and
v_2(qv - 1) != 1. If qv == 3 (mod 4) the roles swap. In each case
exactly one neighbor has valuation 1, and the conclusion holds in the
explicit-disjunction form (A and not B) or (B and not A). QED

The two mod-4 classes are both realized (q = 3: v = 1 gives
qv == 3 (mod 4), v = 3 gives qv == 9 == 1 (mod 4)), so neither
disjunct is vacuous, and the hypotheses are satisfiable (q = 3,
v = 1).
