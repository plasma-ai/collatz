---
name: theory/g0_cycles/L12667_binary_content_midpoint_rigidity/_proof
desc: "Binary words with the same length and total have no nontrivial affine-content midpoint. Argument and exact scope."
tags: []
sources: []
created: 2026-10-29T18:17:06Z
updated: 2026-10-29T18:17:06Z
---

# theory/g0_cycles/L12667_binary_content_midpoint_rigidity/_proof

***

The empty case is immediate. For a nonempty word e of total a,

    rho(e)=3 rho(prefix(e))+2^(a-e_last).

Modulo three the two possible final exponents give the two distinct
nonzero residues. If v,w had different final exponents, their contents
would sum to zero modulo three, whereas 2 rho(z) is nonzero. Thus their
final exponents agree. Their common residue equals rho(z) modulo three,
so z has the same final exponent. Subtract twice the common last term
and divide by three. The three prefixes have the same length and total
and satisfy the same midpoint identity. Induction gives equality of
all letters. The conclusion is confined to a common (n,a) cell; it does
not forbid a mean with different counts or a different period.
