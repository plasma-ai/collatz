---
name: theory/g1_tower/L764_balanced_literal_orbit
desc: |
  A finite rational run orbit has proper polynomial lifts with one
  shared denominator, balanced coefficients and five-valued carries.
tags: []
sources: []
id: L764
statement: |
  Let d>=6, a and M>=1 be integers, D=3^d, x=2^a,
  D/8<x<D/4, N=D-2^d,
  q=x/D and R=Dz-x. Let B be a positive odd integer prime to 3,
  let A_0,...,A_M be integers prime to 3, and let b_0,...,b_(M-1)
  belong to {0,1}. Suppose x 2^b_j A_(j+1)=D A_j+B N for
  0<=j<M. If h>=2 and D max(B,|A_0|,...,|A_M|)<=D^h,
  there are integer polynomials Q,P_0,...,P_M of coefficient
  height at most (D-1)/2, with deg Q=h, deg P_j=h-1,
  Q(0) odd and all their leading coefficients prime to 3,
  such that D^h Q(q)=B N and D^h P_j(q)=-D A_j.
  In particular -(N/D)P_j(q)/Q(q)=A_j/B. There are unique
  integer polynomials C_j of degree at most h-1 and coefficient
  height at most 2 satisfying
  P_j-Q-2^b_j z P_(j+1)=R C_j.
  If t is the leading coefficient of Q, then the coefficient
  of z^(h-1) in C_j is zero when b_j=0 or t is even, and is
  -sgn(t) otherwise. With c_0=1, c_(j+1)=2^b_j c_j and
  H_M=sum_(j<M)c_j z^j, the exact identity is
  QH_M-P_0=-R sum_(j<M)c_j z^j C_j-c_M z^M P_M.
  Writing H_0=max(|A_0|,B), one may choose
  h<=2+[log_2(3H_0)+3M]/log_2 D.
  Write K_M=sum_(j<M)c_j z^j C_j. If 0<=r<=M-2 and
  2r+3>M, put n=r+1, m=M-r-2, H=D 2^(M+2) and
  J=ceil((2nH+1)^(m/(n-m))). There are integer polynomials
  V!=0 and W, with deg V<=r, deg W<=r+1,
  ||V||<=J and ||W||<=nHJ, such that R V K_M-W is
  divisible by z^M. Then (P_0 V-W,Q V) is a nonzero
  order-M row for H_M, of degree at most h+r, and
  B N(P_0 V-W)(q)+A_0 D(Q V)(q)=-B N W(q).
  In particular it has literal nonvanishing exactly when
  W(q)!=0. For any integer carry polynomial K_M, however,
  W(q)!=0 forces, with e=deg W,
  ||W||>=(1-q)x^M/D^e. Thus a smaller numerator-height
  bound forces R to divide W. No unconditional literal
  nonvanishing or order-M contact of (P_0,Q) is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-20T23:22:20Z
updated: 2026-10-20T23:22:20Z
---

# theory/g1_tower/L764_balanced_literal_orbit

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L764_balanced_literal_orbit/_proof|_proof]]: Balanced base-D division gives proper comparison models;
primitive division by Dz-x bounds every transition carry by two.

***

**Area frame.** This gives an arithmetic representation for the
remaining literal-value case in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|evaluated
residual selection]].

## Significance

An entire finite rational orbit can be represented with the
same denominator polynomial and with every transition error
equal to Dz-x times a polynomial over {-2,-1,0,1,2}. Under the
supplied logarithmic-window height hypothesis, the degrees are
eventually below M/8. Thus large rational numerators need not
be carried as large coefficients in the comparison models.

Constrained carry rows return to the original series, but
their nonzero numerator has an explicit height lower bound.
At the proposed degree this rules out the cheap constrained
return. The small carry representation itself remains
available for a construction using additional structure.

## How to verify

Read [_proof.md](_proof.md) and run the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/evidence/_index|exact
controls]]. The proof establishes the general construction;
the controls test balanced division, finite integer orbits,
the carry alphabet and the distinction from formal contact.

## Current standing

Proved, tier 0: an author-recorded result by Plasma AI.
No independent verification is asserted.

## Roadmap

The construction is complete. Its use in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/_index|literal
selection]] still requires a quantitative argument using the
carries or a separate non-equality certificate.
