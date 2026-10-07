---
name: research/wall/wallb/d2_d3/four_family_farkas_l196/doors/unrestricted_u_rebasing
desc: |
  Extending the four-family Farkas kill from U_PRIMARY to arbitrary
  finite templates U by re-basing the jump families: j = 2 restores
  a constant D_{x+2} read (machine-checked at c = 1/2) and any finite
  U should spoil only finitely many j, but no proof is filed. Open.
tags: []
sources: []
status: open
created: 2026-07-24T02:35:00Z
updated: 2026-10-07T21:06:15Z
---

# research/wall/wallb/d2_d3/four_family_farkas_l196/doors/unrestricted_u_rebasing

[[research/wall/wallb/d2_d3/four_family_farkas_l196/doors/_index|..]]

***

**The gap.** The claim is scoped to U = U_PRIMARY because the four
responses pin every non-{x, x+1} read constant along the committed
families — a property of those five reads, not of arbitrary finite
templates. The committed counter-instantiation shows the scope is
real: over U' = U_PRIMARY + {x+2} the j = 1 jump-x1 family has
D_{x+2} = -(t+1) growing with t, and the Farkas system no longer
closes (the first combination leaves alpha(L3 - 1) <= beta_{x+2},
free-positive). This is the family-tuned-observable genre that L167
records as its window-length-tuned (scale-tuned) form exclusion.

**The route.** Re-base the jump families: at j = 2 the x + 2 read of
the jump-x1 family is constant again (D_{x+2} = -1, machine-checked on
the four members t = 162, 166, 170, 174 at c = 1/2; no larger j is
machine-run), and for any FINITE template U only finitely many base
offsets j should be spoiled, so for each finite U some re-based family
quadruple should force the same four rows. What is missing is the
uniform argument: a proof that for every finite U >= {x, x+1} there
is a choice of bases making all non-{x, x+1} reads constant along all
four families simultaneously, with the same Farkas closure. Until
that is written, the unrestricted-U kill is plausible and unproved,
and the claim's scope stays exactly U_PRIMARY.
