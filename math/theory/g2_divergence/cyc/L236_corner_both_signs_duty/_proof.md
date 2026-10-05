---
name: theory/g2_divergence/cyc/L236_corner_both_signs_duty/_proof
title: Proof of L236 (corner both-signs duty)
desc: |
  Three-step proof of the both-signs duty at the corner cell
  (q_43, p_43): the positive total needs a positive term; no block
  form is zero; and all-upper fails because Theorem BA and the
  pair-sum bound force every all-upper block to k_b >= q_43, which
  m >= 2 blocks summing to q_43 cannot afford. All numerics
  certified by evidence/main.py.
tags: []
sources: []
created: 2026-07-23T22:40:00Z
updated: 2026-07-23T22:40:00Z
---

# Proof of L236 (corner both-signs duty)

***

## 1. Setting

Notation as in
[[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_proof|L235's _proof.md]]
section 1: delta = log2 3 with convergents p_n/q_n, block form
Lambda_b = (k_b + l_b) ln 2 - k_b ln 3. Constants of record (certified
by `evidence/main.py` from a fresh continued-fraction certification of
delta):

- q' = q_43 = 205632218873398596256,
- p' = p_43 = 325919355854421968365 (the m = 92 wedge-corner exponent
  pair),
- q_42 = 127940101513462006853,
- eps43 := p_43 - q_43 delta in
  [1.28410754226e-22, 1.28410754227e-22], so the total form at the
  cell is Lambda(q_43) = eps43 ln 2 in
  [8.900755224e-23, 8.900755225e-23].

Two facts from L235's self-contained continued-fraction layer are
consumed: **Theorem BA** (strong best approximation: 1 <= q < q_{n+1}
implies |q delta - p| >= |q_n delta - p_n|) and **Lemma CF1** (the
pair-sum bound |q_n delta - p_n| > 1/(q_n + q_{n+1}) and side
alternation: p_n - q_n delta > 0 iff n odd). Nothing else is consumed:
no verified floor, no band ceiling, no window, no cycle estimates. The
claim is unconditional at the cell.

## 2. Proof

Let m >= 2 and let (k_b, l_b)_{b=1..m} be integers with k_b >= 1,
l_b >= 0, Sum_b k_b = q_43 and Sum_b (k_b + l_b) = p_43. The total
form is the exactly computed number

Sum_b Lambda_b = p_43 ln 2 - q_43 ln 3 = eps43 ln 2 > 0,

positivity because index 43 is odd (upper side, Lemma CF1(i));
certified numerically to the bracket above.

1. **Not all lower.** The total eps43 ln 2 is positive, so some
   Lambda_b > 0.
2. **No zero blocks.** Lambda_b = 0 would make delta = log2 3
   rational.
3. **Not all upper.** Suppose Lambda_b > 0 for all b. Each term is
   then at most the (all-positive) sum: Lambda_b <= eps43 ln 2.
   Integrality (L235's proof, section 6 step 3) gives Lambda_b >=
   ||k_b delta|| ln 2, so ||k_b delta|| <= eps43 for every b. Now if
   some k_b < q_43, Theorem BA (with n = 42, since 1 <= k_b < q_43)
   gives ||k_b delta|| >= |q_42 delta - p_42|, and by Lemma CF1(ii)
   |q_42 delta - p_42| > 1/(q_42 + q_43) = 1/333572320386860603109 ~
   2.9979e-21. But eps43 ~ 1.2841e-22 < 1/(q_42 + q_43), certified
   with margin ratio ~ 23.35 -- contradiction. Hence EVERY k_b >=
   q_43; summing over the m blocks, q_43 = Sum_b k_b >= m q_43,
   forcing m <= 1 and contradicting m >= 2. QED

Certified comparison chain (evidence, exact intervals): eps43 <
1/(q_42 + q_43) < |q_42 delta - p_42| ~ 4.7832e-21; margin
(1/(q_42 + q_43)) / eps43 in [23.3, 23.4]. Supporting display:
1/eps43 ~ 7.7875e21 < q_43 + q_44 = 7941964418702608664581 -- the
latter is a SEMICONVERGENT (pair sum), not a convergent; the naming
matters because a reader scanning the convergent ladder will not find
it there.

## 3. Relation to the parametric mechanism

The proof is
[[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_index|L235]]'s chain
specialized to the fixed cell: the floor-derived per-block budget
m/(X ln 2) is replaced by the EXACTLY COMPUTED budget eps43 (at the
cell, the total Lambda is a number, not a bound), and the C7-ceiling
contradiction is replaced by the exact equation Sum_b k_b = q_43. That
replacement is why the corner instance is unconditional while the
parametric lemma carries the floor, anchor, and ceiling pins.

## 4. Sharpness (the m >= 2 fence)

- At m = 1 the duty is false on the upper side: the single block
  (k, l) = (q_43, p_43 - q_43) has form eps43 ln 2 > 0 (all-upper,
  one block).
- On the 3n-1 twin the mirror corner cells are the EVEN-index
  convergent cells (the lower side, by Lemma CF1's side alternation).
  The twin's realized 1-cycle sits at (K, A) = (1, 1) = (q_0, p_0)
  and its realized 5-cycle at (2, 3) = (q_2, p_2) -- both exactly at
  mirror corner cells, both SINGLE-BLOCK all-lower words (m = 1,
  blocks (1, 0) and (2, 1), signs negative by exact integer power
  comparison). A mirrored duty stated at m >= 1 would be FALSE; the
  m >= 2 statement is not refuted by the realized cycles (they have
  m = 1).
- The twin's realized 17-class cycle sits at (7, 11) -- certified NOT
  a convergent pair -- with m = 2 blocks (4, 1), (3, 3) of MIXED
  signs (-, +): consistent, since both-signs is exactly what mixed
  words look like. Nothing realized is excluded by this claim: it
  speaks only at (q_43, p_43), where no cycle is known -- and one
  that existed would satisfy, not violate, the duty.
