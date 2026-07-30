---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/adverse_selection_wald_mechanism
desc: |
  Open lead: the corner census's adverse-selection correction has a
  mechanism -- survivors of the exact descent+budget cuts are
  Cramer-tilted meanders at the corner's own density 1/log2(3), their
  kill price obeys an exact Wald first-passage identity, and five
  recorded production numbers reproduce from the two-parameter
  fluctuation model with zero fitted constants. An instrument offer to
  the return-time census route's owner: the posed one-page
  optional-stopping note plus the monotone (v,B)-grid sandwich would
  upgrade the census price curve -- the corner's purchase bar of record
  -- from sampled to theorem-grade. Lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-30T13:25:00Z
updated: 2026-07-30T13:25:00Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/adverse_selection_wald_mechanism

[[spine_potential/L526_no_nontrivial_t_cycles/leads/_index|..]]

***

**Status: open.**

The mechanism behind the conditional remainder pricing of
[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/_index|the
return-time census path]], filed as a LEAD beside the funded route --
deliberately not a route of its own: its chain to the kill is the census
path's chain, and what is distinct here is the pricing mechanism, not a
mechanism of exclusion. An instrument offer to the census route's owner.
Tier-0 throughout.

The bar this serves, verbatim from the routes shelf: the whole-window
kill is "a PURCHASE rigorously priced in [2^56.15, 2^64.44] class
operations, never a finite-horizon theorem (the all-odd class walls
every horizon h <= 72)". The bracket's endpoints are exact DPs; the
remainder trajectory between them is MEASURED. This lead's content is
that the measured law has a mechanism with an exact identity at its
center, so the whole conditional price curve can become theorem-grade --
the operator's purchase decision currently leans on sampling.

## The mechanism

Model: depth-h census classes are parity words of length h
([[g0_cycles/L118_joint_local_blindness/_index|L118]](A) dictionary,
tier 1); class measure fair iid bits; kills the EXACT pair of
[[g0_cycles/L619_corner_prefix_budget_exclusion/_index|L619]] (tier 0):
word-descent 2^k > 3^{f_k}, and the budget inequality with its exact
integer recursion and threshold (D+1)/t_0 = 0.533916916026502614...

- **Survivors tilt to the cycle density.** Conditioned on surviving both
  cuts to depth h, the empirical odd-share of the prefix descends
  0.752 / 0.720 / 0.691 at h = 25/40/70 toward the Cramer tilt
  p* = 1/log2(3) = 0.6309 -- exactly the corner cell's own odd density
  K/A. Survivors are walks Doob-conditioned to look locally like cycle
  words.
- **Survivor height is a budget-reweighted meander.** E[v_h | survive]
  (bits) measured 4.79 / 5.68 / 6.68 at h = 25/40/70 against the free
  Brownian-meander law sigma* sqrt(pi h / 2) = 4.79 / 6.06 / 8.02 with
  sigma*^2 = p*(1 - p*) (log2 3)^2 = 0.585: exact at h = 25,
  increasingly suppressed by the budget conditioning at larger h (the
  budget cut penalizes paths that linger low). The suppression is why
  measured remainder prices grow slower than sqrt(h).
- **The kill price is an EXACT Wald identity.** For a uniform member of
  a surviving depth-h class the continuation is free fair bits, and
  optional stopping gives, with no approximation:
  E[post-h odd steps to descent | survive] =
  (E[v_h | survive] + E[overshoot]) / (2 (1 - log2(3)/2)) -- slope
  1/(2 x 0.20752) = 2.4094 odd steps per bit of survivor height;
  measured mean overshoot 0.42 bits. Per-height buckets at h = 40:
  measured 8.54 / 11.87 / 15.48 / 19.33 / 23.20 against predicted
  8.24 / 11.85 / 15.47 / 19.08 / 22.70.

**Five production numbers reproduced with zero fitted constants.** The
independent word-level tree walk with the two exact cuts leaves 111,623
surviving classes at depth 25 -- byte-identical to the census route's
recorded per-2^25-block count; per-level survivor ratios drift
1.801 -> 1.817 (h = 25 -> 30), reproducing the recorded growth
1.8113 -> 1.82306; the flat mean reproduces as a first-passage constant
(3.4918 +- 0.003 word-level vs the recorded window-measured 3.4956);
the conditional remainder prices land 12.85 +- 0.16 / 14.89 +- 0.34 /
17.22 +- 0.63 at h = 25/40/70 against the route's recorded
12.63 / 14.84 / 17.20 (within Monte-Carlo error at all three anchors);
and the budget-RACE continuation (kill = descent OR budget-fire) costs
6.11 at h = 25 -- the route's own recorded "6 odd steps per deep
survivor" rate.

