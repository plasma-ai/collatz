---
name: theory/models_computation/pair_trace/L7776_one_sided_radial_defect
desc: "A one-sided generating function has an exact contracting radial reference operator with a signed arithmetic defect; two geometric residue bounds fail exactly."
tags: []
sources: []
id: L7776
statement: |
  For shortcut Collatz extended to zero, let lambda_t(m)=3^{o_t(m)}/2^t,
  where o_t counts odd inputs among the first t iterates, t>=0 an integer.
  Put s=1/4, a=(3/2)^s, b=2^(-s), kappa_u=((3/2)^u+2^(-u))/2,
  f_t(m)=lambda_t(m)^s for m>=0 and G_t(z)=sum_m f_t(m)z^m.
  Let S_2 select coefficients with index 2 mod 3, q_2(u)=u^2/(1+u+u^2),
  Delta_t(u)=(S_2 G_t)(u)-q_2(u)G_t(u), and K_alpha,t(r)=(1-r)^alpha G_t(r)
  for alpha>=1 and 0<r<1; all radial supremums below use this open interval.
  Then K_alpha,t+1=L_alpha K_alpha,t+E_alpha,t, where
  L_alpha h(r)=b/(1+r)^alpha*h(r^2)
   +a*r/(1+r)*((1-r)/(1-r^(2/3)))^(alpha-1)*h(r^(2/3)), and
  E_alpha,t(r)=a*(1-r)^alpha*r^(-1/3)*Delta_t(r^(2/3)).
  On the supremum norm, L_1 has norm at most kappa_(1/4)<1 and
  L_(5/4) has norm at most kappa_(1/2)<1.
  For either alpha, boundedness of sup_(t,r)max(E_alpha,t(r),0) is equivalent
  to boundedness of sup_t ||K_alpha,t|| and is sufficient for L529 through L7774.
  Neither bound is asserted. The inequality (S_2 G_t)(r)<=q_2(r)G_t(r)
  is false at t=2,r=1/2. Removing f_t(0)=b^t and replacing q_2 by
  r/(1+r+r^2) still gives a false inequality at t=9,r=999/1000.
status: proved
tier: 0
depends_on: [L7774, L7775]
created: 2026-10-27T20:10:53Z
updated: 2026-10-27T20:10:53Z
---

# theory/models_computation/pair_trace/L7776_one_sided_radial_defect

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7776_one_sided_radial_defect/_proof|_proof]]: One-sided projection, exact residue counterexamples, a signed radial correction, and its control-map and source-envelope limits.

***

**Dependency roles.**
[[theory/models_computation/pair_trace/L7775_ordered_source_phase_sampling/_index|L7775 supplies the literal Fourier projection and its reflection scope]];
[[theory/models_computation/pair_trace/L7774_fixed_block_moment_consumer/_index|L7774 consumes a bound preserving each original atom]].
The [proof](_proof.md) derives the radial operator and retains its signed
defect. The contractive reference alone also occurs for $3x-1$, where that
defect grows. It cannot prove the plus-map supplier without further arithmetic.

The [[research/spine_potential/fixed_source_phase_discrepancy/ordered_sampling|sampling argument]]
keeps the global radial bound distinct from the weaker original-block target.
Its bounded norm would impose a polynomial source envelope; no converse
from L529, or strict-strength separation, is proved.

## Verification

Author-recorded, tier 0. The identities and norm bounds are analytic.
The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|shared evidence]]
recomputes the exact nine-step polynomial and verifies a rational positive
lower bound for its numerator at the stated radius. Floating finite-radius
diagnostics are separate from those exact checks.

## Roadmap

Bound the actual defect or its ordered signed accumulation. The two false
residue bounds do not refute a larger bounded payment, whose proof is open.
