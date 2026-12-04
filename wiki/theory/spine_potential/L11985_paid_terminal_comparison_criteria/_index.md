---
name: theory/spine_potential/L11985_paid_terminal_comparison_criteria
desc: "Shared affine futures admit exact paid-polytope and signed-support comparison criteria."
tags: []
sources: []
id: L11985
statement: |
  For a finite collection of actual source/comparator pools and a common cut h,
  H_m(x)=H_h(x)+f_h(x)H_(m-h)(T^h(x)) for m>=h.
  For a specified bounded terminal polytope, coefficientwise nonnegativity
  of B product D_M-sum_M N_M product_(L!=M)D_L in barycentric coordinates
  suffices for sum_M N_M/D_M<=B when all D_M are positive.
  For nonnegative u with group sums sum_(z in I)u_z<=C_I, the maximum of
  A-eta D+sum_z(alpha(z)-eta d(z))u_z equals
  A-eta D+sum_I C_I max(0,max_(z in I)(alpha(z)-eta d(z))).
  The positive 1,2 cycle's complete finite tails lie in conv{0,(1,1),(g1,g2)}.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:52:31Z
---

# theory/spine_potential/L11985_paid_terminal_comparison_criteria

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11985_paid_terminal_comparison_criteria/_proof|_proof]]: Author argument for L11985 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete author argument is [[theory/spine_potential/L11985_paid_terminal_comparison_criteria/_proof|the retained argument]].

**Significance.** [[research/spine_potential/late_source_green/class_coarsening/_index|The source-class Green sketch]] locates the result, its controls and the remaining uniform input.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/class_coarsening/evidence/_index|the evidence scope]]; run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/class_coarsening/evidence/main.py
```

## Roadmap

The stated scope is resolved at author standing. The uniform supplier remains open; these finite statements and conditional implications do not prove L529. No quantitative converse, original valuation-weight bound or weaker-keystone classification is asserted.
