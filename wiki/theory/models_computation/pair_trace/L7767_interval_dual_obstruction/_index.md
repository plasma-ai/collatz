---
name: theory/models_computation/pair_trace/L7767_interval_dual_obstruction
desc: "All contiguous interval tests pass one fixed coefficient cap, while an exact nonconstant weighting of the same ordered blocks violates its full support bound."
tags: []
sources: []
id: L7767
statement: |
  Use the L7762 features, R=9/10 and p=4, with the retained bank
  assets/joint_root_certificates.json of the fixed-source research evidence.
  Restrict to features nonzero at an aligned endpoint of source 27
  through horizon 55; root features with zero admissible weight are unpriced.
  For a root enclosure rho<R, w_P=2^-10*floor(2^10*log_2(R/rho));
  otherwise w_P=0.
  For nonnegative weights y on the thirteen aligned blocks u=0,4,...,48,
  write A=sum y*Delta_4 log n, B=sum y*Delta_4(k log 2),
  d_P=sum y*Delta_4 Psi_P, ell=sum y*log((u+5)/(u+1)),
  g=sum y*(Delta_4 s-log((u+5)/(u+1))), and
  D(y)=(-A)_+ +(-B)_+ +sum_P(-d_P)_+ +sum_root w_P*(d_P)_+
   +(sum_plus(d_P)_+-ell)_+ +(sum_minus(d_P)_+-ell)_+.
  Every indicator of a contiguous nonempty block interval satisfies g<=3D(y).
  However y_4=y_8=2, y_12=y_16=y_20=y_24=y_28=y_32=3, all other y_u=0,
  satisfies g-3D(y)>13/25. Thus contiguous interval tests do not suffice
  for the full capped dual inequalities on these actual ordered blocks.
status: proved
tier: 0
depends_on: [L7762]
created: 2026-10-27T17:02:00Z
updated: 2026-10-27T17:10:48Z
---

# theory/models_computation/pair_trace/L7767_interval_dual_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7767_interval_dual_obstruction/_proof|_proof]]: All contiguous interval tests pass one fixed coefficient cap, while an exact nonconstant weighting of the same ordered blocks violates its full support bound.

***

The feature budgets and cap are those of
[[theory/models_computation/pair_trace/L7762_joint_root_block_abel_bound/_index|L7762]].
The [proof](_proof.md) derives the support function and retains an exact
counterexample. The
[[research/spine_potential/fixed_source_phase_discrepancy/capped_dual|dual argument]]
explains the failure of layer-cake decomposition.
The obstruction concerns the declared interval reduction and bank,
not larger banks or source-dependent paid costs.

## Verification

Author-recorded, tier 0. The
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|replay]]
reconstructs all states and all 91 interval tests, then certifies the
nonconstant witness by rational logarithm enclosures. No numerical
infeasibility verdict is used.

## Roadmap

Control arbitrary nonnegative weights and their signed endpoint
inventories. An interval-only surrogate needs an additional comparison,
which this example forbids at cap three.
