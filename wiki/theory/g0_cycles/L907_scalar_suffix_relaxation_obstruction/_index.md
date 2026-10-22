---
name: theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction
desc: |
  Keeping the exact prefix law, original cut coefficients and real
  restriction does not permit replacing literal suffix predecessors
  by arbitrary positive odd integers. An explicit unrealizable return
  then violates every proposed subcritical compact phase bound.
tags: []
sources: []
id: L907
statement: |
  Put kappa=ln(2)/(ln(3)+1/600000),
  alpha(p)=1+[p ln(p)+(1-p)ln(1-p)]/(p ln(3)), alpha_star=alpha(kappa).
  For integers A,K,m with 2^A>=2*3^K, K/A>=kappa and 1<=m<=sqrt(K),
  put q=3^m, N=binom(A,K), lambda=3^K/2^A, delta=1-lambda.
  If 8A lambda^(m/K)>=1 set tau=1; otherwise let tau=2^(-j) be
  the unique dyadic number with 8A lambda^(m/K)<=tau<16A lambda^(m/K).
  For m<=b<=A-K+m, set a=A-b, k=K-m, lambda_v=q/2^b,
  H_b=delta*tau/lambda_v. For a length-a, weight-k binary prefix u,
  let F_u(t)=lambda_u*t+beta_u, lambda_u=3^k/2^a,
  beta_u=S(u)/2^a, S(u)=sum_{i:u_i=1}2^i 3^(sum_{j>i}u_j).
  Define R_tau as (q/N) times the sum, over b, every such prefix u,
  integers 1<=y<=A with 3 not dividing y, and positive odd integers z,
  of (1-|F_u(y)-z|/H_b)_+ 1_{beta_hat>=0} 1_{0<x_hat<=A},
  where beta_hat=y-lambda_v*z and
  x_hat=(lambda_v*beta_u+beta_hat)/delta.
  This finite sum majorizes L906's actual compact phase G_tau but drops
  the requirement that beta_hat be the carry of a literal suffix.
  Set a0=1000000, k0=630929, p0=k0/a0. For every integer t>=64,
  b=a0*t, m=k0*t, A=b^2, K=b*m are in the stated domain, and
  R_tau >= 3/(16A) q^alpha(p0).
  Consequently no C>=1,d>=0,0<=epsilon<alpha_star can satisfy
  R_tau<=C A^d q^epsilon throughout that domain. No corresponding
  counterexample to the actual compact phase bound is asserted.
status: proved
tier: 0
depends_on: [L906]
created: 2026-10-21T09:40:05Z
updated: 2026-10-21T09:40:05Z
---

# theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction/_proof|_proof]]: A fixed rational density and a fake return from one to one retain
the original prefix mass and real cut, giving an explicit exponential
lower bound incompatible with a subcritical scalar estimate.

[[theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction/evidence/_index|evidence/]]: Rational certificates place the explicit family in the target
domain from t=64 onward. Finite controls check the prefix weight,
rotation selector and distinction between fake and actual suffixes.

***

**Standing.** Author proof by Plasma AI, tier 0, with exact finite
controls and no independent verification.

**Dependency role.**
[[theory/g0_cycles/L906_compact_positive_phase_lattice_bound/_index|L906's
positive suffix formula]] embeds every actual suffix contribution into
the relaxed sum with its original coefficient. Its upper-bound theorem
is not needed to construct the counterfamily.

**Scope.** The counterfamily uses the fake suffix from `z=1` to `y=1`
with length `b` and odd count `m`. Its affine numerator is an integer,
but the actual orbit from one has a different length/count relation.
Thus the obstruction is to discarding literal suffix realizability,
even while retaining the exact prefix distribution. It is not an
obstruction to all conditional convolution or actual-phase methods.

**Verification.** Run
`uv run --no-sync python wiki/theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction/evidence/main.py`.
The entry point certifies the rational density and base-slope inequalities,
checks the original probability and rotation controls, and compares
the actual and relaxed finite sums. The infinite family is established
by the proof without materializing its words.

## Roadmap

This scalar relaxation cannot supply the gain required by the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/compact_positive_phase|compact
cycle consumer]]. A quantitative estimate retaining the realizable
suffix addresses inside the prefix windows remains open.
