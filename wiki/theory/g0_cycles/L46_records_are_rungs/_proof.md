---
name: theory/g0_cycles/L46_records_are_rungs/_proof
desc: |
  Proof of L46: four continued-fraction lemmas (below-side one-sided
  approximation, below-side minimum, margin at rungs, exact block
  additivity), then T5 records-are-rungs, T6 threshold propagation,
  and T7, the conditional cycle-length floor under H(V).
tags: []
sources: []
created: 2026-07-23T16:30:00Z
updated: 2026-10-07T19:29:11Z
---

# theory/g0_cycles/L46_records_are_rungs/_proof

[[theory/g0_cycles/L46_records_are_rungs/_index|..]]

***

Everything through T6 is pure continued-fraction combinatorics for
theta := log2(3); the hypothesis H(V) enters only in T7. The pinch,
dead test, and C-T length bridge are cited from L6 (the cycle algebra
package), not re-proved here.

## Conventions

**Continued fraction.** theta is irrational with continued-fraction
terms a_0 = 1, a_1 = 1, a_2 = 1, a_3 = 2, ... and convergents
p_j/q_j, indexed with p_0/q_0 = 1/1, p_1/q_1 = 2/1, p_2/q_2 = 3/2.
The signed errors are e_j := q_j theta - p_j. Standard facts, used
freely (all elementary; Khinchin, *Continued Fractions*, sections 2-4:
[[../library/khinchin_continued_fractions/theorem_2|Theorems 1-2]],
[[../library/khinchin_continued_fractions/theorem_8|4 and 8]],
[[../library/khinchin_continued_fractions/theorem_9|9]] and
[[../library/khinchin_continued_fractions/theorem_13|13]]):
signs alternate with e_j > 0 for even j (convergent below theta) and
e_j < 0 for odd j (above); |e_j| strictly decreases; the recurrence
e_{j+1} = a_{j+1} e_j + e_{j-1} holds; and the basis matrix
((p_j, p_{j+1}), (q_j, q_{j+1})) is unimodular, so every integer pair
(m, b) has a unique integer expansion m = alpha p_j + beta p_{j+1},
b = alpha q_j + beta q_{j+1}.

**Margin.** For k >= 1: delta(k) := ceil(k theta) - k theta =
1 - {k theta}, which lies in (0, 1) since theta is irrational.
Equivalently delta(k) = n_min(k) - k theta with
n_min(k) := min{n : 2^n > 3^k}. This is the log2-unit margin; the
natural-log margin is ln(2) times it.

**The ladder.** For odd j and 0 <= t <= a_{j+2} - 1, the rung
r_t^{(j)} := q_j + t q_{j+1}, with companion numerator
n_t^{(j)} := p_j + t p_{j+1} and value
v_t^{(j)} := n_t^{(j)} - r_t^{(j)} theta = |e_j| - t e_{j+1}.
Listed in increasing k the rungs tile: level j covers [q_j, q_{j+2})
in steps of q_{j+1}, and level j + 2 starts at q_{j+2}. Consecutive
rungs r < r' with r at level j satisfy r' - r = q_{j+1} exactly --
including across the level boundary, where r = q_{j+2} - q_{j+1} and
r' = q_{j+2}.

