---
name: theory/g1_tower/L3352_bounded_source_area_family
desc: Formal H1 words with complete positive source below one and quadratic metric area at a selected normal cut, with the fixed-bank quantifier boundary explicit.
tags: []
sources: []
id: L3352
statement: |
  For each n>=6 put g=floor(n log2(3/2))-2 and b=2(2^g-1).
  There is a formal H1 parity word beginning 1^n 0 1 0^g 1^n,
  then using unit even gaps and odd depths d -> ceil(3d/2).
  Its complete positive source satisfies S_infinity=sum_m f_m(2/3)^m<1,
  and f=q^n+b q^(n+1) modulo q^(2n+1). At normal cut n,
  |h_n|=1 and its entire integer Pade kernel has basis
  (sum_(j=0..n-1)(-bq)^j,q^n), (q^n,0).
  The affine image determinant is -4^n, so it already has complete
  odd saturation. Its weighted coefficient metric covolume is
  d_n=6^n sqrt(sum_(j=0..n-1)(2b/3)^(2j)), hence
  log2 d_n=log2(3/2)n^2+O(n).
  This refutes a uniform finite-cut area estimate based only on formal
  H1 and S_infinity<1. It does not refute a cofinal estimate for one
  fixed word or one positive integer H1 orbit: any integer realizer
  of the displayed prefix has Y=x_0+1>=2^n. More generally, an actual
  positive chart bank obeys Y+S_m>=2^(m+J_m+d_m)/a^m at every
  ordinal m with remaining odd depth d_m.
status: proved
tier: 0
depends_on: [L3348, L3350]
created: 2026-10-27T08:10:00Z
updated: 2026-10-27T08:27:20Z
---

# theory/g1_tower/L3352_bounded_source_area_family

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3352_bounded_source_area_family/_proof|_proof]]: An exact two-deposit normal-cut kernel gives quadratic area despite a bounded full source, while positive integer depth imposes a missing bank constraint.

[[theory/g1_tower/L3352_bounded_source_area_family/evidence/_index|evidence/]]: Exact two-deposit source, full kernel contact, complete image index, metric area and infinite-source upper bound at five selected orders.

***

Author-recorded, tier 0. The parameter n changes the formal word.
No single infinite positive integer realization, fixed-word asymptotic,
or refutation of the whole target is asserted.

**Area frame.** [[theory/g1_tower/_index|The g1 chapter frames the distinction between formal H1 words and a positive integer orbit]].

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/root_pinning|The root-pinning sketch retains the fixed-bank constraints that this counterexample cannot replace]].

## Roadmap

The [proof](_proof.md) supplies the entire kernel, complete image
content, area formula, infinite source bound and formal H1 completion.
The [evidence driver](evidence/main.py) checks the exact formulas and
their algebraic controls at n=6,10,20,40,80; the all-order conclusion
comes from the proof, not extrapolation of that grid.

[[theory/g1_tower/L3348_primitive_character_quotient/_index|L3348 specifies the complete odd image and weighted lift metric]].
[[theory/g1_tower/L3350_root_pinned_quotient/_index|L3350 supplies the original-bank source identity used to delimit the counterexample]].
[[theory/spine_potential/L527_g1_tower_kill/_index|L527 remains open because its single-integer quantifier is not met by this family]].
