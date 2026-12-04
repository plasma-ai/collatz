---
name: theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction
title: "L10115: A finite zero-exit reduction with two open boundary states"
desc: "Two rational-control signatures coalesce on ordinary inputs; a complete finite return component descends to two explicitly unhandled boundary states."
tags: []
sources: []
id: L10115
statement: "In cell (delta,d)=(3,5), let S(l,a) denote the pair (u,8^l*u-a) of positive ordinary integers, with physical numerator n=14U-5 and permitted exact exponents e=1 modulo three. Two infinite permitted paths from S(1,40) or S(2,855) eventually coincide at equal clock. Put C={(4,5820),(5,18970),(5,19255),(5,21370),(6,101175),(6,102695),(6,110375),(6,110780),(6,151740),(7,766140),(7,771840),(7,1214095)} and B={(8,6400640),(8,10394775)}. Every pair of infinite permitted paths from a state in C either eventually coalesces or reaches B after finitely many equal-clock rows. The complete covers have strict descent of the positive integer rank 2^l*u on each transition internal to C. For two infinite permitted paths from S(4,0), remove their finite common exponent-one coast and call the resulting odd low input w. Then w=873 modulo 131072, and five further equal-clock rows reach S(8,6400640) with low value (243w+50005)/131072. No exclusion of either boundary state or of all zero-offset states is asserted."
status: proved
tier: 0
depends_on: ["L2758", "L2766", "L10112", "L10113"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T12:14:26Z
---

# L10115: A finite zero-exit reduction with two open boundary states

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction/_proof|_proof]]: Full ordinary input partitions, two contracting rational-control loops, and a finite component with explicit external exits.

[[theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction/evidence/_index|evidence/]]: Exact replay of 644 covering cylinders, guarded internal descent, the level-four source reduction and 24 nonexhaustive boundary-return tests.

***

The [proof](_proof.md) uses 644 disjoint input cylinders across fifteen
complete covers. The recurrent branches at S(1,40) and S(2,855) preserve
actual denominator-13 rational cycles; their exclusion uses ordinary
integer inputs and the exact branch domains.

The finite component's two external states remain open. Its internal
rank does not control an excursion leaving that component. The retained
24 boundary returns are counterexample tests of a proposed extension,
not a complete return cover.

**Dependency roles.**
[[theory/g0_cycles/shifted_gcd/L2758_pair_terminal_families/_index|L2758 supplies exact coalescence offsets and the ordinary odd-zero obstruction]].
[[theory/g0_cycles/shifted_gcd/L2766_coalescing_sibling_closure/_index|L2766 supplies the held coalescing consumers and their sibling lifts]].
[[theory/g0_cycles/shifted_gcd/L10112_residual_coalescence/_index|L10112 supplies the additional consumer S(2,60)]].
[[theory/g0_cycles/shifted_gcd/L10113_zero_offset_tail/_index|L10113 removes the unbounded first-valuation tail at S(4,0)]].

**Standing.** Author-recorded, tier 0. The physical-row replay is an author
check, not an independent examination. No Lean warrant is claimed.

## Roadmap

The stated reduction is complete. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|ordinary return argument]]
retains the separate zero-offset levels 6 and 8 and the unrestricted
cyclic divisor. The universal boundary-return rank extension is refuted
by [[theory/g0_cycles/shifted_gcd/L10117_universal_boundary_rank/_index|an exact increasing original-source return]];
the present complete finite reductions remain valid.
