---
name: theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_proof
title: Proof of L235 (Theorem BA repaired pin)
desc: |
  Complete self-contained proof: notation and the min-to-min block
  decomposition, the two repairs (best-approximation strength,
  degenerate CF head), the continued-fraction layer proved on-page
  (residue identity, pair-sum bound, Theorem BA), the literature
  pins restated with exact citations, the six-step chaining, the
  certified headline arithmetic at (92, 2^71-1), and the kill-test
  record.
tags: []
sources: []
created: 2026-07-23T22:29:51Z
updated: 2026-10-07T19:47:56Z
---

# Proof of L235 (Theorem BA repaired pin)

***

## 1. Setting and notation

Shortcut map C(n) = (3n+1)/2 (n odd), n/2 (n even). A nontrivial cycle
with m local minima n_1, ..., n_m (cyclically ordered) decomposes into m
min-to-min blocks: block b starts at the local minimum n_b with
k_b >= 1 odd steps (steps from odd values, each of which multiplies by
3, adds 1, and halves once), followed by l_b >= 1 pure halvings, ending
at the next local minimum n_{b+1}. Every step of the cycle lies in
exactly one block, so with K = Sum_b k_b (odd steps) and
A = Sum_b (k_b + l_b) (total halvings; each odd step halves once), the
cycle equation 2^A x = 3^K x + (positive term) forces 2^A > 3^K, i.e. in
logarithmic form

Lambda := A ln 2 - K ln 3 > 0.

The **block form** of block b is Lambda_b := (k_b + l_b) ln 2 -
k_b ln 3, so Sum_{b=1}^m Lambda_b = Lambda. Block b is **upper** iff
Lambda_b > 0, iff 2^{k_b + l_b} > 3^{k_b}; no block form is zero since
delta := log2 3 is irrational. delta's continued fraction is
[1; 1, 1, 2, 2, 3, 1, 5, 2, 23, ...] with convergents p_n/q_n
(q_0 = q_1 = 1) and pair sums s_n := q_n + q_{n+1}. The s_n are strictly
increasing: s_{n+1} - s_n = q_{n+2} - q_n = a_{n+2} q_{n+1} > 0.

A **verified floor** X means: every element of a nontrivial cycle
exceeds X (x_min > X).

## 2. The two repairs

1. **Best-approximation strength.** The argument consumes "q_{n(b)} <=
   k_b < q_{n(b)+1} implies ||k_b delta|| >= |q_{n(b)} delta -
   p_{n(b)}|". The classical weak best-approximation inequality covers
   only q <= q_n; for k_b strictly between q_n and q_{n+1} it says
   nothing, and the chaining below genuinely needs the range all
   q < q_{n+1}. That strong form is the best-approximation theorem of
   the second kind; Theorem BA below states and proves it
   self-contained, so the pin carries no unpinned external dependency.
2. **Degenerate CF head.** q_0 = q_1 = 1 for delta, so "the n with
   q_n <= k_b < q_{n+1}" is ill-posed at the head. Convention used
   throughout: n(b) := max{n : q_n <= k_b}; then n(b) >= 1 and
   k_b < q_{n(b)+1} automatically.

## 3. The continued-fraction layer, self-contained

Throughout, alpha is irrational with continued fraction
[a_0; a_1, a_2, ...], convergents p_n/q_n, and complete quotients
alpha_{n+1} = [a_{n+1}; a_{n+2}, ...] (so a_{n+1} < alpha_{n+1} <
a_{n+1} + 1). Two classical identities are used: the determinant
identity p_n q_{n+1} - p_{n+1} q_n = (-1)^{n+1}, and the expansion
by complete quotients alpha = (alpha_{n+1} p_n + p_{n-1}) /
(alpha_{n+1} q_n + q_{n-1}); both follow by induction from the
recurrences p_{n+1} = a_{n+1} p_n + p_{n-1}, q_{n+1} = a_{n+1} q_n +
q_{n-1}.

