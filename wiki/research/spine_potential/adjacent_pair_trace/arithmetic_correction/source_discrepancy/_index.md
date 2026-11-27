---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy
desc: "An original-source summation-by-parts attempt exposes exact boundaries and separates two open arithmetic suppliers for literal first descent."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T10:18:27Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/arithmetic_repairs|arithmetic_repairs]]: Periodic shadow budgets, reduced rational centers, affine prefix lattices and the precise quantifier obstruction to uniform discrepancy.

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/evidence/_index|evidence/]]: Exact selected-cylinder identities, rational grid enclosures, original-interval census and arithmetic repair controls.

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/finite_windows|finite_windows]]: Exact selected-pair boundaries and certified conductor corrections in the 27/31 and complete 115/57 windows, with both control maps.

***

## Target and argument

The target is convergence of every positive integer under the shortcut
Collatz map. The calibration is literal first descent of the same original
integer: x_u(m)=T^u(m), tau_m=min{u>=1:x_u(m)<m}, on I_N=(N,2N] for
N=2^k>=2. All masses below are counts; dividing by N gives the original
physical weights. The threshold m never changes after revealing a prefix.

The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/adaptive_revelation/_index|adaptive-revelation argument]]
provides a complete conditional route. This page attacks its signed
arithmetic input by source-cylinder summation by parts.

1. **Held: reference decay.** Fix t=h_N=k+2. For each H>t, reveal at
   most floor((H-t)/4) actual steps, stopping at the first return below or
   equal to x_t(m), with a cap. Keep only starts that have not descended
   below m by their cut q_m. The killed fair reference mass mu_A from
   those cuts tends to zero by
   [[theory/models_computation/pair_trace/L7000_quarter_horizon_reference_decay/_index|L7000]].
2. **Held: exact selected defect.**
   [[theory/models_computation/pair_trace/L7001_adaptive_signed_supplier_equivalence/_index|L7001]]
   expresses S_N(H)-mu_A as the actual selected signed parity sum, retaining
   each cut and first-descent mask. Fair stopping probabilities are not
   the original integer weights.
3. **Held identity, open estimate.**
   [[theory/models_computation/pair_trace/L7500_source_cylinder_boundary_identity/_index|L7500]]
   builds the complete source-cylinder antiderivative. At every selected
   time u>=h_N, occupied source cylinders are singletons; their endpoint
   contributions do not cancel internally. The far-partner subtraction
   splits the defect into

   ```text
   S_N(H)-mu_A
     = (C_N(H)-mu0) + ((S_N(H)-C_N(H))-(mu_A-mu0)),
   ```

   where C_N(H) counts coefficient-surviving original starts and mu0 is
   the selected homogeneous reference. Exact definitions and all masks
   are in L7500. The missing input is a finite estimate using the ordered
   arithmetic of these same sources, not an automatic fair conditional law.
4. **[GAP 1C] Homogeneous supplier.** For each fixed N, prove a finite
   K_N with C_N(H)-mu0<=K_N sqrt(mu0) for every H>h_N.
5. **[GAP 1K] Conductor supplier.** For each fixed N, prove a finite
   K'_N with (S_N(H)-C_N(H))-(mu_A-mu0)<=K'_N sqrt(mu_A) for every H>h_N.
6. **Held conditionally: extinction and induction.** Add the two bounds,
   use mu0<=mu_A and reference decay, and obtain S_N(H)->0. The integer
   count then vanishes. Strong induction on m proves convergence.

The conjunction of the two supplier gaps is equivalent to the target,
as [[theory/models_computation/pair_trace/L7501_split_supplier_equivalence/_index|L7501 proves]].
No strictly weaker keystone standing is asserted. The identities do not
establish either estimate.

## What the split preserves

Put sigma_m=min{u>=1:3^{o_u(m)}<2^u}. L7501 identifies GAP 1C with
finiteness of sigma_m for every original start, and GAP 1K with absence
of an original start satisfying sigma_m<infinity=tau_m. At finite H,
S_N(H)-C_N(H) counts sigma_m<=H<tau_m; such a start may still descend
later. The distinction is essential.

The [[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|author-recorded coefficient-stopping bridge L6001]],
using its stated reciprocal-sum premise, identifies global finiteness of
sigma with absence of divergent positive orbits. Only conditional on that
absence does the persistent finite-dip obligation reduce to exclusion of
a nontrivial cycle: an unbounded integer orbit that does not diverge would
visit a bounded set infinitely often, repeat a state, and hence become
periodic and bounded. Without GAP 1C, a divergent orbit with a finite
coefficient dip has not been excluded.

The [[theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/_index|author-recorded first-dip agreement L6003]]
implies S_N(H)-C_N(H)=0 for H<=5754 and m>1. It supplies neither an
arbitrary-start bound on sigma nor an all-horizon conclusion. The finite
window evidence directly replays its particular starts and does not need
that theorem to certify their first dips.

## Exact tests and repairs

The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/finite_windows|finite-window account]]
evaluates N=16,t=6 at H=22 and H=55, and the complete 115/57 window
N=2^27,t=231,H=259. At H=55 the conductor correction is strictly
negative, so the far-partner sum is not the whole defect. In the other
two windows the correction vanishes. These facts refute automatic
cancellation in the proposed pair construction, not every possible
growing-depth corrector.

The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/arithmetic_repairs|arithmetic repair tests]]
retain three distinctions:

- Fixed expanding periods are excluded by a positive integer numerator,
  but a quantitative repetition-forcing theorem for one hypothetical
  infinite surviving integer remains unproved.
- Reduced rational-center payments are positive integers, but
  [[theory/models_computation/pair_trace/L7503_reduced_center_payment_monotonicity/_index|L7503 refutes the proposed decreasing payment at 27]]:
  R_3=4 and R_4=20.
- [[theory/models_computation/pair_trace/L7502_affine_prefix_source_lattice/_index|L7502]]
  shows that unrestricted signed prefix combinations generate exactly
  the original source-congruence lattice. They supply no independent
  positive size bound. Constraints using order or branch advantages are
  outside this result's scope.

The 3x-1 cycle preserves the reference-decay link and defeats the
homogeneous supplier. The 5x+1 cycle has positive infinite fair survival
mass and defeats the reference-decay link. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/finite_windows|control calculations]]
locate these failures without transporting a positivity premise between maps.

## Remaining link and post-mortem

The central open link is a fixed-source estimate that makes the selected
boundary tend to zero with the reference mass. The complete cylinder
identity and the exact span calculation leave that distance unchanged:
neither gives a size estimate. Their consequence is to remove specific
false cancellations and preserve the two obligations that a replacement
must meet.

A stronger method would have to retain information lost by an unrestricted
span, such as ordered prefix relations correlated with the selected branch
advantages. No particular constrained relation with the required bound is
constructed here. The tested monotone-payment repair is false, and bounded
carry alone loses fixed-source integrality. There is no concrete further
construction established by these first tests. This is an open link, not
a refutation of the supplier or of convergence.

A phase-sensitive fixed-origin discrepancy estimate is another unresolved
tool question. The translated-interval counterexample in the repair page
does not refute it; it identifies a quantifier that such a method must
avoid. No Fourier estimate at the extinction scale is assumed.

## Standing and evidence

L7500--L7502 are author-recorded proved statements and L7503 is an
author-recorded refutation, all tier 0. The supplier gaps remain open.
The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/evidence/_index|re-runnable evidence]]
certifies only its declared finite domains and exact enclosures. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/literal_survival_transport|literal-survival transport argument]]
supplies the broader original-weight setting; this argument preserves it.