**Floor hypothesis H(V).** Every positive integer <= V converges to 1
under the shortcut map T; hence any nontrivial positive integer
T-cycle has minimal element x_min > V. Instantiated at V = 2^68 and
V = 2^71, both attributed to Barina's published machine verifications
and consumed as named hypotheses: the 2020 report covers starts
strictly below 2^68 with descent below the start as its stopping
test, so the endpoint and the convention identification of H(2^68)
are not supplied by that source (see the claim page, "How the
conditional enters").

**Dead test (cited from L6).** A nontrivial positive integer T-cycle
with k odd steps and n total steps satisfies
2^n = 3^k prod_i (1 + 1/(3 x_i)) over its k odd elements x_i, so
n - k theta < k eps_V with eps_V := log2(1 + 1/(3 x_min)) evaluated
at any lower bound for x_min; under H(V),
eps_V <= log2(1 + 1/(3V)). Since n >= n_min(k), the count k is dead
under H(V) -- hosts no nontrivial positive integer T-cycle --
whenever delta(k) >= k log2(1 + 1/(3V)). The machine evidence uses a
certified rational upper bound eps_hi(V) >= log2(1 + 1/(3V)), so
delta(k) > k eps_hi(V) certifies deadness.

## Lemma 1 (below-side one-sided best approximation, semiconvergent-refined)

**Statement.** Let j be EVEN, 0 <= u <= a_{j+2} - 1, and
w_u := e_j - u |e_{j+1}| (> 0). If integers b >= 1, m satisfy
0 < b theta - m < w_u, then b >= q_j + (u + 1) q_{j+1}.

**Proof.** Expand (m, b) in the unimodular basis of level j:
m = alpha p_j + beta p_{j+1}, b = alpha q_j + beta q_{j+1} with
integer alpha, beta. Then, using e_{j+1} = -|e_{j+1}| (j + 1 odd),

    b theta - m = alpha e_j + beta e_{j+1} = alpha e_j - beta |e_{j+1}|.

First, alpha >= 1: if alpha <= 0, positivity of b theta - m forces
beta < 0 (if beta >= 0 the displayed value is <= 0, with equality
only at alpha = beta = 0, i.e. b = 0, excluded); but alpha <= 0 and
beta < 0 give b = alpha q_j + beta q_{j+1} < 0, contradicting
b >= 1. Next, beta >= u + 1: if beta <= u then, using alpha >= 1,
b theta - m >= e_j - u |e_{j+1}| = w_u, contradicting the upper
bound. Hence b = alpha q_j + beta q_{j+1} >= q_j + (u + 1) q_{j+1}.
QED.

Taking u = 0 recovers the classical statement that
b theta - m < e_j forces b >= q_j + q_{j+1}; the refined form is
what Lemma 2 needs.

## Lemma 2 (below-side minimum below a convergent)

**Statement.** Let j be ODD and 1 <= b < q_{j+1}. Then
{b theta} >= |e_j| + e_{j+1}, and the bound is attained at
b = q_{j+1} - q_j.

**Proof.** Apply Lemma 1 at the even level j' = j - 1 with
u = a_{j+1} - 1 (admissible: u <= a_{j'+2} - 1 = a_{j+1} - 1). By
the recurrence e_{j+1} = a_{j+1} e_j + e_{j-1} with e_j = -|e_j|
(j odd):

    w_u = e_{j-1} - (a_{j+1} - 1) |e_j| = e_{j+1} + |e_j|.

If {b theta} < w_u then Lemma 1 (with m = floor(b theta)) forces
b >= q_{j-1} + a_{j+1} q_j = q_{j+1}, contradicting b < q_{j+1}. So
{b theta} >= |e_j| + e_{j+1} for every 1 <= b < q_{j+1}.

Attainment: b = q_{j+1} - q_j is in range (1 <= b < q_{j+1} since
0 < q_j < q_{j+1}) and has
b theta - (p_{j+1} - p_j) = e_{j+1} - e_j = e_{j+1} + |e_j|, which
lies in (0, 1): positivity is clear, and for odd j >= 1 the strict
decrease of |e_.| gives |e_j| + e_{j+1} <= |e_1| + e_2 =
(2 - theta) + (2 theta - 3) = theta - 1 < 1. So
{b theta} = |e_j| + e_{j+1} there. Uniqueness of the minimizer is
not needed downstream and is not claimed beyond attainment. QED.

## Lemma 3 (margin at rungs)

**Statement.** At every rung r = q_j + t q_{j+1} (j odd,
0 <= t <= a_{j+2} - 1): n_min(r) = p_j + t p_{j+1} and
delta(r) = v_t^{(j)} = |e_j| - t e_{j+1}.

**Proof.** With n_r := p_j + t p_{j+1}:
n_r - r theta = -(e_j + t e_{j+1}) = |e_j| - t e_{j+1} = v_t. For
t <= a_{j+2} - 1 the recurrence gives
v_t >= v_{a_{j+2}-1} = |e_{j+2}| + e_{j+1} > 0, and
v_t <= |e_j| <= |e_1| = 2 - theta < 1. So n_r - r theta lies in
(0, 1), which forces n_r = ceil(r theta), i.e. n_min(r) = n_r and
delta(r) = v_t. QED.

## Lemma 4 (exact block additivity)

**Statement.** Let r < r' be consecutive ladder rungs, r at level j
(so r' - r = q_{j+1}), and 0 < b < q_{j+1}. Then
delta(r + b) = delta(r) + delta(b); in integer form,
n_min(r + b) = n_min(r) + n_min(b).

**Proof.** Write {r theta} = 1 - delta(r) and
{b theta} = 1 - delta(b). By Lemma 3, delta(r) = v_t <= |e_j|; by
Lemma 2, {b theta} >= |e_j| + e_{j+1} > |e_j| >= delta(r). Hence

    {r theta} + {b theta} = 2 - delta(r) - delta(b) >= 1 + ({b theta} - delta(r)) > 1,

so the fractional parts wrap:
{(r + b) theta} = {r theta} + {b theta} - 1 =
1 - (delta(r) + delta(b)), and delta(r) + delta(b) lies in (0, 1).
Therefore delta(r + b) = 1 - {(r + b) theta} =
delta(r) + delta(b), with integer witness
n_min(r + b) = n_min(r) + n_min(b). QED.

**Remark (the exception set is empty).** Additivity of delta under
k = a + b holds exactly when the fractional-part sum
{a theta} + {b theta} wraps past 1; the additivity-breaking case is
the NO-WRAP case. Lemma 2 shows the no-wrap case is empty for block
decompositions: every b below the block width q_{j+1} has {b theta}
too large to avoid the wrap against a rung. So additivity is
unconditional in exactly the decompositions the induction of T6
uses, and no inequality is lost anywhere -- a threshold linear in k
is absorbed exactly.

## T5 (records are rungs)

**Statement.** The record set of delta -- the k such that
delta(k) < delta(k') for all 1 <= k' < k -- is exactly the ladder,
and the record values are the v_t^{(j)}, strictly decreasing along
the ladder.

**Proof.** Strict descent along the ladder: within level j,
v_{t+1} = v_t - e_{j+1} < v_t; across the boundary, the last level-j
value is v_{a_{j+2}-1} = |e_{j+2}| + e_{j+1}, and the first
level-(j+2) value is |e_{j+2}|, smaller. Non-rungs are never
records: a non-rung k lies in a unique block [r, r') and has, by
Lemma 4, delta(k) = delta(r) + delta(k - r) > delta(r) with r < k.
Rungs are always records: by induction along the ladder, every
k' < r_t is either an earlier rung (value > v_t by strict descent)
or a non-rung dominated by ITS block rung's value, again > v_t. QED.

## T6 (threshold propagation)

**Statement.** Fix any rational eps > 0 and set
g(k) := delta(k) - k eps. Let R be a ladder rung. If g(r) > 0 for
every ladder rung r < R, then g(k) > 0 for EVERY integer
1 <= k < R.

**Proof.** Strong induction on k. k = 1 is the first rung (q_1 = 1),
covered by hypothesis. For 1 < k < R not a rung, let [r, r') be k's
block (r the largest rung <= k; then k - r < q_{j+1} with j the
level of r). By Lemma 4 and linearity of k eps:
g(k) = g(r) + g(k - r). Here g(r) > 0 by hypothesis (r <= k < R),
and g(k - r) > 0 by strong induction (1 <= k - r < k). QED.

T6 assumes nothing about non-rung margins computationally: the
finitely many rung checks plus Lemma 4 carry every k by proof, not
by extrapolation.

## T7 (certified cycle-length lower bound under H(V))

**Statement.** Let V in {2^68, 2^71} and let eps_hi(V) be a
certified rational upper bound for log2(1 + 1/(3V)). Let
R* := 72,057,431,991 -- the ladder rung q_21 + q_22, the first rung
whose certified margin does NOT clear its threshold, the same rung
for both floors. Then:

1. [computation, exact rational arithmetic] For every ladder rung
   r < R*: delta(r) > r eps_hi(V); concretely 43 rungs, certified
   for both floors (re-run `evidence/main.py`).
2. [T6] Hence delta(k) > k eps_hi(V) for every 1 <= k < R*.
3. [dead test, cited from L6] Hence, under H(V): no nontrivial
   positive integer T-cycle has odd-step count k < R*.
4. [sizes] Consequently any nontrivial positive integer T-cycle has
   k >= R*, total T-steps n >= n_min(R*) = 114,208,327,604, and
   charter-map length n + k >= 186,265,759,595.

**Proof.** (1) is the finite certified computation: each rung's
margin delta(r) = n_min(r) - r theta is enclosed in the exact
rational interval [n_r - r theta_hi, n_r - r theta_lo] from a
certified enclosure of theta (width 2^-700 in the evidence here),
and the comparison margin_lo > r eps_hi is exact rational
arithmetic. (2) is T6 with eps = eps_hi(V) and R = R*. (3): if a
cycle had k < R*, the dead test would need
delta(k) < k log2(1 + 1/(3 x_min)) <= k eps_hi(V) under H(V),
contradicting (2). (4): k >= R* forces
n >= n_min(k) >= n_min(R*) (n_min is nondecreasing), and the
charter-map length is n + k by the C-T bridge cited from L6. QED.

## What would falsify the computation

An arithmetic error in the certified theta enclosure (guarded by the
tools-layer enclosure contract plus exact 2^p-vs-3^q power
cross-checks of the convergent sides), a direction error in the
eps_hi bound (both directions are enclosed and sanity-checked), or a
ladder enumeration gap (Lemma 3's integer identity
n_min(r) = p_j + t p_{j+1} is checked at every enumerated rung; the
block-additivity identity is exhaustively verified on an initial
segment as a pure integer identity, independent of the enclosure).
