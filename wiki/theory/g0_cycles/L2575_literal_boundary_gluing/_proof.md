---
name: theory/g0_cycles/L2575_literal_boundary_gluing/_proof
desc: "Two actual source arcs have an exact coupled native admission law, and disjoint block-swap defects add without interaction terms."
tags: []
sources: []
created: 2026-10-28T11:25:56Z
updated: 2026-10-28T11:25:56Z
---

# theory/g0_cycles/L2575_literal_boundary_gluing/_proof

***

The complete argument and exact higher-support witnesses are in [[research/g0_cycles/higher_support_literal_descent/source_rules/boundary_surgery|four-boundary gluing and disjoint commutators]].

The actual source equations are 2^a*x1=m^k*x0+b*C(P) and 2^c*x3=m^l*x2+b*C(Q). Substitute them into C(PQ)=m^l*C(P)+2^a*C(Q), then divide b*C(PQ) by d. This gives the stated root. The word PQ and its cyclic rotations give the prescribed parity at each target edge and the seam. For an ordinary source the root differs from x0 by 2^a times the coupled defect divided by the odd d, proving the integer criterion. For a rational source, y0=N/(dq) with integer N obtained from Xi=q*xi; q0*y0 is integral precisely when |d|q/q0 divides N.

Subtract the carry formulae for QP and PQ to obtain the stated commutator. Its contribution inside a larger word is multiplied by 2^(earlier length)*m^(later weight). A disjoint swap leaves those outside counts unchanged, so the contributions add without cross terms. With an admitted unit ordinary source the combined defect must vanish modulo the entire |D|; a reduced native modulus is insufficient for that conclusion.

The linked proof derives the four-odd-phase law on (1^12,2,3,7), including both incident target equations, and the coupled swap on 11311213. It retains the offset-59 counterexample to independent pointwise guards and the finite terminal controls. None supplies arbitrary ordinary-source nonemptiness.
