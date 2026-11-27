---
name: theory/g0_cycles/L2574_modular_run_contraction/_proof
desc: "Full affine congruence transfers every conductor prime power; independent run contraction permits coprime source totals."
tags: []
sources: []
created: 2026-10-28T11:25:56Z
updated: 2026-10-28T11:25:56Z
---

# theory/g0_cycles/L2574_modular_run_contraction/_proof

***

The complete proof is in [[research/g0_cycles/higher_support_literal_descent/source_rules/modular_contraction|full affine congruence and run contraction]]. Here is the transfer argument that carries the integrality conclusion.

Put d=|D_v|. Congruence of the linear coefficients gives d dividing D_w. Congruence of the constants gives b*C(w)=2^(A_w-A_v)*b*C(v) modulo d. At p dividing d, write e=v_p(d), f=v_p(D_w)>=e and t=v_p(b*C(v)). If t<e, the unit-scaled congruence forces v_p(b*C(w))=t; the source denominator exponent f-t is at least the target exponent e-t. If t>=e the target has no p-denominator. Hence q_v divides q_w, with every prime power retained.

For m=3, F_1^R(x)=(3/2)^R*(x+b)-b and F_0^S(x)=2^(-S)*x. Under the stated guards each deleted power is the identity modulo d, so compositions retain both coefficients. The target fixed-point formula and its cyclic rotations prove every literal parity equation and the closing edge. Removing a one lowers its total odd weight below that of the original primitive source; its primitive odd period is no larger than that weight. Positivity and primitive period greater than one are explicit hypotheses.

The linked proof gives primitive coprime examples with counts (27,53), (280,559), (125,236), and a four-actual-odd-phase selective example (7,13)->(3,5). It also gives the exact multiplier-five counterexample to keeping only the linear guard. These are conditional constructions and arithmetic controls, not ordinary nontrivial unit cycles.
