---
name: theory/g2_divergence/L777_uniform_weighted_order_height
title: Uniform weighted order and height with an exact escape criterion
desc: |
  L777: every binary cumulative-weight source has short integral order
  pairs within the 222/322 forcing budget. Aperiodicity gives escaping
  integer pairs at unbounded levels without a height bound. The
  joint short-escape hypothesis remains explicit and unproved.
tags: []
sources: []
id: L777
statement: |
  Let eta be any binary sequence, S_j=sum_{i<j}eta_i, b_j=(2/3)^{S_j},
  F(X)=sum_{j>=0}b_j X^j, and x=512/729. For r>=1 put d=2r,
  n=2r+1, w_r=max_{d+1<=j<=3r}(S_j-S_{j-d}),
  H_r=n*3^{w_r}, Delta_r=3^{S_d}, and
  B_r=n^2(n+1)3^{w_r+S_d}<=n^2(n+1)3^{4r}.
  The integer matrix M_r[j,k]=2^{S_{j-k}-S_{j-d}}3^{S_j-S_{j-k}},
  d+1<=j<=3r and 0<=k<=d, has a nonzero integer kernel vector q
  with sup norm at most H_r. Let Q=sum q_k X^k and let P be the
  degree-d truncation of QF. Then Qhat=Delta_r Q and Phat=Delta_r P
  are integer polynomials of degree at most d, Qhat F-Phat has order
  at least 3r+1, and ||Qhat||_1+||Phat||_1<=B_r.
  If a positive integer z realizes the 222/322 depth substitution of
  eta, with one even shortcut step after each depth and anchor z=y+1,
  then F(x)=(217-128z)/217 in Q_2, and eta cannot be eventually
  periodic. Put A=217-128z. Every integer
  pair (Qhat,Phat) of degree at most d and order at least 3r+1
  has the integral form I=A*729^d Qhat(x)-217*729^d Phat(x),
  whose valuation, if nonzero, is at least 27r+9+S_{r+1} and whose
  absolute value is at most (|A|+217)729^d
  (||Qhat||_1+||Phat||_1). Consequently every such pair of norm sum
  at most B_r has I=0 for all sufficiently large r depending on z.
  If eta is not eventually periodic, then for each fixed positive
  integer z there are unbounded r and integer order pairs of these
  degrees with I!=0, without a sufficient height bound. More precisely,
  unbounded s admit two integral pairs of degree at most s and order
  at least 2s whose determinant is c_s X^{2s}, with c_s a nonzero
  integer. They can be constructed with each norm sum at most
  (s+1)(s+2)s!3^{s S_{2s-1}+S_s}, which is not a claimed linear
  exponential bound. For s>=5 these pairs lie in the stated degree
  and order space at r=ceil(s/2). Thus a sufficient
  condition excluding a positive realizer z is that unbounded r admit
  a pair with both norm sum at most B_r and I!=0; it also suffices
  that such budgeted pairs span the full rational order-pair space
  at unbounded levels where I is a nonzero functional. Neither joint
  hypothesis is asserted for arbitrary eta. A source-only sufficient
  condition is a budgeted pair at unbounded r with
  |Qhat(x)|>||Qhat||_1 x^{3r}.
status: proved
tier: 0
depends_on: []
created: 2026-10-20T22:02:05Z
updated: 2026-10-20T22:02:05Z
---

# Uniform weighted order and height with an exact escape criterion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L777_uniform_weighted_order_height/_proof|_proof]]: Integral row normalization and pigeonholing give the short pair.
Literal macro telescoping gives its forcing consumer. An elementary
Hankel defect identity gives arbitrary-height escape at unbounded
levels, keeping the missing joint height condition explicit.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The
[_proof.md](_proof.md) proves the uniform existence bound, integer
forcing statement, unbounded arbitrary-height escape, and the
conditional consumers. It does not prove a uniform short escape.
There is no independent examination or Lean warrant.

The uniform pair is obtained from an explicitly integral matrix by
pigeonholing. Its height includes the denominator of the truncated
numerator. The arbitrary-height escape argument uses an elementary
Hankel determinant identity, with its proof included. No lattice
lift is inferred from modular rank, and no external theorem is a
premise.

The two existence statements concern potentially different vectors.
They cannot be combined merely because they hold at the same level.
This distinction is the remaining link in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/_index|editable
weighted-selection sketch]]. The construction does not invoke the
original SM consumer, whose prime, jump, and collision hypotheses
are unchanged. Full P5 and L528 remain open.

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/evidence/_index|exact
weighted-order evidence]]. It checks normalized rows on all stated
small prefixes, literal positive finite realizers, the rational
functional and Hankel identity, and a retained failed-positivity
witness. Counting and infinite recurrence arguments are proved in
the text, not inferred from finite coverage.

## Roadmap

The theorem's implications are complete at author standing. Select
an escaping vector within the proved height budget under the actual
positive-realizer hypotheses, or derive a source restriction that
supplies one. Arbitrary-height existence alone does not do this.
