---
name: theory/g2_divergence/L778_centered_weighted_short_span
title: Centered weighted lattices and a quantitative short-span bound
desc: |
  L778: a centered integral lift pays for both numerator clearing and an
  extra 2-adic valuation. Budgeted vectors span all but fewer than r/16
  dimensions of every weighted order kernel. Escape from the seed
  functional remains an explicit additional condition.
tags: []
sources: []
id: L778
statement: |
  Let eta be a binary sequence, S_j=sum_{i<j}eta_i, b_j=(2/3)^{S_j},
  F(X)=sum_{j>=0}b_j X^j, and x=512/729. For r>=1 put d=2r,
  n=2r+1, a=d+ceil(r/2), and J={d+1,...,d+r}. For j in J and
  0<=k<=d set h=j-a and e=S_{j-k}-S_{a-k}. Define the integer
  matrix N_r[j,k]=2^e 3^{h-e} for h>=0, and
  N_r[j,k]=2^{-h+e}3^{-e} for h<0. Its entries lie between one
  and 3^{|h|}, and sum_{j in J}|j-a|=floor(r^2/4).
  Put m=min_{0<=k<=d}(S_{a-k}-S_{d-k}). For u in ker_Z N_r
  put q_k=2^{S_a-S_{a-k}}3^{S_{a-k}-m}u_k,
  Q=sum q_k X^k, and P=trunc_d(QF). Then Q and P are integral,
  have degree at most d, QF-P has order at least 3r+1, and
  ||Q||_1+||P||_1 <= (n+1)3^{S_a-m}||u||_1, where S_a-m<=d.
  This lift identifies
  ker_Q N_r with the full rational order-pair space of these degrees
  and order. A nonzero u exists with sup norm at most
  n 3^{ceil(r/4)}. More generally, for each integer p in {1,2,3,4},
  let H_{r,p}=n^{4p}3^{pr} and let W_{r,p} be the rational span
  of the u in ker_Z N_r with sup norm at most H_{r,p}. Then
  codim_{ker_Q N_r} W_{r,p} < r/(4p), including at deficient-rank
  levels. If F_2(x)=A/217 with a fixed integer A, every lifted pair
  has I=729^d[AQ(x)-217P(x)] in Z, with v_2(I)>=27r+9+S_a
  when I is nonzero and
  |I| <= (|A|+217)(n+1)729^d 3^{S_a-m}||u||_1.
  Consequently I vanishes for all sufficiently large r on every
  vector used to define W_{r,4}. In particular it vanishes on
  W_{r,4}. A sufficient condition excluding a literal positive
  222/322 realizer z, with A=217-128z, is a nonzero restriction
  of this functional to W_{r,4} at unbounded r. For every aperiodic
  source it is nonzero on the full rational kernel at unbounded
  levels, by L777; nonvanishing on W_{r,4} is not asserted.
  There is a source-prefix sufficient test after an actual macro shift:
  if Z_t is a literal positive macro orbit and A_t=217-128Z_t,
  then 729 divides Z_t+4 for t>=1, and v_3(A_t)=6+eta_{t-1}
  for t>=2. Fix such a t and apply the centered lift to the shifted
  source eta_{t+j}. For its degree-d numerator coefficient p_d,
  I is congruent to -217*512^d*p_d modulo 729. Thus p_d not
  divisible by 729 implies I!=0. Budgeted shifted vectors with
  this property at unbounded levels would exclude the realizer;
  their existence is an additional, unproved selection hypothesis.
status: proved
tier: 0
depends_on: [L777]
created: 2026-10-21T00:03:55Z
updated: 2026-10-21T00:03:55Z
---

# Centered weighted lattices and a quantitative short-span bound

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L778_centered_weighted_short_span/_proof|_proof]]: Centering makes the sum of row-height exponents floor(r^2/4).
A diagonal integer lift clears the numerator and supplies additional
valuation. Counting fibers outside the span of all short differences
gives the codimension bound, with the escape hypothesis explicit.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The
[_proof.md](_proof.md) proves the integral lift, counting bounds and
conditional forcing statement. The short-span codimension estimate does
not select an escaping vector. No independent examination or Lean warrant
is claimed.

**Dependency role.**
[[theory/g2_divergence/L777_uniform_weighted_order_height/_index|L777 supplies
the literal positive-realizer seed identity, necessary aperiodicity, and
unbounded nonzero evaluation on the full order space]]. The centered
normalization and the counting proof below use no external theorem.

The coefficient factors in the lift are integers. The same factors also
clear the truncated numerator; a second denominator-clearing estimate is
unnecessary. Their extra valuation is retained in the consumer. The
dimension estimate counts actual integer points in fibers, rather than
inferring short integral lifts from a rational rank or a volume estimate.

For the prime-three sufficient test, the seed's divisibility comes from
the literal macro orbit. It is not asserted for an arbitrary rational
value of F. The congruence selects a possibly smaller class of escaping
forms; no converse or unbounded selection is proved.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/centered_lift/_index|centered
investigation]] explains the remaining arithmetic selection and the exact
failure of an overlapping cancellation construction. The uniform local
exclusion, full P5 and L528 remain open. Original SM is not invoked.

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/centered_lift/evidence/_index|centered
integer evidence]]. It checks the lift against direct rational convolution,
the valuation on literal finite cylinders, and the retained finite
construction tests. The counting and eventual forcing conclusions are
proved in the text, not extrapolated from those finite checks.

## Roadmap

The stated implications are complete at author standing. Prove that the
seed functional is nonzero on the budgeted span at unbounded levels under
actual positive realization, or give a different implication that excludes
the same remaining sources. A short span of codimension below r/16 can
still lie in one evaluation hyperplane.
