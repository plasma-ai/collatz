---
name: theory/g1_tower/L1467_three_phase_primitive_margin
desc: |
  Open primitive-margin supplier for the three-phase all-reset determinant;
  a sufficient special-schedule exclusion, with no claimed converse.
tags: []
sources: []
id: L1467
statement: |
  For d=1 let P_n be the primitive integer polynomial obtained from
  D_(n,0) in L1464, rho its compatible 2-adic seed,
  V_n=v2(P_n(rho)), and H_n=bit_length(||P_n||_1).
  Is sup_(b>=1, degree(P_(7b))>0)
  (V_(7b)-H_(7b))/degree(P_(7b)) infinite?
  This is a sufficient determinant supplier for excluding a positive integer
  realizing the g=1 depth tape d_j=1+ceil(j/3). It is not asserted equivalent
  to that tape exclusion or to L527, and strict weakness has not been confirmed.
  [map: shortcut T; the asserted supplier remains open]
status: open
depends_on: [L1464]
created: 2026-10-25T01:12:06Z
updated: 2026-10-25T01:19:08Z
---

# theory/g1_tower/L1467_three_phase_primitive_margin

[[theory/g1_tower/_index|..]]

***

**Standing.** Open. [[theory/g1_tower/L1464_three_phase_hankel_valuation/_index|L1464 supplies a finite exact valuation and nonvanishing at rho]]
for every relevant order. The question ranges over positive-degree orders;
no separate assertion about the leading coefficient at every order is needed.

If the displayed supremum is infinite, the corresponding integer bounds
contradict one fixed positive M. [[theory/g1_tower/L1466_three_phase_norm_estimate_gap/_index|L1466 shows that the currently proved content and norm estimates do not establish this supplier]].
It does not disprove the supplier. The [three-phase argument](../../../research/spine_potential/g1_tower_kill_l527/adaptive_carry/three_phase_hankel.md)
places it within the remaining whole-L527 problem.

## Roadmap

- [ ] Control the actual primitive content or norm on a cofinal sequence.
- [ ] Establish an orbit-selected construction before using this mechanism
  for arbitrary H1 tapes; the special schedule does not imply that extension.
