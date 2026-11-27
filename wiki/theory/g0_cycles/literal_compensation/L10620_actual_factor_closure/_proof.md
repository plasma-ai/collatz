---
name: theory/g0_cycles/literal_compensation/L10620_actual_factor_closure/_proof
desc: "A proper actual source factor closes integrally exactly when its determinant divides the endpoint difference, giving a lower-period target."
tags: []
sources: []
created: 2026-10-29T03:34:08Z
updated: 2026-10-29T03:34:08Z
---

# theory/g0_cycles/literal_compensation/L10620_actual_factor_closure/_proof

***

Iterating the actual k source rows gives

    2^a x_(i+k)=3^k x_i+b C(u).

Subtract D(u)x_i from the numerator bC(u) to obtain the displayed
periodic root. D(u) is odd, so it divides 2^a times the endpoint
difference exactly when it divides the difference itself.

The usual finite affine iteration constructs the unique periodic
rational point for the positive word u. An integral root makes all
rotated phases integral: denominators from forward iteration divide
powers of two, whereas those from the cyclic carry formula divide
the odd D(u). Every rotated carry, b and D(u) is odd, hence the
integral phases are odd. Positivity follows from b/D(u)>0 and
positive carries. This proves each exact exponent and the seam.

The primitive source has distinct phases. Therefore a proper cyclic
factor has unequal endpoints; the positive divisor D(u) cannot
exceed their nonzero difference in absolute value. Positive source
phases bounded by M make that difference strictly less than M.
The new primitive period divides k, so the original lexicographic
rank falls regardless of target maximum. At unit forcing a trivial
positive odd target is 1, whose entire exponent word is (2)^k;
excluding that word makes the ordinary target nontrivial.

The bound on D(u) is necessary for an admitted factor. It supplies
neither a factor nor an endpoint divisibility. Native191 has no
eligible actual factor, while native125 has the literal three-step
repair displayed with L10617. No ordinary nonemptiness theorem is
being imported.
