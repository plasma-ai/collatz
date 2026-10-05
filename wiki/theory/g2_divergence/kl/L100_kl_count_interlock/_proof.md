---
name: theory/g2_divergence/kl/L100_kl_count_interlock/_proof
title: Proof of L100 (KL-Count interlock)
desc: |
  Proof of L100: Lemma GT by two exact windows over the engine
  floor (16^(1/4) = 2 makes both constants exact); the S_W theorem
  by the non-periodic/periodic case split with the odd-minimum
  witness 3m + 1 and one integer ratio certificate per track;
  Theorem' for genuine T and T_minus; the verdict by conjunction
  with L99.
tags: []
sources: []
created: 2026-07-23T21:00:59Z
updated: 2026-07-23T21:00:59Z
---

# Proof of L100 (KL-Count interlock)

***

Inputs, at their filed statements: the class-A axioms (L32); the backward
package BX(eps, K) with labels lambda_k and the backward maps E/O (L96);
the engine floor (L97(i)): in any class-A member with BX(eps, 2), every
non-periodic unit-label root u0 has #{v in Anc(u0) : s(v) <= x} >=
(1/2) (x/s~(u0))^(1/4) for all x >= s~(u0), where s~ = s + 2 C1; the
witness S_W, its constants (1, 4, 2), and its full BX compliance with the
piecewise conjugacy labels lambda_k = track index mod 3^k
([[theory/g2_divergence/kl/L99_sw_full_package/_index|L99]], whose proof also
fixes the notation g, F-track, G-track used below). The grade pair
(9/40, 1/4) is that of L40; it enters as a calibration constant only.

## 1. The schema

**Definition (KL-Count(theta, c)).** Let S = (X, T, s, pi) be a class-A
member carrying labels lambda (any BX level >= 1), with s(x) >= 1 for all
x. S satisfies KL-Count(theta, c) if for EVERY u in X with
lambda_1(u) != 0 and EVERY real x >= s(u):

    #{v in Anc(u) : s(v) <= x} >= c (x / s(u))^theta.