**Lemma CF1 (residue identity, sides, and the pair-sum bound).** For
n >= 0, with residue r_n := q_n alpha - p_n:

r_n = (-1)^n / (alpha_{n+1} q_n + q_{n-1}).

Consequently (i) the r_n alternate in sign -- for alpha = delta, whose
integer part is a_0 = 1, the odd-index convergents lie on the upper side
(p_n - q_n delta > 0 iff n odd); and (ii) 1/(q_n + q_{n+1}) < |r_n| <
1/q_{n+1}.

*Proof.* Clearing the complete-quotient expansion:
alpha (alpha_{n+1} q_n + q_{n-1}) = alpha_{n+1} p_n + p_{n-1}, so
alpha_{n+1} (q_n alpha - p_n) = -(q_{n-1} alpha - p_{n-1}), i.e.
r_n = -r_{n-1}/alpha_{n+1}. Unwinding to r_{-1} = q_{-1} alpha -
p_{-1} = -1 (with the standard seeds p_{-1} = 1, q_{-1} = 0) gives
r_n = (-1)^n / (alpha_{n+1} alpha_n ... alpha_1); the same unwinding of
the denominator recurrence identifies alpha_{n+1} alpha_n ... alpha_1 =
alpha_{n+1} q_n + q_{n-1}, which is the displayed identity. Signs
alternate since the denominator is positive. For (ii): a_{n+1} <
alpha_{n+1} < a_{n+1} + 1 gives q_{n+1} = a_{n+1} q_n + q_{n-1} <
alpha_{n+1} q_n + q_{n-1} < (a_{n+1} + 1) q_n + q_{n-1} = q_{n+1} + q_n,
and taking reciprocals flips the inequalities. QED

(The lower bound |q_n alpha - p_n| > 1/(q_n + q_{n+1}) = 1/s_n is the
pair-sum bound the chaining uses; the side statement (i) is recorded
because downstream corner claims consume it.)

**Theorem BA (strong best approximation).** Let alpha be irrational
with convergents p_n/q_n, n >= 1. For all integers p, q with
1 <= q < q_{n+1}:

|q alpha - p| >= |q_n alpha - p_n|.

*Proof.* Since p_n q_{n+1} - p_{n+1} q_n = +-1, the linear system
a p_n + b p_{n+1} = p, a q_n + b q_{n+1} = q has a unique integer
solution (a, b). If b = 0 then a != 0 (since q >= 1) and |q alpha - p| =
|a| |q_n alpha - p_n| >= |q_n alpha - p_n|. If a = 0 then
q = b q_{n+1} >= q_{n+1} (b >= 1 since q >= 1), excluded. Otherwise
ab != 0: if a and b had equal signs, then from q = a q_n + b q_{n+1}
either q >= q_n + q_{n+1} > q_{n+1} (both positive) or q < 0 (both
negative), both excluded; so a and b have opposite signs. By Lemma CF1
the residues r_n = q_n alpha - p_n and r_{n+1} = q_{n+1} alpha - p_{n+1}
have opposite signs, hence a r_n and b r_{n+1} have EQUAL signs, so

|q alpha - p| = |a r_n + b r_{n+1}| = |a| |r_n| + |b| |r_{n+1}| >=
|a| |r_n| >= |q_n alpha - p_n|. QED

(Khinchin, *Continued Fractions*,
[[../library/khinchin_continued_fractions/theorem_17|Theorem 17]] is the
textbook statement for 1 <= q <= q_n; the range q_n < q < q_{n+1} follows
from his Theorem 16 together with the strict decrease of |q_k alpha - p_k|
in k, which the book derives only while proving Theorem 17 (pages 27-28),
and the proof is included so this page stands alone.)

## 4. External inputs (literature pins)

Restated exactly; none is re-derived here.

