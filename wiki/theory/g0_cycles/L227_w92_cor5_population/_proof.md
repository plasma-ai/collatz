---
name: theory/g0_cycles/L227_w92_cor5_population/_proof
desc: |
  Proof of L227 (Theorem 4'): the block ledger (Lemma 1), the pinning
  lemma (Lemma 3), and the completeness argument -- unimodular
  convergent basis, certified Cramer bounds, exhaustive box scan --
  yielding exactly nine integers in the m = 92 Cor-5 wedge slice.
tags: []
sources: []
created: 2026-07-23T16:50:00Z
updated: 2026-10-07T22:39:10Z
---

# theory/g0_cycles/L227_w92_cor5_population/_proof

***

## Setting

The shortcut map is C(n) = n/2 for n even, (3n+1)/2 for n odd. A
nontrivial m-cycle of C has local minima n_1, ..., n_m (cyclically
ordered), with k_i >= 1 odd steps directly after n_i followed by
l_i >= 1 even steps; K = Sum k_i, L = Sum l_i, A := K + L. Write
delta = log2(3), Lambda = A ln2 - K ln3, and eps(K) = ceil(K delta) -
K delta in (0, 1) (K delta is irrational, so never an integer). The
q_j, p_j are the continued-fraction convergents of delta
(delta = [1; 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, ...]); the
constants of record are

    q' := q_43 = 205632218873398596256
    p' := p_43 = 325919355854421968365
    q_42 = 127940101513462006853
    p_42 = 202780263237295321099
    X0 = 2^71 - 1 = 2361183241434822606847
    theta_cor5 = 92/(X0 ln2) = 5.62124707e-20
    K_ceil(92) = 1.4784 * 92 * delta^92 in [3.43025970e20, 3.43025971e20]

Stated hypotheses (the conditionality ledger): **C2** -- every element
of a nontrivial cycle exceeds X0 (computational provenance); **C7** --
any 92-cycle has K < K_ceil(92) (the SdW printed ceiling band,
provenance-flagged); **C8** -- any 92-cycle at floor X0 has K >= q'
(the 21'-certified Hercher ladder stall; claim L119). Everything else
below is unconditional.

## Lemma 1 (block ledger)

For any nontrivial cycle of C with local minima n_i and climb lengths
k_i:

    Lambda = (K + L) ln2 - K ln3 = Sum_{i=1}^m lambda_i,
    lambda_i = ln(1 + (1 - (2/3)^{k_i}) / n_i) > 0.

*Proof.* For odd x, 3 + 1/x = 2 C(x)/x. Multiplying over the cycle's
K odd steps and telescoping against the L even steps (each of which
contributes a factor 2 exactly) gives the product identity
2^{K+L} = prod_{odd x} (3 + 1/x), equivalently

    Lambda = Sum_{odd x} ln(1 + 1/(3x))        (the F1 identity),

the sum running over the K odd elements of the cycle. Within the i-th
climb the elements are n_i, C(n_i), ..., and the climb form
n_i = a_i 2^{k_i} - 1 (a_i >= 1; each odd step maps
a 2^j - 1 -> a 3 2^{j-1} - 1) telescopes the k_i climb terms of the F1
sum to the single stated lambda_i; each lambda_i is positive because
its argument exceeds 1. QED

Two consequences used throughout the package: **Lambda > 0** is a
theorem, not an input (the sign anchor C1 of earlier framings is
redundant and is consumed nowhere here); and each
lambda_i < ln(1 + 1/n_i) < 1/n_i, so under C2

    0 < Lambda < m/X0.

The mirrored twin ledger (Lemma 1' -- the 3n-1 map with climb form
n_i = a_i 2^{k_i} + 1, Lambda' = K ln3 - (K+L) ln2 =
Sum_i ln(1 + (1 - (2/3)^{k_i})/(n_i - 1 + (2/3)^{k_i}))) holds by the
same telescope and is machine-verified as an exact rational identity
on the 3n+1 trivial cycle and all three realized 3n-1 cycles (e.g. on
the 17-cycle: 1377/1312 * 1107/1088 = 2187/2048 = 3^7/2^11 exactly).
It is the twin gate's ledger leg: the machinery must reproduce, never
exclude, the realized twin cycles.

## Lemma 3 (pinning)

If an m-cycle has Lambda < ln2, then A = K + L = ceil(K delta) and
Lambda = eps(K) ln2.

*Proof.* Lambda = A ln2 - K ln3 = (A - K delta) ln2. By Lemma 1,
Lambda > 0, so A - K delta > 0; by hypothesis A - K delta < 1. The
unique integer A with 0 < A - K delta < 1 is ceil(K delta), and then
A - K delta = eps(K). QED

At m = 92 and floor X0 the hypothesis is self-derived: Lemma 1 gives
Lambda < 92/X0 = 3.9e-20 << ln2 (more generally Lambda < ln2 holds at
this floor for every m <= 1.6e21). So every 92-cycle at the verified
floor sits at an exponent pair (K, ceil(K delta)) with margin
Lambda = eps(K) ln2.

## Theorem 4' (exact Cor-5 population)

Under C2/C7/C8, the Cor-5 wedge slice

    W92 = { K integer in [q', K_ceil(92)) : eps(K) < theta_cor5 }

contains exactly nine integers. Writing each as K = m q_43 + n q_42:

| # | K | (m,n) | A = ceil(K delta) | eps(K) | Lambda_K |
|---|---|-------|-------------------|--------|----------|
| 1 | 205632218873398596256 | (1,0) | 325919355854421968365 | 1.28410754e-22 | 8.9008e-23 |
| 2 | 210272501132695522712 | (6,-8) | 333274029228169241398 | 3.90357177e-20 | 2.7057e-20 |
| 3 | 233076352079809768209 | (3,-3) | 369417277851379941798 | 1.47347022e-20 | 1.0213e-20 |
| 4 | 237716634339106694665 | (8,-11) | 376771951225127214831 | 5.36420092e-20 | 3.7182e-20 |
| 5 | 260520485286220940162 | (5,-6) | 412915199848337915231 | 2.93409937e-20 | 2.0338e-20 |
| 6 | 283324336233335185659 | (2,-1) | 449058448471548615631 | 5.03997816e-21 | 3.4934e-21 |
| 7 | 287964618492632112115 | (7,-9) | 456413121845295888664 | 4.39472851e-20 | 3.0462e-20 |
| 8 | 310768469439746357612 | (4,-4) | 492556370468506589064 | 1.96462696e-20 | 1.36178e-20 |
| 9 | 338212602646157529565 | (6,-7) | 536054292465464562497 | 3.42525611e-20 | 2.37421e-20 |

Why this slice: by C2 and Lemma 2's upper bound (the width theorem's
elementary half, x_min < m/Lambda -- re-derived self-containedly at
the minima-only level in L229's proof), any 92-cycle at the verified
floor has Lambda < 92/(X0 ln2) ln2, i.e. eps(K) < theta_cor5 by
Lemma 3's pinning; C8 gives K >= q' and C7 gives K < K_ceil(92). So
every hypothetical 92-cycle's K lies in W92.

*Completeness proof.* The pair (q_43, p_43), (q_42, p_42) is a
unimodular basis of Z^2: q_42 p_43 - p_42 q_43 = +-1, an exact
integer identity of consecutive convergents (verified exactly in the
evidence). Hence any candidate pair (K, A = ceil(K delta)) has a
unique decomposition (K, A) = m (q_43, p_43) + n (q_42, p_42) with
integer m, n. By Cramer's rule against the unit determinant,
m = +-(K p_42 - A q_42) and n = -+(K p_43 - A q_43). Substituting
A = K delta + eps(K) and writing s_j := p_j - q_j delta (so
|s_42| = eps_42 = 4.78315665e-21, s_43 = eps_43 = 1.28410754e-22,
signs alternating):

    |m| = |K s_42 - eps(K) q_42| <= K eps_42 + q_42 eps(K),
    |n| = |K s_43 - eps(K) q_43| <= K eps_43 + q_43 eps(K),

and the slice conditions eps(K) < theta_cor5, K < K_ceil(92) bound
both. Numerically (certified enclosures):

    |m| <= K_ceil eps_42 + q_42 theta_cor5 = 8.833 < 9,
    |n| <= K_ceil eps_43 + q_43 theta_cor5 = 11.60 < 12.

The safety box |m| <= 10, |n| <= 14 is scanned exhaustively with
certified interval tests (q' <= K < K_ceil, A = ceil(K delta),
0 < eps(K) < theta_cor5); exactly the nine pairs of the table pass,
with boundary count zero (every order predicate is a certified
enclosure separation; a straddle raises rather than guesses). QED

## Standing remarks

Rows 1-7 are the classical seven-candidate population at this cell;
rows 8 and 9 are the two integers that older enumerations discarded
via SdW Lemma 7's U-branch. This mint keeps them in the population --
no step of the W92* package invokes Lemma 7 directly (the printed
ceiling C7, a stated hypothesis, is proved in the source through
Lemma 7) -- and they die
downstream under the Theorem-21' width test at certified margins
32.15x and 56.06x ([[theory/g0_cycles/L228_w92_width_kill/_index|L228]]). Rows
carry only their (m, n)
decomposition in the q_43/q_42 basis; convergent-multiple
attributions of earlier drafts carry no mathematical weight and are
not part of the statement.

The twin gate for this claim is the pinning leg: for the 3n-1 map the
sign anchor mirrors (2^A < 3^K), pinning selects A = floor(K delta),
and at the twin's honest floor the mirrored threshold admits all
three realized twin cycles -- {1} at (K, A) = (1, 1), {5, 7} at
(2, 3), and the 17-cycle at (7, 11): floor(delta) = 1,
floor(2 delta) = 3, floor(7 delta) = 11, with fractional parts 0.585,
0.170, 0.0947 under thresholds 1.4427, 1.4427, 2.8854. The mirrored
machinery finds the realized cycles; it excludes nothing.
