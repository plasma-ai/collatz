---
name: theory/g0_cycles/L9035_formal_target_obstruction/_proof
desc: "A formal numerator-ideal obstruction for the complete cell of 11222."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9035_formal_target_obstruction/_proof

***

Evaluate X=3 in F_7. The homomorphism is defined on the stated
localization because 6,3,4 are units. Both source generators vanish,
whereas every nonbinary target has nonzero Psi at that evaluation.
There are precisely 25 targets: three excess units at one of five columns,
or two units at one column and one at a distinct column. The evidence
enumerates these 5+20 possibilities with the displayed modular formula.
Thus none belongs to the source ideal.

At X=2, N=283,D=13 and gcd one. This obstructs a formal identity uniform
in X, not numeric target construction. The
[[theory/g0_cycles/L9036_long_double_one_recursions/_index|numeric recursion]]
supplies a target after specialization.

Passing first-order prime tests is not conversely an ideal certificate.
For example 5 vanishes at every first-order root of (25,X-1) modulo five
but is not in that ideal: evaluation X=1 modulo 25 witnesses this, also
in the same localization. This is an inference warning, not another
Collatz-word counterexample.