- **C2 (verified floor).** x_min > X. At the headline instance
  X_0 = 2^71 - 1 = 2361183241434822606847, the provenance is the Barina
  convergence-verification lineage: D. Barina, "Convergence
  verification of the Collatz problem", J. Supercomputing 77 (2021)
  2681-2688 (published extent: below 2^68); the 2^71 extent is that
  computation's continuation, D. Barina, "Improved verification limit
  for the convergence of the Collatz conjecture", J. Supercomputing 81
  (2025), art. 810, Section 6 and Table 10 (every positive integer below
  2^71 converges, reached 2025-01-15;
  [[../library/barina_2025_improved_verification_limit/section_6|Section 6]]),
  so no nontrivial cycle element is at most 2^71 - 1. The floor is a
  PARAMETER of the lemma; every instance states its floor and
  provenance.
- **C4 (analytic anchor).** For a nontrivial m-min cycle,
  0 < Lambda < Sum_{i=1}^m 1/x_i < m/x_min. Simons-de Weger,
  "Theoretical and computational bounds for m-cycles of the
  3n+1-problem", version 1.44 (Aug 2010) of the paper published in
  Acta Arith. 117.1 (2005), Lemma 4 and Corollary 5.
  (SdW state the corollary for m >= 2; at the band below, m >= 91, the
  scope is satisfied.)
- **C7 (band ceiling).** K < 1.4784 m delta^m on the band
  91 <= m <= 515619. SdW v1.44 (2010), Theorem 3(d) (the 1.4784 is the
  printed band constant, attained at m = 91). The band edges are the
  v1.44 figures: the 2005 printing's corresponding corollary carries
  different edges because its floor era proved m <= 68. Printed input,
  not re-derived; sharper per-m ceilings would only widen the
  exclusion (fire earlier), never shrink it.
- **Context, not consumed:** m <= 91 carries no nontrivial cycle at
  all (C. Hercher, "There are no Collatz m-cycles with m <= 91",
  arXiv:2201.00406v3; J. Integer Seq. 26 (2023), art. 23.3.5,
  Theorem 23) -- so m = 91, though inside the band and fired by the
  mechanism, is redundant, and m = 92 is the least open row.

## 5. Statement of record

**Lemma (all-upper-block exclusion, parametric).** Let X >= 1 be a
verified floor and suppose a nontrivial 3n+1 cycle has m local minima
with 91 <= m <= 515619 (the C7 band), x_min > X, and every block form
upper: Lambda_b > 0 for all b = 1..m. Define

n*(X, m) := least n >= 0 with s_n = q_n + q_{n+1} > X ln 2 / m.

Then K >= m * q_{n*(X,m)}. In particular, if q_{n*(X,m)} >=
1.4784 delta^m, no such cycle exists (contradiction with the C7
ceiling K < 1.4784 m delta^m).

## 6. Proof

For every block b:

1. 0 < Lambda < m/x_min < m/X, by C4 and the floor C2.
2. Lambda_b <= Sum_{b'} Lambda_{b'} = Lambda < m/X: all m terms are
   positive by the all-upper hypothesis, so each is at most the sum.
3. Lambda_b > 0 with integers (k_b + l_b, k_b) forces k_b + l_b >=
   ceil(k_b delta) (the least integer strictly above the irrational
   k_b delta), so Lambda_b = ((k_b + l_b) - k_b delta) ln 2 >=
   (ceil(k_b delta) - k_b delta) ln 2 >= ||k_b delta|| ln 2, where
   ||.|| is the distance to the nearest integer (k_b delta is never an
   integer, delta being irrational).
4. Combining 2 and 3: ||k_b delta|| < m / (X ln 2).
5. Let n(b) := max{n : q_n <= k_b} (well-defined and >= 1 since
   q_1 = 1 <= k_b, per the head convention of sec 2). Theorem BA
   applies with n = n(b) (as k_b < q_{n(b)+1}), with q = k_b and p the
   nearest integer to k_b delta: ||k_b delta|| >= |q_{n(b)} delta -
   p_{n(b)}|. By Lemma CF1(ii), |q_{n(b)} delta - p_{n(b)}| >
   1/s_{n(b)}. Chaining with step 4: 1/s_{n(b)} < m/(X ln 2), i.e.
   s_{n(b)} > X ln 2 / m. Since the s_n are strictly increasing (sec 1)
   and n*(X, m) is the LEAST index over the threshold: n(b) >= n*(X, m).
   Since the q_n are nondecreasing: k_b >= q_{n(b)} >= q_{n*(X,m)}.
