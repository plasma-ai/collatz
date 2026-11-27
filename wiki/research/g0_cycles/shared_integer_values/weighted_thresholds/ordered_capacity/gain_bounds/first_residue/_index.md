---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue
desc: A nonlinear first-descent cost and exact least residues isolate the remaining variable-height valuation problem.
tags: []
sources: []
created: '2026-10-29T22:30:00Z'
updated: 2026-10-29T23:55:35Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/digit_bounds/_index|digit_bounds/]]: Exact digit margins and the finite gap left by an abc first-cost tail.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/evidence/_index|evidence/]]: Complete dyadic logarithm interval, first-run cone, source-cost tests and native controls.

***

The whole-cycle target still requires least-cycle flatness S_min and
flat unit closure exclusion F. The present local construction advances
the three-ascent auxiliary input; proving it uniformly would leave
arbitrary descent strings and unbounded run propagation unproved.

[[theory/g0_cycles/L10342_first_descent_cost_slices/_index|The first-descent cost slices]] retain the actual integer
r and the same intermediate v in 3^(a+1)r+2^(e-1)-1=2^(b+e)v and
3^(b+1)v+2^(f-1)-1=2^f W. The cost
U=2^(3b)(3^(b+1)v+1)^3/(2^(6a+6)r^10) is sufficient for V when
U<=1. Its numerator retains the literal positive unit.

The cost is safe for r>=2^b and decreases along positive source lifts.
A failure must occur at the least first-descent residue, with
r^35<2^(24b-6a-15(e-2)), e<=a+1 and 11b<50(a-e+2).
The complete a<=256 region and all a with normalized r<=4095 are
settled. [[theory/g0_cycles/L10343_uniform_first_descent_cost/_index|The uniform bound on the remaining least residues]]
is open. The two-log estimate excludes only the explicit far tail
a>=270400*T^4*max(1,log_2 r), not the variable-height middle region.

## Failed induction and retained repair

The first-cone ratio changes from 3^35/2^15>1 to 1/512 under
(a,r,b,e)=(10,3,5,5) to (11,1,5,5). Both literal descents remain
the same. Thus first-cone safety is not invariant under that zero lift.
The nonlinear U increases by 3^10/64 at a zero lift, although the
exceptional state still has U<1. Neither fact is a counterexample to
the uniform U inequality; both rule out an unproved monotone induction.

A second sufficient certificate keeps w=W/2^nu_2(W):
Q=2^[6a+15(e+f-4)]r^35w^15/2^(24b)>=1. It holds on the same two
slices; its uniform validity is open. A failure of U could still be
repaired by this odd-part certificate or by the exact valuation V.
The simultaneous positive cofactor budget and the precise unresolved
height range are stated in L10342's proof.

The infinite family that refutes a one-bit charge does not obstruct U:
for a=1,e=2,v=5,b=5 mod 6 and r=(20*2^b-1)/9,
U<(18^3/2^22)(27/128)^b<1. All constants are uniform in b.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/evidence/_index|exact evidence]] performs every finite
reduction from retained code and reads the actual native controls.
Offset-five, offset-59, negative-unit and multiplier-five rows retain
their different constants or multiplier; rational normalization does
not supply integer incidence.

[[theory/g0_cycles/L10347_conditional_first_cost_tail/_index|An explicit conditional abc tail]] proves U<1 beyond a kappa-dependent threshold and leaves its finite gap. [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/digit_bounds/_index|The exact digit margin and complete stated finite test]] are sufficient checks, not an equivalent linear digit characterization or a uniform proof.
