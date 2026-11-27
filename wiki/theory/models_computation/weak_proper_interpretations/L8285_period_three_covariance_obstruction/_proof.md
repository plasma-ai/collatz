---
name: theory/models_computation/weak_proper_interpretations/L8285_period_three_covariance_obstruction/_proof
desc: "A universal feature map and a positive exact covariance witness force zero odd drift."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# theory/models_computation/weak_proper_interpretations/L8285_period_three_covariance_obstruction/_proof

Write C(n)=n/2 for even n and (3n+1)/2 for odd n, and L(n)=floor(log2 n).
Consider actual leading initialization z(1)=s, and

    z(2m)=F z(m)+c,   z(2m+1)=z(m)+v,
    W(n)=L(n)+||z(n)||^2.

Suppose W(n)>=W(C(n)) for every n>=2. The norm is Euclidean; a fixed
positive definite quadratic form reduces to this by a real similarity.

## Period-three features and the covariance identity

For q=3 define the actual feature vector, with indices starting at zero,

    phi=(1,Z,f,p0,p1,p2,t,C0,C1,C2).

Here f=1 if Z=0, and otherwise f=0 and p_r=1 exactly when Z=r mod 3.
t counts trailing ones after the leading digit; C_r counts other ones
after that digit with a positive number of following zeros congruent to r.
This is a finite affine state: appending 1 increments t; appending 0
increments Z, moves f into phase 1, cycles the phase and C coordinates,
and moves t into C1 before resetting it. Its actual initial vector is
(1,0,1,0,0,0,0,0,0,0). Also L=Z+t+C0+C1+C2.

If F^4=F, the exact expansion

    z(n)=F^Z s+sum_(j=0)^(Z-1)F^j c
         +sum_(ones after the leading digit)F^(zeros to the right)v

gives a fixed linear map B with z(n)=B phi(n).
For clarity let S=F+F^2+F^3 and let r*=3 for r=0 and
r*=r otherwise. The columns are

    B_0=0, B_Z=S c/3, B_f=s, B_t=v,
    B_(p_r)=F^(r*)s+c+sum_(j=1)^(r*-1)F^j c-(r*/3)S c,
    B_(C_r)=F^(r*)v.

This follows by grouping sum_(j=0)^(Z-1)F^j c into full three-period
blocks and one residual block. It is valid also at Z=0. Consequently
||z(n)||^2=phi(n)^T H phi(n) with H=B^T B positive semidefinite and
H_tt=||v||^2.

The exact retained file `evidence/assets/phase3_certificate.json` lists 34 literal Collatz
edges (n_i,m_i) and positive rational weights lambda_i. Its solver-free
checker verifies, by rational arithmetic,

    sum_i lambda_i (phi(m_i)-phi(n_i))=0,
    sum_i lambda_i [phi(m_i)phi(m_i)^T-phi(n_i)phi(n_i)^T]=e_t e_t^T.

All source integers are between 3 and 8191 and all targets are their
actual shortcut successors. The first identity also makes the weighted
length difference zero. Summing the assumed weak inequalities gives

    0 <= sum_i lambda_i [W(n_i)-W(m_i)] = -H_tt = -||v||^2.

Hence v=0. [[theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/_index|The bounded odd-power argument]] then contradicts
global weakness. This proves the quadratic-format exclusion for every
F^4=F, in any dimension. Unlike the period-four transfer argument, it does not exclude arbitrary
nonquadratic readouts of the period-three feature state.

The evidence entry point is independent of the numerical search and
replays all weights, entries of the second-moment matrix, native edges,
and length balance. It also checks the universal feature-to-state formula
in Q[X]/(X^4-X) on 4,096 actual numerals. The all-n formula has the explicit
grouping proof above; the finite replay is its author interface check.
There is no independent review or tier promotion.
