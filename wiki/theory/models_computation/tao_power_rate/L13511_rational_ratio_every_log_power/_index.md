---
name: theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power
desc: |
  A chain of positive integers with q x' = m x + d, bounded d and a fixed
  number of non-zero d is at most (1 + eta) log_q of its start long, up
  to a constant. Two consequences for a rational non-integer base p/q:
  the number of j with x (q/p)^j at distance at least eps from the
  integers outgrows every multiple of ln ln x, and the measure of a
  random series with integer digits in that base has Fourier decay
  faster than every power of the logarithm. The constants are not
  effective. Proved from one published theorem on sums of S-units.
tags: []
sources: []
id: L13511
statement: |
  q >= 2 is an integer, P is a finite non-empty set of integers, each
  greater than q and coprime to q, and D >= 1 is real. A chain is a
  sequence of positive integers x_0, ..., x_L, L >= 0, with
  q x_(i+1) = m_i x_i + d_i, m_i in P and |d_i| <= D for 0 <= i < L; the
  integers d_i are its defects. ||u|| is the distance from a real u to
  the nearest integer. Each constant below exists and is not effective.
  (a) For every real R >= 0 and eta > 0 there is C = C(q, P, D, R, eta)
  such that every chain with at most R non-zero defects has
  L <= (1 + eta) log_q(x_0 + 2) + C.
  (b) Let b = max P, K = max(2, D/(b - q)), eta > 0 and
  rho = 1 + (1 + eta) ln(b/q) / ln q. For every integer R >= 1 and real
  H_0 >= 1 there is C = C(q, P, D, eta, R, H_0) such that every chain
  with x_0 <= H_0 and k non-zero defects has
  ln ln(x_L + K) <= (ln rho / R) k + C.
  (c) Let p > q >= 2 be coprime integers, beta = p/q and
  0 < eps <= 1/(2 (p + q)). For every A > 0 there is C = C(p, q, eps, A)
  such that for every real x >= 3 the number of integers j >= 0 with
  x beta^(-j) >= 1 and ||x beta^(-j)|| >= eps is at least
  A ln ln x - C.
  (d) Let p > q >= 2 be coprime integers and beta = p/q, let
  X_0, X_1, ... be independent integer random variables with one common
  law, finitely supported and not a point mass, and let nu be the law
  of sum_(j >= 0) X_j beta^(-j). For every A > 0 there is C_A, depending
  on beta and the law, such that the Fourier transform of nu is at most
  C_A (ln |xi|)^(-A) in absolute value at every real xi with |xi| >= 3.
status: proved
tier: 0
depends_on: []
created: 2026-11-30T21:27:00Z
updated: 2026-12-04T02:20:51Z
---

# theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_proof|_proof]]: Proof that a chain of positive integers with ratio p/q and a fixed
number of defects is hardly longer than log_q of its start, and of
its two consequences for a rational non-integer base: a count of
phases far from the integers that outgrows every multiple of
ln ln x, and Fourier decay faster than every power of the logarithm.
The input, the lemma, its iteration, the count, the transform, where
the hypotheses are needed, what the proof does not give, and what is
in print.

[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/evidence/_index|evidence/]]: Checks for the chain lemma and its two consequences: the algebra of
the lemma on every chain with few defects from a range of starts, the
chain of nearest integers on rational points, the least count of far
phases on a full range of integers, the digit laws, and controls. No
computation can test the constants.

***

## Statement

**The setting.** `q >= 2` is an integer, `P` is a finite non-empty set
of integers, each greater than q and coprime to q, and `D >= 1` is
real. A **chain** is a sequence of positive integers `x_0, ..., x_L`
with

    q x_(i+1) = m_i x_i + d_i,   m_i in P,   |d_i| <= D   (0 <= i < L).

The integers `d_i` are its **defects**. `||u||` is the distance from a
real number u to the nearest integer.

**Claim.** Each constant below exists and is not effective.

- **(a), the chain lemma.** For every real `R >= 0` and `eta > 0` there
  is `C = C(q, P, D, R, eta)` such that every chain with at most R
  non-zero defects has `L <= (1 + eta) log_q(x_0 + 2) + C`.
- **(b), the iterated form.** Let `b = max P`, `K = max(2, D/(b - q))`,
  `eta > 0` and `rho = 1 + (1 + eta) ln(b/q) / ln q`. For every integer
  `R >= 1` and real `H_0 >= 1` there is `C = C(q, P, D, eta, R, H_0)`
  such that every chain with `x_0 <= H_0` and k non-zero defects has
  `ln ln(x_L + K) <= (ln rho / R) k + C`.
- **(c), phases far from the integers.** Let `p > q >= 2` be coprime
  integers, `beta = p/q` and `0 < eps <= 1/(2 (p + q))`. For every
  `A > 0` there is `C = C(p, q, eps, A)` such that for every real
  `x >= 3` the number of integers `j >= 0` with `x beta^(-j) >= 1` and
  `||x beta^(-j)|| >= eps` is at least `A ln ln x - C`.
- **(d), Fourier decay.** Let `p > q >= 2` be coprime integers and
  `beta = p/q`. Let `X_0, X_1, ...` be independent integer random
  variables with one common law, finitely supported and not a point
  mass, and let `nu` be the law of `sum_(j >= 0) X_j beta^(-j)`. For
  every `A > 0` there is `C_A`, depending on `beta` and the law, such
  that the Fourier transform of `nu` is at most `C_A (ln |xi|)^(-A)` in
  absolute value at every real `xi` with `|xi| >= 3`.

**Standing and dependencies.** Proved, tier 0 (author-recorded). No
independent review is filed, and no Lean declaration covers the claim.
No claim of the corpus is used. The proof rests on one published
theorem,
[[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse (1984), Corollary 1, on integer tuples with vanishing sum and no vanishing subsum]],
whose statement was read on the printed page and whose proof is taken
as published. Everything else is elementary.

