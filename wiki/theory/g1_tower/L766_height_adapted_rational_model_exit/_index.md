---
name: theory/g1_tower/L766_height_adapted_rational_model_exit
desc: |
  A rational seed in the logarithmic-depth family has real shifted
  size comparable to its prefix multiplier. At windows chosen from
  that size, an infinitely recurring one-direction contact space
  forces irrationality, with an explicit row-height price.
tags: []
sources: []
id: L766
statement: |
  Let alpha=log_2(3), b_j in {0,1},
  d_j=floor(log_2(j+1))+6,
  g_j=floor((alpha-1)d_j)-2+b_j,
  r_0=0, r_{j+1}=r_j+d_j+g_j, and
  w=1^{d_0}0^{g_0}1^{d_1}0^{g_1}....
  Put O_t=sum_{i<t}w_i,
  nu=-sum_{t>=0}w_t 2^t/3^{O_{t+1}} in Z_2,
  S_t=sum_{i<t}w_i 2^i/3^{O_{i+1}},
  E_j=(sum_{i<j}d_i)alpha-r_j, and
  y_j=2^{E_j}(nu+S_{r_j}).
  If nu is rational, then there are positive constants c,C
  such that c 2^{E_j}<=|y_j|<=C 2^{E_j} for all sufficiently
  large j, and H(y_j)<=C 2^{E_j}, where H(A/B)=max(|A|,B)
  for a reduced fraction with B>0.

  Choose any integers k_n with
  2^n<=k_n<=3*2^{n-1}-1 for n>=1.
  Put k=k_n, d=n+6, h=d alpha,
  M=ceil(2E_k/h), L=floor(M/2+M/sqrt(h)), and
  c_i=2^{sum_{j=0}^{i-1}b_{k+j}} for 0<=i<M.
  Put H_M(z)=sum_{i=0}^{M-1}c_i z^i and
  V_n={(P,Q) in Q[z]^2: deg P,deg Q<=L,
  QH_M-P is divisible by z^M}.
  These windows lie in the depth-d plateau for all sufficiently
  large n. If for infinitely many n every pair of rows in V_n
  has zero polynomial determinant, then nu is irrational.
  Equivalently, a rational nu permits this one-direction
  property only finitely often. In particular, if nu is rational,
  the minimum degree of a nonzero order-M polynomial row is
  between M-L and floor(M/2) for all sufficiently large n.

  The second conclusion is conditional on the stated one-direction
  property of V_n. It is not asserted for every choice sequence.
status: proved
tier: 0
depends_on: []
created: 2026-10-20T19:50:33Z
updated: 2026-10-20T19:50:33Z
---

# theory/g1_tower/L766_height_adapted_rational_model_exit

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L766_height_adapted_rational_model_exit/_proof|_proof]]: Real growth under rationality, a short integer contact row,
and a dimension count price the single-model branch. Factor
extraction preserves a strict model-size gap and a strict
cleared-form precision gap.

***

## Conventions and scope

The shifted value is literally `y_j=Z_j-1`, the orbit value at
the start of the j-th one-run. The displayed formula defines it
in Q_2 and in Q when the seed is rational. Absolute values and
heights in the statement are at the real place. The empty
prefix has `E_0=0` and `S_0=0`; zero polynomials have degree
minus infinity.
In a 2-adic formula, `2^E_j` denotes the exact rational
multiplier `3^(sum_(i<j)d_i)/2^r_j`.
The real lower-bound constant may depend on the fixed word
and the hypothetical rational seed; it is independent of j.

The polynomial determinant of rows `(P,Q)` and `(P',Q')` is
`PQ'-P'Q`. The hypothesis says that the nonzero rows of V_n
belong to one line over Q(z), not that V_n has dimension one
over Q. All rational rows of degree at most L enter V_n.
The hypothesis does not concern only the rows found by a
particular search, or the residues of an integer kernel.

## Significance

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/_index|arithmetic-cover
construction]] needs a literal non-equality exit for rational
models. This result supplies one for the stated branch with
both positive and negative rational seeds allowed.

The proof extracts coprime integer polynomials of degree
`delta<=M/2-M/sqrt(h)`, coefficient logarithm at most
`(1/4+o(1))M sqrt(h)`, and contact order K satisfying
`K-delta>=L+1`. Their evaluated model is too small to equal
the actual shifted value. The same prices then make the
nonzero cleared integer form impossible.

The window length here is `ceil(2E_k/(d log_2 3))`.
The permitted anchors include k=2^n and the middle
anchor `k=3*2^{n-1}-1`. The latter leaves `2^{n-1}`
same-depth runs available in each direction.
The result does not transfer the branch hypothesis from a
different window length. In particular, it does not cover
the two-direction branch at these windows or all profiles
in the longer-window construction. L527 remains open.

The minimum-degree consequence confines a hypothetical
rational seed to a band of width `O(M/sqrt(h))` below
the balanced degree M/2. It gives a restriction on its
contact rows, not a contradiction for that remaining band.

## How to verify

Read [_proof.md](_proof.md). The proof includes the rational
denominator identity, the real lower bound, the integer-cube
construction, the polynomial-factor height estimate and both
strict asymptotic margins. No finite computation is a premise.

The elementary normalization agrees with
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824,
Sections 1 and 6]], but is proved here. No finite-unit
approximation theorem or claim about the original seed's sign
is used.

## Current standing

Complete author-recorded argument by Plasma AI, tier 0.
No independent verification or formal proof is retained.
The conditional branch is the entire conclusion; the uniform
arithmetic cover remains unresolved.

## Roadmap

The recorded implication has no omitted case. The research
construction still needs an affordable exit on the remaining
profiles, with compatible window lengths and literal
nonvanishing. Whole-conclusion scrutiny is required before
any proposed solution of L527 is accepted.
