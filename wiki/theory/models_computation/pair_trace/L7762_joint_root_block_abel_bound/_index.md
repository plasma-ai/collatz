---
name: theory/models_computation/pair_trace/L7762_joint_root_block_abel_bound
desc: "One Jensen budget and two integer-evaluation budgets give a lower bound for ordered digit potentials; a fixed-block inequality then gives a unit-logarithmic Abel ceiling."
tags: []
sources: []
id: L7762
statement: |
  For shortcut Collatz on positive integers, put x_u=T^u(m),
  lambda_u=3^o_u/2^u, s_u=log(lambda_u),
  sigma=min{u>=1:lambda_u<1}, and
  B_m(z)=(1-z)*sum_{u>=0}z^u*1_{sigma>u}*s_u for 0<z<1.
  For x>0 put x+1=2^k*n with n odd, B_x(t)=sum_j b_j(n)*t^j,
  L(x)=deg(B_x)+1, and e(x)=nu_(1+t)(B_x).
  Fix 0<R<1 and a finite or countable pairwise coprime bank of nonconstant
  monic integer polynomials with constant term one, partitioned into
  J, U_plus, U_minus, V. Each P in J has a specified root with
  modulus at most rho_P<R and a positive weight w_P satisfying
  w_P*log(2)<=log(R/rho_P). For P in U_plus require |P(1)|>1;
  for P in U_minus require |P(-1)|>1. Define Psi_P(x) as
  nu_P(B_x)*log(2) on J and V, nu_P(B_x)*log|P(1)| on U_plus,
  and nu_P(B_x)*log|P(-1)|/(e(x)+1) on U_minus.
  Let F(x)=a*log(n)+b*k*log(2)+sum_P c_P*Psi_P(x), where
  0<=a,b,gamma_plus,gamma_minus<=M<infinity, c_P<=M, and the lower
  coefficient bounds are -M*w_P on J, -gamma_plus on U_plus,
  -gamma_minus on U_minus, and zero on V. Put gamma=gamma_plus+gamma_minus.
  Then F(x)>=-M*log(1/(1-R))-gamma*log L(x) for every positive x.
  If, for a fixed integer p>=1, every u in {0,p,2p,...} with sigma>u+p
  satisfies s_(u+p)-s_u+F(x_(u+p))-F(x_u)
  <=(1-gamma)*log((u+p+1)/(u+1)), then
  B_m(z)<=log(1/(1-z))+C_m for every 0<z<1, with
  C_m=max(0,F(m)+M*log(1/(1-R))+gamma*log(1+log_2(m+1))
  +(p-1)*log(3/2)). The same conclusion with a finite constant holds
  if every finite horizon admits such coefficients with one common M,
  keeping the bank, partition, roots, weights, R and p fixed.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:25:00Z
updated: 2026-10-27T14:44:16Z
---

# theory/models_computation/pair_trace/L7762_joint_root_block_abel_bound

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7762_joint_root_block_abel_bound/_proof|_proof]]: A joint root sum, integer evaluations at plus and minus one, ordered telescoping and geometric Jensen prove the conditional bound, with a diagonal compactness passage.

***

The sum defining $F(x)$ is finite at each integer $x$: only finitely many
pairwise coprime nonconstant polynomials can divide its finite digit
polynomial. No convergence assumption on a series of costs is implicit.
The bank and all coefficients may depend on the fixed source $m$.

The [proof](_proof.md) pays all negative root coefficients with one common
Jensen budget. Its bound does not multiply by the number of factors. The
derivative price keeps the multiplicity $e(x)$ of the removed zero at $-1$.
The coefficient $1-\gamma$ in the local block inequality may be negative;
the final Abel coefficient is one.

This is a conditional analytic consumer. It does not establish
[[theory/models_computation/pair_trace/L7763_uniform_joint_root_certificates/_index|the uniform arithmetic coefficient construction]].
The [[research/spine_potential/fixed_source_phase_discrepancy/joint_root_corrector|research argument]]
explains its composition with the qualified logarithmic escape consumer
and preserves the original source intervals.

## Verification

Author-recorded, tier 0. The analytic proof is self-contained. The
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|finite evidence]]
replays 56 rational four-step certificates, rational root enclosures,
coprimality and the two integer budgets. Finite feasibility establishes
neither the common bound for all horizons nor L529.

## Roadmap

The stated implication and lower bound are proved at author standing.
Construct the arithmetic certificates with one finite bound for each
fixed positive source; this is the open antecedent.
