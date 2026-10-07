---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/loop_charge_duality
desc: |
  Open reformulation route: no T-cycle above a threshold is equivalent
  to the existence of a value function non-increasing along T-edges and
  strictly decreasing at odd points -- no well-foundedness, no uniform
  margin -- re-opening the certificate search in the one quantifier shape
  the impossibility stratum did not close, with the truncated-Bellman
  defect census as the posed experiment. Lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-29T21:11:00Z
updated: 2026-10-07T21:12:39Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/loop_charge_duality

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

***

**Status: open.**

A reformulation route. Implication direction: **equivalent** (statement
below, threshold-parametrized). Tier-0 throughout; tiers read live from
`wiki/lemmas.md`.

## The duality

For `n0 >= 3`: there is no T-cycle in `Z_{>= n0}` if and only if there
exists `W : Z_{>= n0} -> R` non-increasing along every T-edge and
strictly decreasing at every odd point. No well-foundedness is demanded
of `W`, no uniform decrease margin, no codomain restriction beyond the
reals -- the certificate direction is elementary (sum the decrements
around a putative loop), and the converse construction needs no ordinal
machinery (a two-way elementary argument, a mechanical check of both
directions on finite ranges, and forest evidence showing zero
violations of the construction on `[3, 1e6]` are reported from the
route's survey; none is retained in the tree, so these facts are
unverifiable here until the mint below retains them). The
codomain-free form matters: the equivalence never needed `R`'s
completeness, so the search space below is genuinely the stated one.

## Why this re-opens closed-looking ground

The impossibility stratum
([[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167]], tier 0,
with the bounded-read and margin-form kills recorded beside it) closed
certificate families with LOCAL reads, uniform margins, or bounded
2-adic depth. The duality's quantifier shape -- vanishing margins,
non-well-founded values, unbounded reads -- is exactly the one shape
those kills do not reach: L167's own scoping is real-valued and
margin-uniform. A measured fact, reported from the same survey and not
retained in the tree, sharpens the surviving search space: the linear
span of climb-ladder reads is EMPTY (any linear combination
`log2 x + sum c_i f_i` over the ladder's read family is infeasible --
measured by box realization on 315/320 boxes), so a surviving `W` must
be NONLINEAR in every such read family -- thresholds, records,
self-scaling reads are the open lane.

## The truncated-Bellman experiment

The constructive attack: define `W_R` by Bellman truncation at depth `R`
with an EXPLICIT defect set `E_R` (the points where truncation fails to
certify), and census `E_R` -- the falsifiable design premise is that
`E_R` concentrates on near-cycle words as `R` grows. The twin's
certifying cores (`{5, 7, 10}` and its 17-cycle) run as infeasibility
controls: `W` exists for the twin ABOVE its cycles, never through them,
so a sound census shows the controls obstructed at every `R` while the
plus side drains. The margin magnitudes are already fixed on the d2/d3
ground (the wall's recorded design law: margins `O(1/x)` -- read live
at `wiki/theory/wall/wallb/d2_d3/`), so the census's numeric floor is
known before it runs.

## Bridge obligation

The equivalence itself is unminted: the mint (statement + the two-way
argument + the forest evidence leg) is the owning program's decision, and until
it lands the route is two open problems -- its standing rests on the
bridge.
After the mint, the route's product is the re-opened certificate search
in the stated quantifier shape, with the six-fence design package
reported from the route's survey (not retained in the tree) as the
search's pre-registered kill tests.

## Posed sub-problem

Census `E_R` on `[3, 1e8]` across a ladder of depths `R`, twin controls
in-loop, concentration measured against the near-cycle word strata.
First cheap probe: the census at `R` small enough to run in minutes --
if `E_R` is already diffuse at small `R`, the design premise is dead
cheaply and says so.

## Lens

Sign-site: crumb positivity -- the odd-step decrement candidates all
trace to `log2(1 + 1/(3x)) > 0`, which IS the +1 (the twin's mirror
decrement is negative); the duality direction consuming it is the
construction, not the certificate check. Twin answer: executable -- the
twin's cores are the route's standing infeasibility controls, inside
every experiment rather than argued around.
