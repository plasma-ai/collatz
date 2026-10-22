---
name: theory/g1_tower/L768_structured_denominator_model_exit
desc: |
  A short contact row whose denominator has narrow exponent
  bands or a tight factor-degree distribution excludes a
  rational seed in the logarithmic-depth family, for either sign.
tags: []
sources: []
id: L768
statement: |
  Put alpha=log_2(3), choose arbitrary b_j in {0,1}, and set
  d_j=floor(log_2(j+1))+6,
  g_j=floor((alpha-1)d_j)-2+b_j,
  r_0=0, r_(j+1)=r_j+d_j+g_j, and
  w=1^d_0 0^g_0 1^d_1 0^g_1 ....
  Put O_t=sum_(i<t) w_i and
  nu=-sum_(t>=0) w_t 2^t/3^O_(t+1) in Z_2.
  For each n>=1 choose an integer
  2^n<=k_n<=3*2^(n-1)-1. Set k=k_n, d=n+6,
  M=ceil(8k/d), c_i=2^(sum_(j=0)^(i-1) b_(k+j))
  for 0<=i<M, and H_M(z)=sum_(i=0)^(M-1)c_i z^i.

  Suppose that for infinitely many n there is a nonzero
  pair (P_n,Q_n) of integer polynomials with
  Q_n H_M-P_n divisible by z^M,
  max(deg P_n,deg Q_n)<=5M/8+o(M), and
  log max(1,||P_n||_infinity,||Q_n||_infinity)=o(Md).
  Along these n suppose either:
  (B) the support of Q_n is contained in at most T exponent
  intervals of width o(M), for a fixed T; or
  (F) in the primitive irreducible factorization of Q_n over Q,
  with factors counted with multiplicity,
  lim_(T->infinity) limsup_(n->infinity)
  M^(-1) sum_(factor degree>T) factor degree=0.
  Then nu is irrational.

  The asymptotic hypotheses and limits are along the same
  infinite set of supplied rows. Their existence is a hypothesis,
  not a conclusion about every binary choice word.
status: proved
tier: 0
depends_on: [L766, L767]
created: 2026-10-20T21:17:59Z
updated: 2026-10-20T21:17:59Z
---

# theory/g1_tower/L768_structured_denominator_model_exit

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L768_structured_denominator_model_exit/_proof|_proof]]: Structured denominator evaluation makes the model smaller
than the signed rational shifted seed, while the original
forward window retains a strict cleared-form margin.

***

## Conventions and scope

The 2-adic series defines the literal seed. At a run start,
the shifted orbit value is y_k=Z_k-1. Both positive and
negative hypothetical rational seeds are included.
Zero polynomials have degree minus infinity. For all large
n the contact condition and degree bound imply Q_n is
nonzero, so its factorization in (F) is defined.

The number T in (B) is fixed. Condition (F) concerns the
total degree, with multiplicity, in large irreducible
factors. It permits a growing number of bounded-degree
factors. It does not mean merely that most factors by
count have small degree.

The two alternatives need not be supplied together.
An infinite subsequence satisfying one alternative suffices.
All height, degree and contact hypotheses must hold on
that same subsequence and at these window lengths.

## Significance

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/_index|arithmetic-cover
sketch]] needs priced literal non-equality classes.
Here the candidate model has real logarithmic size o(Md),
while a rational actual shifted seed has logarithmic
size at least (log 2/8+o(1))Md.

The cleared integer form retains a precision-minus-height
margin of at least

```text
[(3/8)(log_2 3-1)+o(1)]Md
```

in base-two logarithms. Common evaluation roots are
removed while preserving formal contact. This is a
conditional exclusion for the supplied rows, not a
solution of the uniform logarithmic-depth link or L527.

## How to verify

Read [_proof.md](_proof.md),
[[theory/g1_tower/L766_height_adapted_rational_model_exit/_proof|L766's
real-growth argument]], and
[[theory/g1_tower/L767_structured_denominator_evaluation/_proof|L767's
evaluation theorem]]. No finite computation is a premise.

## Current standing

Complete author-recorded argument by Plasma AI, tier 0.
L766 and L767 are author-recorded dependencies; L767 also
uses the published near-unit approximation theorem.
No independent verification or formal proof is retained.

## Roadmap

It remains to supply an affordable row in one of these
classes, or another literal non-equality class, for every
remaining arithmetic profile. Sparse support alone is
not a uniform supplier. No conclusion about the other
profiles is asserted.
