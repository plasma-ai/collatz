---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/pd_language
title: "Positive Haar mass of formal shallow-pd returns"
desc: "A union bound and recurrence give formal H2 language of full binary exponential entropy, leaving the ordinary divergent source essential."
tags: []
sources: []
created: 2026-10-27T14:50:51Z
updated: 2026-10-27T14:50:51Z
---

# Positive Haar mass of formal shallow-pd returns

***

**Standing.** Author-recorded Haar-measure and recurrence argument.
The conclusion is about formal 2-adic language; it asserts no ordinary
integer counterexample and no positive measure of real divergence.

Here pd means that every future depth v_t satisfies
v_t<=v_0+floor(2t/3). Formal H2 with bound V means infinitely many pd
anchors of depth at most V. Haar measure is normalized to one on Z_2.

The unrestricted H2/pd predicate alone does not give marginal entropy saving on the 2-adic parity language.

On Z_2, the shortcut branches in z=x+1 are z->3z/2 for z even and
z->(z+1)/2 for z odd. Each parity branch sends its conditional Haar measure
bijectively to Haar measure. Conditional on v2(z0)=2, the depths at times
0,1,2 are 2,1,0; after the next step z3 is Haar: if z0=4(2u+1), then
z3=9u+5. Every later marginal is Haar too.

A pd-cone violation at t>=3 requires depth at least
2+floor(2t/3)+1. Without any independence assumption, the union bound gives

```text
Pr(some violation | initial depth 2)
 <= sum_(t>=3) 2^(-3-floor(2t/3))
 = (1/8)*(5/6)=5/48.
```

The measurable set of pd points of depth two therefore has Haar mass at
least (1/8)*(43/48)=43/384. Poincare recurrence for this finite invariant
measure makes almost every point of that set return to it infinitely often.
Those points satisfy formal H2 with V=2. Thus the 2-adic H2 set has
positive Haar mass, and its length-L parity language has at least
(43/384)*2^L cylinders: full binary exponential entropy.

This neither supplies a divergent ordinary positive integer nor asserts
positive Haar mass for divergence. It identifies the missing input: an
unrestricted consumer must also use the real divergent trajectory and one
ordinary source. Local pd cones alone do not supply the entropy budget.
Neither JG nor any different joint arithmetic estimate is refuted.

The same marginal computation holds in the signed transformed coordinates
for 3x-1 and 5x+1: the even-z multiplier may be any odd base, with odd-z
map (z+sign)/2. Agreement is expected for a language statement, not an
exclusion. Exact enumeration at 18 input bits through cone time 9 gives
30625/32768 conditioned survivors in each of the three cases, consistent
with the proved bound. Their literal ordinary controls are separately
replayed above.

**Remaining coverage input.** The H2-only entropy bridge is false on the symbolic space.
Repair requires the real divergent trajectory, sparse shallow-pd locations,
and ordinary source, or a full joint arithmetic consumer. None is supplied
here. Together with L4753, this keeps the coverage cost visible while the
power instrument is developed.

Each length-L parity cylinder has Haar mass 2^(-L): each branch is a
bijective affine map from one parity class onto Z_2, and inducting on L
gives a unique residue modulo 2^L per itinerary. Applying this to the
recurrent subset of mass at least 43/384 justifies the language count.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/evidence/_index|finite cone checks]] verify the stated
18-bit census with exact arithmetic. They are consistency checks of
the proved infinite union bound and recurrence argument. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/h2_coverage|ordinary-source coverage problem]] remains open.