**The candidate law this assembles.** Under the uniform class measure
with the exact descent+budget cuts: (i) survivors are Doob-conditioned
walks whose letter law tilts to 1/log2(3); (ii) their height is a
budget-reweighted meander, Theta(sqrt h), upper-bounded by the free
meander; (iii) the conditional remainder price equals
(height + overshoot)/(2(1 - log2(3)/2)) exactly (Wald); (iv) hence
remainder prices grow ~ C sqrt(h), are never O(1), and the census must
run to class degeneracy -- no finite horizon closes it, and the flat
mean understates remainders by exactly the meander factor. Clause (iii)
is proof-grade now; (i)/(ii) are standard-technique candidates (Cramer
tilt + conditioned-walk limit theory, with the budget reweighting the
new ingredient); (iv) is their corollary. This converts the
corner_window door's second-amendment conditional-pricing rule from a
measured correction into a mechanism with an exact pricing formula.

## What it buys, and the posed sub-problem

(i) **The one-page optional-stopping note**: the Wald clause (iii) at
proof grade, unconditional. (ii) **The monotone (v,B)-grid sandwich
certificate**: two-sided PROVED bounds on the surviving-class growth
rate (measured 1.8113 -> 1.823). One line is already rigorous: ballot
words of length h number <= 1.931888^h (Chernoff at theta* = 0.4881).
The toy certificate is RUN and sound: keeping the ballot pair
(k, f) exact and gridding ONLY the budget coordinate, the
downward/upward budget-rounding operators bracket the exact dynamics
(order sandwich verified: the live budget set is downward closed), the
depth-25 anchor 111,623 reproduces exactly, and at resolution
R = 65536, depth h = 40 the certified one-step ratio enclosure is
N_40/N_39 in [921637746/500674187, 921887483/500542349] =
[1.8407934..., 1.8417771...], exact width below 10^-3. Two
consequences, both honest: grid RESOLUTION is not the obstruction at
toy depth, and the certified local ratio lies wholly ABOVE the
previously proposed 1.84 asymptotic ceiling -- the target band needs
re-estimation upward, and the one named remaining obstruction is the
finite-to-asymptotic bridge (a submultiplicativity/renormalization
theorem for the grid counts). The entropy-cone cap corrects on exact
evaluation to 2^{0.8477509...h} < 2^{0.8570255...h} (the latter =
log2(1.8113) scale) -- margin stands. The fugacity-weighted (z > 1)
cocycle instantiation at R = 4096 FAILED its own drift-width bar
(certified width 0.0157614... > drift 0.01176) while its
renormalization matrix identity passed exactly at all seven tested
levels: an implementation-level negative -- z > 1 rounded partition
functions lack an ordering theorem, and high-resolution weighted runs
wait on the bridge. Together the Wald note and the bridged grid would
make the census price curve theorem-grade and de-risk the operator's
purchase decision (census vs floor buy vs integrality swing).

**Companion measurement riding the filing**: racing the exact
per-integer budget certificate (sound for excluding cycle elements by
L619, which consumes closure) against descent cuts the depth-70
remainder sweep 17.22 -> 9.39 odd steps, a ~45% discount at the
census's optimum horizon; whether the degenerate-phase (h > 72,
singleton classes) accounting already races the budget is the checkable
question for the route's owner.

## Caveat (carried verbatim, parent adjudicates)

The grid certificate dies if the DEAD transfer_matrix_import ledger row
is read broadly. Checked against the grave as recorded: that row buried
the import of transfer-matrix SPECTRAL machinery as a KILL instrument;
this certificate is a two-sided numerical enclosure of a count the
funded program already consumes -- instrument economics, not a kill --
and it opts in through the census route's own named sharpening ("verify
the uniformity certificate at deeper horizons"). If the graders read
the grave more broadly, the grid mechanism dies with it; the Wald note
(i) survives either reading.

## Lens

Sign-site: the pricing statement is word-level and sign-blind AS A COST
MODEL -- it kills nothing, so twin cycles falsify nothing. The +1
enters where the model touches integers: the budget carrier
b_A = (x+1) Delta (alpha-rigidity: the only affine telescoping
invariant offset is the map's own +1 -- offset alpha = c is forced at
the odd step), Delta > 0 cell selection, and term positivity of the
budget increments. Twin answer: the cost model transports to 3n-1 by
design (it prices the twin's census identically); at c = -1 the
telescoping offset flips to x - 1 and the even-step budget increments
change sign, so the EXCLUSION half breaks on the twin exactly at
rho > 0, as it must. Fences: L5 untouched (a price, never a counting
closer); L118 untouched (no fixed-modulus predicate claimed decisive);
L167 untouched (no decrease certificate); no word family designed
(L575(iii) not triggered); no census re-pose (it explains and sharpens
the funded program's pricing; the pathmerge/mod-9 fence respected -- no
merged-orbit or predecessor cut used anywhere); all remainder numbers
conditional-on-survival by construction, per the door's second
amendment.

## What would upgrade this

The one-page Wald note filed and audited; the (v,B)-grid sandwich run
with its two rounding-direction DPs as the evidence leg (probe code
homes under this entry's evidence/ when it lands); the route owner's
adjudication of the transfer_matrix_import reading. Literature
anchors: tilt + meander theory is known (Iglehart; Bolthausen;
Bertoin-Doney); the published Collatz stochastic literature (Terras;
Everett; Lagarias-Weiss; Kontorovich-Sinai) prices stopping times of
random inputs, never the conditional remainder of a class census --
the exact Wald pricing identity in census currency appears new.
