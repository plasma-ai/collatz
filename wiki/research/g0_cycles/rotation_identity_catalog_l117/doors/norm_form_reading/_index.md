---
name: research/g0_cycles/rotation_identity_catalog_l117/doors/norm_form_reading
desc: |
  Door (walled, prose judgment): read P(X) = prod (X - y_j) as a norm
  form over a number field. The rotations are dynamical images, not
  algebraic conjugates: P does not factor through a norm form, and
  every resultant over the orbit collapses to the product identity
  (R2)/(R3), which is already in the catalog. The S-unit recast
  fails separately: eliminating the unknown integer from the cycle
  equation yields no pure S-unit equation.
tags: []
sources: []
status: walled
created: 2026-07-23T16:30:00Z
updated: 2026-10-07T21:00:46Z
---

# research/g0_cycles/rotation_identity_catalog_l117/doors/norm_form_reading

[[research/g0_cycles/rotation_identity_catalog_l117/doors/_index|..]]

***

**Status: walled** (prose judgment -- the brick is the structural
remark closing L117's statement and proof, argued in prose, not a
separate theorem of this corpus).

**The approach.** Treat the K odd elements of a T-cycle as the
conjugate roots of P(X) = prod_j (X - y_j) and read the cycle
equation as a norm-form or Thue-type equation over the field the
roots generate, importing the finiteness machinery of algebraic
number theory.

**Why this cannot work as stated.** The y_j are dynamical rotations
of one another -- images under the circuit map y -> (3y + 1)/2^g --
not conjugates under any field automorphism: there is no number
field whose Galois action permutes them, because the circuit map is
affine with word-dependent denominators, not a field embedding. P
splits completely over Q (its roots are rationals for word
solutions, integer cycles included), so P carries no norm-form
structure at all, and any resultant formed over the orbit
collapses, by the telescoping of the circuit map, to the product
identity (R2)/(R3) -- content the catalog already holds. The
adjacent S-unit recast dies independently: eliminating the unknown
integer x from the cycle equation never yields a pure S-unit
equation (the unknown-integer obstruction), and this door does not
re-enter it -- the y_j stay first-class unknowns sharing the single
denominator D.

**What would reopen it.** Only a structure in which the rotations
genuinely become conjugates -- the subject of the open sibling door
(the functional-equation reading). Short of that, norms and
resultants over the rotation orbit are a closed detour through the
product identity.
