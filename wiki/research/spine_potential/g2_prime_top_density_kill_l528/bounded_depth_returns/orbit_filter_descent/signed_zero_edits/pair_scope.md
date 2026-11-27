---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/signed_zero_edits/pair_scope
title: "Affine pair coordinates and joining clocks"
desc: "Exact comparison identities do not turn arbitrary joins into zero walk states or fixed exit alignments."
tags: []
sources: []
created: 2026-10-28T06:49:18Z
updated: 2026-10-28T06:49:18Z
---

# Affine pair coordinates and joining clocks

***

For x=3^i y+s with i integral and s in Z[1/3], residues of s modulo2
are defined. The four shortcut updates are

| s parity | y parity | new i | new s |
|---|---|---|---|
| even | even | i | s/2 |
| even | odd | i | (3s+1-3^i)/2 |
| odd | even | i+1 | (3s+1)/2 |
| odd | odd | i-1 | (3s-3^i)/6 |

Thus i_t-i_0=O_x(t)-O_y(t). Equality of integer states requires
s=(1-3^i)y; the walk state (0,0) is sufficient but not necessary.
The actual pair (464,51,0,413) passes through (232,77,-1,619/3) and
meets at (116,116,-2,928/9). Arbitrarily large such meetings arise
from x=4z, y=(4z-5)/9, z=8 modulo9, with words00 and11.

Fixed post-exit clocks do not exhaust joins. The Mersenne sources7 and3
have exits26 and8; their equally clocked exit trajectories never coincide
and eventually occupy opposite phases of1,2. Nevertheless T^7(7)=T(3)=5.
No special necessity theorem for a restricted Mersenne walk follows from
the general pair identity.

With finite positive input height H_x(t)->R, the exact criterion is

    log x_t-i_t log3 = log P_y(t)+log H_x(t)-i_0 log3.

The left side tending to positive infinity makes the positive ordinary
output divergent. The converse consumes the same finite-height premise
for y. A nondivergent positive output is eventually periodic with multiplier
tending to zero, so the left side tends to negative infinity. No condition
i_t->infinity is required. A divergent H1 output still fails the H2 supplier.
Joining is sufficient for H2 transfer, not a necessary condition proved here.

Finite disagreement frequencies do not establish independence for one
hypothetical integer orbit or exclude all common-endpoint constructions.
For the quinary control, native odd-run depth is v2(3x+1), not v2(x+1):
7,18,9,23 is the actual first path, not a three-odd-step ladder to124.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/signed_zero_edits/evidence/_index|exact pair evidence]] checks the branch
identities and replays these witnesses. The identity is algebraic;
24,000 tested pairs do not supply an infinite statistical theorem.
