---
name: g2_divergence/L568_coset_minimum_reduction/leads/anchor_lift_budget
desc: |
  The translated-window quantifier settles negatively: the initial
  t = 0 anchor family is not exhaustive, because a corpus-internal
  enemy -- the N5 anchor family with offset t* = A_k + A_{k-1} - 2 --
  produces anchors with growing lifts and a moving-coefficient
  diagonal law no fixed-coefficient count sees.  Any composed
  window theorem must carry an anchor-lift budget as an explicit
  hypothesis, in the exact floor/ceil pair form of the budget law
  B(k,t) = ceil(2^t/(D_k D_{k-1})), boundary-attained at both
  licensed rungs.  Design input for the window-demand owner, exact
  witnesses at both licensed rungs.  Lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-31T09:30:00Z
updated: 2026-07-31T13:10:00Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/anchor_lift_budget

[[g2_divergence/L568_coset_minimum_reduction/leads/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/anchor_lift_budget/evidence/_index|evidence/]]: Two standalone exact spot batteries at (19,12) and (84,53)
verifying the N5 anchor location, its coefficient law, and the
recorded lifts; main.py dispatches both and pins the recorded
lift values.

***

**The negative settlement.**  The translated-window quantifier -- "the
initial t = 0 anchor family exhausts the anchors a window theorem must
serve" -- is FALSE by a corpus-internal witness: the N5 anchor family
of [[g0_cycles/L337_necklace_gcd_package/_index|L337]] places an anchor at
offset t* = A_k + A_{k-1} - 2, and this family is exact at both rungs
where its licensing conditions hold on the recorded ladder:

- (19,12): t* = 25, anchor value y* = 3279 (odd, 2y* < D, zone
  distance 14), coefficient s = -4685, lift lambda = -361 -- exactly
  the ceil of the budget pair 360/361 at this rung;
- (84,53): t* = 147 (rho = 134), y* a 73-bit odd value with 2y* < D,
  72-bit coefficient, lift lambda = -10494 -- exactly the ceil of the
  budget pair 10493/10494 at this rung.

**The budget law, exact floor/ceil pair form.**  The demand quantifier
is B(k, t) = ceil(2^t / (D_k D_{k-1})): Zone I and Zone II are its
{B <= 1} and {B > 1} level sets, and the level-set reading is
twin-safe.  Every recorded row divides with NONZERO remainder, so
ceil = floor + 1 exactly.  The N5 family ATTAINS the ceil at both
licensed rungs (361 and 10494 above) -- the budget is
boundary-attained, not slack -- with t* +- 3 mutation controls
bracketing it in ceil form: 46/361/2887 at (19,12) and
1312/10494/83949 at (84,53).  The extension rows price the demand in
ceil form at 12818 for (149,94) over (84,53), 3691 for (233,147) over
(149,94), 117058 for (485,306) over (84,53), and 5604990 for
(1054,665) over (485,306); N5 licensing at the extension rungs is NOT
ESTABLISHED -- these are demand prices, never attainment witnesses.
Any statement quoting these rows quotes the PAIR, never a bare floor:
the recorded attainments sit at the ceil, and a floor-quoted budget
silently under-prices the demand by exactly one lift everywhere.

The lifts GROW along the ladder (|lambda| ~ q'q'/4 in the CF
convergent's denominators), and the coefficient obeys the exact moving
law s = -(rho_{j-1} + D_{k-1} * floor(rho_j / D_k)) -- a
moving-coefficient DIAGONAL: no count over a fixed coefficient box
contains it, so any fixed-B bounded-coefficient theorem silently
excludes this anchor family while the family provably exists.  An
affine-defect rewrite reaches bounded ladder-word anchors and provably
does not reach the diagonal.

**The design demand.**  Any composed window theorem over translated
anchor families must carry an ANCHOR-LIFT BUDGET as an explicit
hypothesis: the theorem's anchor inventory is licensed only up to a
stated lift bound, and the N5 diagonal witnesses that the budget is
consumed at growing scale.  This is design input for the owner of the
windowed demand on this claim's ladder -- served from claim level,
never adopted into the door.

**What would sharpen it.**  (i) The N5 diagonal traced along the
ladder to (1054,665): whether the family's licensing conditions hold
at any extension rung, where the exact ceil-form demand prices above
are already pinned; (ii) whether the N5 anchor value is
systematically a chain head of the deep census (a five-minute exact
check per rung with mutation control t* +- 3); (iii) a second
corpus-internal family beyond N5 consuming the budget at a different
scale, which would force the budget hypothesis into any composed
statement rather than a fence around one family.

**Lens.**  Sign-site at the carry floor: sigma rides in the third
monomial of the pair relation the N5 anchor satisfies; the diagonal is
Div-vacuous on the twin cycle (the CT cell is empty on the recorded
record), stated not repaired.  L337 is cited at its tier-0 row standing
-- the adversarial pass on that family is owed and flagged, never
treated as license.

**What is not claimed.**  No window theorem, no exhaustiveness
statement about any anchor family, no claim that the N5 family is the
only budget consumer; the two witnesses are exact finite data at the
two licensed rungs and the growth law past them is the recorded scale
match, not a proof; nothing here edits or ranks the windowed demand
itself.
