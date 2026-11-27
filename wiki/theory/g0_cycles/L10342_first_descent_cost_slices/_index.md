---
name: theory/g0_cycles/L10342_first_descent_cost_slices
desc: Exact first-descent residues give a complete first-run slice and an all-length bounded-cofactor slice for a nonlinear source cost.
tags: []
sources: []
id: L10342
statement: Let a,b>=1 and e>=2 be integers and let r,v be positive odd integers satisfying 3^(a+1)r+2^(e-1)-1=2^(b+e)v. Put U=2^(3b)(3^(b+1)v+1)^3/(2^(6a+6)r^10), and let C be the strict condition r^35<2^(24b-6a-15(e-2)). Then U>1 implies C; C implies e<=a+1, 11b<50(a-e+2), and r<2^b, so r is the least positive solution of its first-descent congruence modulo 2^(b+e). If a<=256 or r/3^nu_3(r)<=4095, C holds exactly at (a,r,b,e,v)=(11,1,5,5,519), and U<=1 throughout this union. When 3 does not divide r, put R=max(1,log_2 r) and T=max(ln(4a+8),10). Then b+e<67600*T^4*R; in particular C implies a<270400*T^4*R. The all-a bounded-cofactor clause consumes Bugeaud--Laurent Theorem 3 through L591. For any compatible second descent 3^(b+1)v+2^(f-1)-1=2^f W with f>=2 and W a positive even integer, U<=1 implies (3/2)^(b+nu_2(W)-2a)<=r^2. The same conclusion holds on the stated union of slices. No uniform U bound outside that union is asserted.
status: proved
tier: 0
depends_on:
- L591
created: '2026-10-29T22:30:00Z'
updated: 2026-10-29T22:37:41Z
---

# theory/g0_cycles/L10342_first_descent_cost_slices

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10342_first_descent_cost_slices/_proof|_proof]]: Exact first-descent residues give a complete first-run slice and an all-length bounded-cofactor slice for a nonlinear source cost.

***

**Standing.** Author-recorded proof, tier 0. The algebra, complete finite reductions and published logarithm specialization are retained; none has independent whole-statement verification here.

**Dependency roles.** Only the Bugeaud--Laurent part C of [[theory/g1_tower/L591_linear_forms_import_row/_index|L591's import row]] is consumed, with rational bases 3 and an explicitly stated positive or negative odd rational. The Matveev carrier and the Yu bound in that row are not premises of this proof.

The [_proof](_proof.md) separates the elementary finite-cone reduction, the effective tail, the exact logarithm interval, and the complete finite lower checks. The same integer v occurs in both descent equations. No source size cutoff is imposed in the a<=256 clause.

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/evidence/_index|exact evidence]] runs all finite reductions by default. It does not verify the published two-log theorem or prove the open uniform inequality.

## Roadmap

[[theory/g0_cycles/L10343_uniform_first_descent_cost/_index|The uniform nonlinear cost]] is a stronger sufficient supplier for the three-ascent bound. [[theory/g0_cycles/L10328_three_ascent_residue_energy/_index|The existing residue-energy reduction]] explains the terminal valuation's role; arbitrary-run propagation and the least-cycle flatness input remain open.
