---
name: theory/models_computation/L7704_affine_block_core_budget
title: "An exact ternary core rank for each literal affine block"
desc: "Removing powers of three from an affine displacement preserves and spends its full binary divisibility budget."
id: L7704
statement: "For a nonempty shortcut 3x+1 parity word w of length k and a odd steps, write its affine map as F_w(n)=(An+C)/B with A=3^a and B=2^k, and D_w(n)=(A-B)n+C. At every legal positive-integer application y=F_w(n) with D_w(n) nonzero, K_w(n)=abs(D_w(n))/3^v3(D_w(n)) satisfies K_w(y)=K_w(n)/B in the positive integers. If A>B, then C>0 and D_w(n)>0 for every positive n, so K_w ranks every successive legal application of this fixed word. For each fixed positive p and nonnegative c, core3(pn+c) has a finite nonnegative integral affine representation on canonical ternary integers."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:54:53Z
updated: 2026-10-27T08:54:53Z
---

# An exact ternary core rank for each literal affine block

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7704_affine_block_core_budget/_proof|_proof]]: Exact integer division gives the block rank; a finite family of carry coordinates computes it in base three.

***

Use the shortcut map \(T(n)=n/2\) on even inputs and
\(T(n)=(3n+1)/2\) on odd inputs, halted at one. A legal word requires
the stated parity and a source greater than one at every step. For a
nonzero integer \(x\), put
\(\operatorname{core}_3(|x|)=|x|/3^{v_3(x)}\).

With the coefficients in the statement, the exact identity is

\[
 B D_w(T^k n)=A D_w(n),\qquad
 K_w(T^k n)=2^{-k}K_w(n).
\]

Thus each application spends exactly \(k\) units of
\(v_2(D_w(n))=v_2(K_w(n))\). The same conclusion holds after dividing
both coefficients of \(D_w\) by their fixed common divisor.

For \(O\) and \(Q=EOO\), respectively, these ranks are
\(\operatorname{core}_3(n+1)\) and
\(\operatorname{core}_3(n+10)\), with decrease factors two and eight.
They rank separate literal blocks. Switching between those ranks is an
additional obligation.

**Standing and verification.** The algebra and finite presentation in the
[proof](_proof.md) are author-recorded, tier 0. The
[[research/models_computation/automatic_order_compatibility/ternary_evidence/_index|integer replay]]
checks literal instances, compositions, the unequal-clock and equal-clock
calibrations, the precision-trap paths, and native control cycles. It
does not replace the general proof or give independent verification.

## Roadmap

The fixed-block statement is closed at author standing.
[[theory/models_computation/L7705_finite_colour_core_obstruction/_index|Finite-colour local monotonicity excludes a class of common ranks]],
while the
[[research/models_computation/automatic_order_compatibility/ternary_comparison|paired-cone construction]]
still lacks an all-input model.