Quantifier notes, matching the L40 grade exactly: every unit-label root
(the class analog of the arithmetic condition "3 does not divide the
root"); no exceptional roots; all x from the root's own size on; absolute
constants. The **L40 grade** is KL-Count(9/40, 1/4).

## 2. Lemma GT (grade transfer -- exact)

**Lemma.** Let S be a class-A member with s >= 1 satisfying BX(eps, 2),
C1 its Ax2 constant, s~ = s + 2 C1. Let u in X be any point, and suppose
Anc(u) contains a NON-PERIODIC UNIT-LABEL point w with

    s~(w) <= 16 s(u).

Then for every real x >= s(u):

    #{v in Anc(u) : s(v) <= x} >= (1/4) (x / s(u))^(1/4).

**Proof.** Two windows. (1) For s(u) <= x < s~(w): u itself lies in
Anc(u) with s(u) <= x, so the count is >= 1; and the right side is
(1/4)(x/s(u))^(1/4) < (1/4)(s~(w)/s(u))^(1/4) <= (1/4) 16^(1/4) =
1/2 < 1, using 16^(1/4) = 2 exactly. (If s~(w) <= s(u) this window is
empty.) (2) For x >= s~(w): w in Anc(u) gives Anc(w) subset Anc(u), and
the engine (L97(i), applicable since w is non-periodic and unit-label and
x >= s~(w)) gives

    count >= (1/2) (x/s~(w))^(1/4)
           = (1/2) (s(u)/s~(w))^(1/4) (x/s(u))^(1/4)
          >= (1/2) (1/16)^(1/4) (x/s(u))^(1/4)
           = (1/4) (x/s(u))^(1/4).                                QED

**Corollary (grade subsumption).** Under the same hypotheses, count >=
(1/4)(x/s(u))^(9/40) for all x >= s(u): x/s(u) >= 1 and 1/4 = 10/40 >
9/40 give (x/s(u))^(1/4) >= (x/s(u))^(9/40). The (1/4, 1/4) floor implies
the L40-grade floor pointwise, with the same constant.

**Self-witness case.** If u itself is non-periodic and unit-label, take
w = u: the hypothesis reads s(u) + 2 C1 <= 16 s(u), i.e.
2 C1 <= 15 s(u) -- true for every u (s >= 1) whenever C1 <= 7. So in ANY
class-A member with C1 <= 7 satisfying BX(eps, 2) and s >= 1, every
non-periodic unit-label root already carries the (1/4, 1/4) floor.

## 3. Theorem: S_W carries the full grade, unconditionally

**Theorem.** S_W (labels of L99, C1 = 4, s = id) satisfies
**KL-Count(1/4, 1/4)** -- hence also the L40 grade KL-Count(9/40, 1/4) --
at EVERY unit-label root, with no exceptional roots and no unproved case
split.

**Proof.** Let u be a unit-label root.

**Case 1: u non-periodic.** Self-witness case of Lemma GT (C1 = 4 <= 7).

**Case 2: u periodic**, i.e. u lies on a T-cycle Z. Each track of S_W is
conjugate to the genuine shortcut map T0 (L99, proof Step 0), so the
periodic points of S_W are exactly the conjugate images of T0-periodic
points: Z = 5 Z_0 or Z = g(Z_0) for a T0-cycle Z_0 in Z+. Going around
the cycle puts every cycle point in the ancestry of every other, so
Anc(u) = Anc(Z) is one set for all u in Z; we construct one witness w per
cycle and certify the Lemma-GT ratio against the SMALLEST cycle point
u_min (for any other root u on Z, s(u) >= s(u_min) only helps the
hypothesis s~(w) <= 16 s(u)).

Let m := min Z_0. Then m is ODD: were m even, T0(m) = m/2 < m would be a
smaller cycle element. Put u* := T0(m) = (3m + 1)/2 (on Z_0) and
w0 := 2 u* = 3m + 1, the even-type T0-preimage of u*. Then:

- **w0 is off the cycle, hence non-periodic:** T0 restricted to a cycle
  is a bijection of the cycle, so the unique cycle point mapping to u* is
  m; if w0 were on Z_0 it would equal m, but 3m + 1 > m. An off-cycle
  point whose forward orbit meets a cycle is non-periodic.
- **w0 is unit-index:** 3m + 1 = 1 mod 3.

Per track, the Lemma-GT hypothesis at the minimal root is one integer
inequality:

- **Z = 5 Z_0 (F-track; includes the planted cycle {5, 10}, m = 1).**
  Witness w := 5 w0 = 5(3m + 1): non-periodic and unit-label
  (lambda_1(w) = w0 mod 3 = 1), and T(w) = 5 u* lies on Z, so w is in
  Anc(Z). Ratio: s~(w) = 5(3m + 1) + 8 = 15m + 13, and s(u_min) = 5m, so
  s~(w) <= 16 s(u_min) iff 15m + 13 <= 80m iff 13 <= 65m -- true for all
  m >= 1.
- **Z = g(Z_0) (G-track; includes the true cycle {1, 2}, m = 1).**
  Witness w := g(w0) = g(3m + 1): non-periodic, unit-label, in Anc(Z).
  For m = 1 (the known cycle): w = g(4) = 4, s~(w) = 12 <= 16 = 16 s(1).
  For m >= 2 (any hypothetical cycle; T0-cycle minima are odd, so in fact
  m >= 3): the displacement bound |4 g(n) - 5n| <= 4 (L49; re-verified on
  L99's evidence) gives s~(w) = g(3m + 1) + 8 <= (5(3m + 1) + 4)/4 + 8 =
  (15m + 41)/4 and s(u_min) = g(m) >= (5m - 4)/4, so s~(w) <=
  16 s(u_min) is implied by 15m + 41 <= 16 (5m - 4), i.e. 105 <= 65m --
  true for all m >= 2.

In every case Lemma GT applies to every root u on Z, giving the
(1/4, 1/4) floor for all x >= s(u). Zero-label roots are outside the
schema's quantifier. QED.

## 4. Theorem': the two mission maps carry it too

Genuine T (eps = +1) and T_minus (eps = -1) -- shortcut maps on Z+ with
s = id, labels n mod 3^k, C1 = 1, satisfying BX(eps, K) for all K (L96)
-- satisfy KL-Count(1/4, 1/4) at every unit root, hypothetical cycles
included. Non-periodic roots: self-witness case (C1 = 1 <= 7). A cycle
with minimum m (odd, as above -- both maps halve even points) has the
off-cycle unit witness w = 2 T(m) = 3m + eps with s~(w) = 3m + eps + 2 <=
16 m for all m >= 1, both signs (at m = 1: 6 <= 16 and 4 <= 16). For
T_minus this covers all three known attractors at once, and any others.
The grade is therefore not a special property of the rearranged witness:
it is the generic floor of BX(eps, 2) members with small C1.

## 5. The verdict

**VERDICT: SATISFIABLE.** The counting axiom at the L40 grade -- uniform
theta = 9/40, c = 1/4, absolute constants, every admissible (unit-label)
root, all x >= s(root) -- is satisfiable in class A JOINTLY with: the
full backward package BX(eps, K) at every level, Ax1-Ax3 with uniform
O(1) itinerary discrepancy, and a model-internal bad set of lower density
>= 1/5. Witness: S_W (L49 for Ax1-Ax3 and the bad-set density; L99 for
the full package; the Theorem above for the grade -- indeed for the
strictly stronger native grade KL-Count(1/4, 1/4)).

**Meta-form.** Any proof of "the exceptional set is empty (or null in
density)" -- for the genuine map or for any class member -- must consume
at least one input outside Ax1-Ax3 + BX(eps, K) + KL-Count(1/4, 1/4),
since S_W satisfies all of these and fails the conclusion. An example of
such an input: the 2-adic affine integrality that blocks the two-track
construction itself (the Level-M rigidity recorded with
[[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index|L35]]).
Counting floors at this grade are a constraint-atlas entry, not a
minimal-extra-hypothesis candidate.

## 6. Machine verification

`evidence/main.py` checks, in cleared-denominator exact integers: the
self-witness bound 2 C1 <= 15 s at C1 = 4 and s = 1; the exactness facts
2^4 = 16 (window-1 constant (1/4) 16^(1/4) = 1/2 and window-2 constant
(1/2)(1/16)^(1/4) = 1/4); the F-track certificate 15m + 13 <= 80m and the
G-track certificates (m = 1 instance and, for m >= 2, both the exact form
g(3m + 1) + 8 <= 16 g(m) and the bracket 15m + 41 <= 16(5m - 4)) over a
large m-range; Theorem's witness facts on both known cycles (w = 20 and
w = 4: off-cycle, unit-label, one step above the cycle); Theorem' both
signs (3m + eps + 2 <= 16m); and the (1/4, 1/4) and (9/40, 1/4) floors
directly against BFS ancestry counts of S_W at the roots 4 and 20
(off-cycle roots of L99) and 1 and 5 (on-cycle roots, one per track).
