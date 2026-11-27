---
name: theory/g2_divergence/L4564_inverse_depth_density/_proof
title: "A contracting density weight for high-depth inverse words \u2014 proof"
desc: "Complete author-recorded argument with exact hypotheses and remaining scope."
tags: []
sources: []
created: 2026-10-27T01:30:50Z
updated: 2026-10-27T01:30:50Z
---

# A contracting density weight for high-depth inverse words — proof

***

This proves [[theory/g2_divergence/L4564_inverse_depth_density/_index|the displayed claim]] at author standing.

Take W=15. Any first forward crossing from D>15 to D<=15 has a predecessor
u with depth exactly six, D(u)=18 and D(Tu)=15. Indeed
D(u)=max(3d(u),D(Tu)-2)=3d(u)>15, while an odd step gives
D(Tu)>=3(d(u)-1). Hence d(u)=6. Thus u=64q-1 with q positive odd.

Run backwards from such a root, retaining only vertices with D>15.
At a state (D,d), the inverse even edge has state (D-2,0), if it survives.
An admissible inverse odd edge has state

    (max(3d+3,D-2), d+1).

The latter exists arithmetically only when the current integer is 2 mod 3.
For a symbolic inverse word w with O odd edges, all its integer divisibility
conditions are one residue class of q modulo 3^O. This follows from the
full affine endpoint equation: its coefficient 64*2^{|w|} is a unit modulo
3^O. Relative to odd positive q, that congruence has natural density 3^{-O}.
Final integrality also implies each prefix divisibility condition: reduce
the complete numerator modulo that prefix's power of three, using that
every remaining power of two is a unit. An integral inverse odd step is
automatically odd, and inverse even steps are even. Positivity can only
remove roots from a guard class; it does not enlarge its density.

Put a=6/5, f(d)=(1+(3/2)^d)/2 and

    Phi(D,d)=a^D f(d),                 rho=425/432<1.

Then on every state D>15, D>=3d,

    Phi(even child) + Phi(odd child)/3 <= rho Phi(D,d),       (3)

omitting children whose new D is <=15. This is a density-weighted
inequality, not the sum over the actual children of a particular integer.

Here is a complete reduction of (3) to rational inequalities. Write
h=D-3d and v=(3/2)^d. If h>=5, both prospective new envelopes are D-2.
When they survive the ratio is

    25(14+3v)/(216(1+v)) <= 425/432,

because it decreases for v>=1. Killing a child only improves the bound.
If 0<=h<=4 and d>=6, replacing h by zero only raises the ratio. That
ratio is

    [2a^{-2}+(a^3/3)(1+(3/2)v)]/(1+v).

It decreases in v, since a^3/6-2a^{-2}<0, and its value at d=6 is below
rho. The remaining possible states are (D,d)=(16,4) and
(16,5),(17,5),(18,5),(19,5); direct rational substitution gives (3).
These are all cases, including dead boundary children.

Let A_N be the sum of 3^{-O(w)} over all surviving formal words of length N.
Iterating (3) and using Phi>=a^{16} gives

    A_N <= (7137/800) (425/432)^N.                           (4)

Consequently the ternary Haar measure, and the upper natural density among
odd positive q, of roots admitting arbitrarily long high-D inverse paths is
zero. The union bound at each fixed N suffices; no interchange of the two
limits is used. Finite branching then gives a finite formal inverse-word tree for
ternary-Haar almost every q. Its depth labels are the prescribed boundary
labels, not a new definition of D on the three-adic space. The same potential works with a larger threshold
3V, V>=5, by deleting more children; the prefactor becomes a^2 f(V+1).

`depth_forest_potential.py/json` checks the boundary inequalities exactly,
all (D,d) through D=200, and the exact weighted recursion through 80 levels.
The displayed case proof supplies the infinite inequality.

## Pointwise limits

First, a specified ordinary q may belong to the zero-density exceptional
set. The admissible residues are nested restrictions at the same root;
averaging them is not an argument for that root. The unweighted version of
(3) fails already at the actual boundary root 191: its two inverse children
382 and 127 have full states (16,0) and (21,7). The ratio of the sum to the
parent potential is 470036/178425>1. All these integers converge.

Second, even pointwise finiteness of every boundary inverse tree would only
control paths ALREADY KNOWN to have an exit. A forward ray which never
reaches D<=15 has no such boundary root. Thus a pointwise upgrade of (4)
would not alone prove finite future exit existence on a supplied ordinary
source. The distinction is independent of the successful finite tests.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/staggered_exits/evidence/_index|evidence owner]] identifies the finite checks and their limits.
