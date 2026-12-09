---
name: theory/g0_cycles/L2504_bounded_christoffel_conjugates
desc: >-
  L2504: minimum-three rational unit sources can have bounded individual Kummer conjugates while their closure modulus grows.
tags: []
sources: []
id: L2504
statement: >-
  There are primitive positive closed unit words with all
  values at least three, coprime K,E, and D=2^E-3^K tending to
  infinity for which a conjugate of Psi=sum_i beta^(KS_i-Ei),
  beta^K=2, has absolute value below one half.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2504_bounded_christoffel_conjugates

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2504_bounded_christoffel_conjugates/_proof|_proof]]: Argument and scope for L2504.

***

The counts are K=len(e), E=sum(e), and S_i is the prefix sum.
The closed unit values satisfy 2^e_i*y_(i+1)=3*y_i+1 cyclically.
In the construction S_i=ceil(Ei/K), so every displayed exponent
KS_i-Ei is nonnegative.

The [proof](_proof.md) gives the argument.

Thus positivity of a rational closed source cannot force
every such conjugate to grow with D. A statement restricted to
integer unit sources is not refuted by this family.

**Standing.** Author-recorded, tier 0; no independent review is claimed.

The [[research/g0_cycles/shared_integer_values/balanced_returns/evidence/_index|exact evidence contract]] describes the
retained witnesses and finite checks. Computation does not prove
an unstated uniform supplier.

## Roadmap

The stated bounded-conjugate rational family is closed at author standing (tier 0; no independent review or Lean formalization). Proving growth or a strict norm supplier specifically for integer unit sources in [[research/g0_cycles/shared_integer_values/balanced_returns/_index|the balanced-returns sketch]] remains open.
