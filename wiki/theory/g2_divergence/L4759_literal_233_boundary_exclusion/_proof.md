---
name: theory/g2_divergence/L4759_literal_233_boundary_exclusion/_proof
title: "Proof of the complete literal 233 exclusion"
desc: "All fifteen eligible canonical coefficients have fixed dyadic exit residues throughout their infinite progressions."
tags: []
sources: []
created: 2026-10-27T14:50:51Z
updated: 2026-10-27T14:50:51Z
---

# Proof of the complete literal 233 exclusion

***

By [[theory/g2_divergence/L4758_canonical_boundary_coefficient/_index|L4758, every literal boundary has its unique coefficient in the finite least-residue cycle]].
Use its definitions of t,o,E,Q,C,R,Y.

Here (t,o,E,Q)=(11,8,5668,4513). The coefficient cycle has length 47.
Exactly fifteen cycle entries satisfy 0<C<Q and 4|C. For n=n0+47j,
j>=0, put sigma=v2(C)+5. Since v2(3^(8*47)-1)=5, the endpoint residue
modulo 2^sigma is fixed throughout that entire progression.

The following is the complete table, not a sampling of coefficients:

| n0 | C | sigma | Y mod 2^sigma | accepted future |
| ---: | ---: | ---: | ---: | --- |
| 5 | 1644 | 7 | 72 | 0 |
| 7 | 4088 | 8 | 84 | 0 |
| 8 | 1712 | 9 | 268 | 0 |
| 14 | 2872 | 8 | 148 | 0 |
| 16 | 1256 | 8 | 68 | 0 |
| 21 | 428 | 7 | 8 | 0 |
| 22 | 3288 | 8 | 52 | 0 |
| 25 | 3424 | 10 | 444 | 3, word 2 |
| 33 | 2512 | 9 | 44 | 0 |
| 37 | 2044 | 7 | 88 | 0 |
| 38 | 856 | 8 | 180 | 0 |
| 40 | 2436 | 7 | 96 | outside D |
| 44 | 1436 | 7 | 120 | 0 |
| 45 | 4452 | 7 | 64 | outside D |
| 46 | 628 | 7 | 80 | outside D |

The residue 444 goes under f_2 to 116 modulo 128, then under f_2 to
3 modulo 16, so exactly the first 2-block is accepted. Each other eligible
row exits on its first block; the three outside-D rows are not endpoints.
The table therefore proves fut(Y)<=3 for every literal boundary with
greedy past exactly (233)^n. The only positive-future row has n>=25 and
Y>16, so fut(Y)<b(Y)+1. No such state is a full boundary hit.

This is an all-n, all-C theorem for this exact chronological past. It does
not claim the same theorem for its rotations, other primitive periods or
general H2 histories. It is a subfamily exclusion and does not prove L528.

## Complete-cycle certificate and verification

Start C_0=5668 modulo 4513 and iterate C_(j+1)=2^(-11)C_j modulo
4513. Direct modular multiplication returns to C_0 first at j=47.
Testing all 47 entries for a positive multiple of four gives exactly the
fifteen rows above. These finite operations and every exit are recomputed
by [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/evidence/_index|the exact certificate]], which also checks
101 ordinary parameters in each progression. Completeness follows from
the cycle, and uniformity follows from
v_2(3^(8*47)-1)=5; the 101 replays are only consistency checks.
The underlying canonical argument's signed and quinary controls remain
in force. The residue computation uses the specific plus sign and base
three; no universal real-convergence exclusion is used.

This is an author-recorded proof of [[theory/g2_divergence/L4759_literal_233_boundary_exclusion/_index|L4759]], with no
independent examination or Lean verification.
