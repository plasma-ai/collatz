---
name: research/wall/sign_datum/additive_sign_datum_l146/doors/nonaffine_z2_absorber
desc: |
  Open door (a risk, not a program): a NON-affine change of
  coordinates on Z_2 absorbing the sign c simultaneously on the
  window, cycle-side, and class-label channels would demote the
  datum to bookkeeping and re-aim the wall program at the verified
  floor. Affine absorbers are excluded (no affine linearization of
  C on Z_2 -- L66); rational linearization exists only over
  Z[1/(q-1)]; the halving step forces position dependence on any
  single-shift absorber. Nothing excludes a non-affine one.
tags: []
sources: []
status: open
created: 2026-07-23T20:15:00Z
updated: 2026-10-07T21:12:00Z
---

# research/wall/sign_datum/additive_sign_datum_l146/doors/nonaffine_z2_absorber

[[research/wall/sign_datum/additive_sign_datum_l146/doors/_index|..]]

***

**Status: open** (held open as a standing risk to the claim's
intended use, not as a program anyone is pushing).

**The risk.** The claim's absorption analysis shows the datum's
per-step footprint is a coboundary wherever q - 1 is invertible:
h(x) = x + c/(q-1) linearizes the odd step over Z[1/(q-1)] (for
q = 3, 5 that ring is Z[1/2]; q = 7 already needs 1/6). The
integral (2-adic) obstruction rests on two legs: no AFFINE
linearization of C on Z_2 exists at all
([[theory/wall/foundations/L66_no_affine_linearization/_index|L66]]), and any
single-shift absorber fails on the full system because the halving
step conjugates to x/2 - s/2 != x/2, forcing word-position
dependence. Neither leg excludes a NON-affine absorber: a
continuous (or merely orbit-defined) change of coordinates on Z_2
that removes c simultaneously from all three channels -- the window
schema and the cycle side law of
[[theory/wall/sign_datum/L147_sign_consumption_witnesses/_index|L147]],
and the cylinder class labels, which the channel c rho_j enters as
c times word data (the claim's P3).

**What an absorber would mean.** Existence would demote the
additive sign datum to bookkeeping -- a removable gauge artifact --
and re-aim the wall program at the other committed candidate, the
verified floor: the sign would re-enter only through whatever value
floor the absorbing coordinates fail to normalize. The claim's
definitions would survive (they are exact identities), but the
consumption criterion would grade every witness as reading gauge,
not structure.

**Why it stays open.** The known obstructions are all affine or
single-shift; the space of non-affine conjugacies on Z_2 is vast,
and the wall program has no theorem shaped like "every conjugacy
preserving the grammar's observables preserves the side of P_F".
Stating and proving such an invariance theorem -- or exhibiting the
absorber -- is the door. A useful first fence would be a proof that
any absorber must move the cylinder partition (the class->word
bijection holds for both signs, so an absorber must intertwine the
two bijections while erasing the label arithmetic's c-dependence);
a second that it must exchange the cycle sides, which no
positive-domain homeomorphism commuting with the dynamics can do
while the two systems' cycle inventories differ.