**On record.** Two readings of the whole argument, both made on
2026-11-30 and both accepting the four clauses.

- An adversarial reading by gpt-6.2-astra, the model that wrote the
  proof, in a fresh session.
- An independent reading by another model, Claude Fable 5.2, which
  reached its verdict before it read the first.

Each reader wrote its own programs. The first reading lists clause (a)
for one ratio; the second found that the proof proves it for a finite
set of numerators, which is the form stated here. Clause (b) is a step
of the proof that both passed. Neither reading is a filed review, so
they give no tier, and neither checked the proof of the published
theorem.

**What it says.** A free step `x -> m x / q` needs q to divide x, so a
run of free steps is at most `log_q x` long. Clause (a) says that a
fixed number of corrections, each by a bounded amount, buys almost
nothing more: the length stays below `(1 + eta) log_q x`. The reason is
that a long chain with few defects writes zero as a sum of few
integers, two of them huge and nearly composed of the primes of q and
of the numerators, and the published theorem bounds how nearly.

Clause (b) cuts a chain with many defects into pieces with R defects
each. Each piece multiplies `ln x` by at most `rho`, and `rho` does not
depend on R. So k defects raise `ln ln x` by at most `(ln rho / R) k`,
for every R: a chain needs more than any fixed multiple of `ln ln x`
defects to reach x.

Clause (c) reads this on the numbers `x beta^(-j)`. Their nearest
integers form a chain, and a defect can be non-zero only next to a
phase that is far from the integers. Clause (d) follows, because each
such phase costs the Fourier transform a fixed factor.

**Relation to the corpus.**

- [[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512 applies clause (b) to the game of L13506, with the numerators 9, 27 and 81 over 8, and obtains a floor on even steps that is uniform in the seed]].
  That is the use of several numerators.
- [[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/_index|L1151 is the same use of the Subspace theorem at a fixed number of events, for the Syracuse offsets]],
  and
  [[theory/models_computation/tao_power_rate/L1152_sparse_crossing_budget/_index|L1152 is the open statement of that line with a number of events linear in the depth]].
  The counterpart here would be a constant in clause (a) that grows at
  most linearly in R. It would turn clause (d) into power decay. It is
  not proved, and no implication between it and L1152 is known.
- [[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_index|L1457 shows that the published theorem cannot hold with a constant uniform in the number of terms]].
  Clause (a) does not need that: section 6 of the proof page.
- [[theory/models_computation/L9906_bounded_switch_source_height/_index|L9906 applies the same published corollary to the recurrence 128 t' = 243 t - d with d in {8, 9} and a bounded number of changes of d]].
  There the defect is never zero, and the sum has few terms because the
  defect is constant on long stretches. Here it has few terms because
  the defect is zero on all but R steps. Neither statement contains the
  other.

**What is in print.** For a rational non-integer base, decay like one
power of the logarithm is classical, and a count of far phases with one
constant is in print. A survey of 2023 poses the characterisation of
the bases with decay faster than every power of the logarithm as an
open problem. Neither reading found clause (c) or clause (d) in print;
a search cannot prove absence. Section 8 of the
[proof page](_proof.md) names the sources. *Reported, not checked
here:* the reading of the literature also looked for examples of slow
decay and found none in print at a rational non-integer base with
integer digits; those it lists have contraction ratios that are
reciprocals of integers, in one case with an irrational digit, or a
Salem base. For one run of phases it names Schleischitz
(2017), Theorem 2.7: if `t beta^n, ..., t beta^(n+l)` are all within
`1/(p + q)` of the integers, then `l <= n ln(beta)/ln q + O(1)`. The
library holds no card for these papers.

**What must not be concluded.**

- **No effective constant,** and no constant uniform in the base, in
  the digit law, or in A.
- **No power decay,** and no rate beyond "every power of the
  logarithm".
- **Nothing for an integer base.** Clauses (c) and (d) are false there:
  section 6 of the proof page.
- **Nothing for a Pisot or a Salem base, or for a measure with more
  than one contraction ratio.** In particular clause (d) does not cover
  the transform of
  [[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506 (d)]],
  which has three ratios.
- **Not a solution of the survey's problem.** Clause (d) gives its
  rational instances. The problem asks for a characterisation over
  algebraic numbers.
- **Not new for certain.** The statement is "not found in print".

**How to verify.** Read the [proof page](_proof.md): section 1 for the
published theorem and the form used, section 2 for clause (a), section
3 for (b), sections 4 and 5 for (c) and (d). Then rerun the evidence
from the repository root:

    uv run --no-sync python \
        wiki/theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/evidence/main.py

The run takes under a minute. It checks every identity and
divisibility of section 2 on every chain with few defects from a range
of starts, the chain of section 4 on rational points, and the digit
laws of section 5. The [evidence page](evidence/_index.md) says what
the checks can and cannot show.

## Roadmap

No mathematical gap is known in the proof as written. The claim stands
at tier 0 until an independent review of the proof page is filed. The
first things such a review should test are the passage from the printed
corollary to inequality (1.1) and the treatment of vanishing subsums in
section 2. What stays open:

- an effective constant in clause (a);
  [[theory/g2_divergence/L13543_signed_two_order_walk_floor/_index|at the ratio 3/2, for corrections of absolute value at most 2 and integer starts, L13543 gives an effective count of order (ln ln m)^2 by another method]];
- a constant in clause (a) that is linear in R, which would give power
  decay in clause (d).
  [[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516 states that strengthening at the ratio 3/2 as a hypothesis, (T), with its equivalent forms and what it would give for orbits]].