6. Summing over the m blocks: K = Sum_b k_b >= m q_{n*(X,m)}. If
   q_{n*(X,m)} >= 1.4784 delta^m, this contradicts the C7 ceiling
   K < 1.4784 m delta^m. QED

## 7. Headline instance (m = 92, X_0 = 2^71 - 1)

All constants certified by `evidence/main.py` from exact-rational
enclosures (certified continued fraction of delta; ln 2 by an exact
alternating-free series with proved tail bound; every decided comparison
exact).

- n*(X_0, 92) = 37: s_37 = q_37 + q_38 = 27444133206411171953 (which is
  also the convergent q_39, since a_39 = 1) is the least pair sum
  exceeding X_0 ln 2 / 92 ~ 1.7789e19.
- q_37 = 4640282259296926456, so all-upper forces K >= 92 q_37 =
  426905967855317233952 ~ 4.2691e20.
- K_ceil(92) = 1.4784 * 92 * delta^92 in [3.4302597e20, 3.4302598e20],
  so 92 q_37 > K_ceil(92) with ratio ~ 1.2445: **no 3n+1 cycle with 92
  minima above the Barina floor has all min-to-min block forms on the
  upper side.**
- At m = 93, X_0 the mechanism does NOT fire: 93 q_37 =
  431546250114614160408 ~ 4.3155e20 < K_ceil(93) ~ 5.4959e20 (ratio
  0.7852). m >= 93 is open at X_0; the exact floor at
  which each row falls is L237's firing map
  (X_fire(93) = 3682196883689853745429 ~ 1.56 X_0).

## 8. Sharpness and load-bearing hypotheses (kill-test record)

The following checks, re-run by `evidence/main.py`, pin down that every
hypothesis is load-bearing.

1. **The 3n-1 twin fails three ways.** All three realized 3n-1 cycles
   (minima 1; 5; 17) have 3^K > 2^A exactly (integer power comparison),
   so Lambda < 0 and the C4 anchor side is unavailable; their m in
   {1, 2} lies outside the C7 band; and the 17-cycle's blocks
   (k, l) = (4, 1), (3, 3) have signs (-, +) by exact integer power
   comparison -- sign-MIXED, so even the mirrored all-lower hypothesis
   fails on it.
2. **Fires exactly at m = 92 among open rows.** The fire set at X_0
   within the band head 91..140 is exactly {91, 92}; m = 91 is
   redundant (Hercher, sec 4); among open rows (m >= 92) the fire set
   is exactly {92}; m = 93 is certified non-firing.
3. **The mirrored version is vacuous on the twin's realized all-lower
   cycles, two independent ways.** The twin's 1- and 5-cycles are
   single-block all-lower words, so the mirrored hypothesis is realized
   there -- and the mirrored chain produces no contradiction against
   them: their verified floor is trivial (X = 1 gives n* = 0, rung
   q_0 = 1, forced bound K >= m, satisfied on all three: K = 1 >=
   m = 1, K = 2 >= m = 1, K = 7 >= m = 2), and their m in {1, 2} is
   outside the band. A floor-blind or band-blind version of this claim
   would be FALSE.

## 9. Scope honesty

- Word-class exclusion only: zero wedge cells removed. Wedge witnesses
  are compatible with sign-mixed blocks; the all-upper corner of word
  space at m = 92 is closed above the floor, nothing else.
- The cancellation escape stands: two blocks with Lambda_1 ~ -Lambda_2
  can carry the approximation depth jointly while each block's k_b
  stays small. This pin does not extend past it (see
  doors/sign_mixed_cancellation).
- Everything here is with respect to the PRINTED band ceiling
  1.4784 m delta^m.
