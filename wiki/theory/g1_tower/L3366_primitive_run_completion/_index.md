---
name: theory/g1_tower/L3366_primitive_run_completion
desc: "Complete primitive content of odd-run rows and exact completion of two aligned run rows to the independent source congruence lattice."
tags: []
sources: []
id: L3366
statement: |
  For a in {3,5}, eta in {1,-1}, full chart rows
  2^t R_t=u_t Y+v_t with u_t=a^O_t have complete gcd
  g_t=a^min(O_t,v_a(v_t)), with v_a(0)=infinity. A maximal
  run of d odd steps followed by e>=1 even steps updates
  (u,v) to (a^d*u,a^d*v+eta*2^(t+d)*(2^e-1)); the intercept
  valuations and all resonances are exactly those in the proof.
  The primitive run ratio at finite remaining depth d_t is
  2^d_t*g_t/R_t for R_t>0 and is constant inside each maximal run.
  The full real envelope alone need not bound it by one:
  Y=8, word 1100 followed by P9, has primitive row (3,4),
  certified precision six and fully paid value 28<64.
  For any two distinct maximal run starts with exact precisions
  E_i<E_j, the complete odd saturation of
  <2^(E_j-E_i)w_i,w_j> is exactly Gamma_(E_j) for the original
  dyadic source bank. Its two-coefficient full-source lift has the
  exact endpoint one-norm cost, with all denominators and the full
  endpoint gcd paid as specified in the proof.
status: proved
tier: 0
depends_on: ["L3360", "L3362"]
created: 2026-10-27T18:11:24Z
updated: 2026-10-27T18:17:06Z
---

# theory/g1_tower/L3366_primitive_run_completion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3366_primitive_run_completion/_proof|_proof]]: Complete primitive content of odd-run rows and exact completion of two aligned run rows to the independent source congruence lattice.

[[theory/g1_tower/L3366_primitive_run_completion/evidence/_index|evidence/]]: Exact re-runnable author evidence for L3366, with full source and primitive payment.

***

Author-recorded, tier 0. The complete argument and exact author checks
have not received independent review. No proof of L527 is asserted.

The [proof](_proof.md) states the conventions, controls and exact
limitations. The [evidence](evidence/_index.md) recomputes the finite
checks from the full source.

## Roadmap

The full content recurrence and pair completion are closed. Resonant unit cancellation and the size of a useful mixed direction remain unbounded here; the actual-bank divisibility ceiling is retained.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/_index|The ordered-block sketch retains the actual bank, full primitive price and unresolved cofinal estimate]].
