---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/composition
desc: "Complete entrance composition preserves exact branches and both carry seams; a sign change of its return defect need not give a fixed point."
tags: []
sources: []
created: 2026-10-28T04:55:18Z
updated: 2026-10-28T04:55:18Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/composition

***

Use the unit-normalized source P,Q,S,U and actual positive odd forcing f.
For ordinary actual phases fP and fQ, an integer target is transported by

```text
R_(i+1)=(3R_i+f*2^v2(R_i))/2^alpha_i,
0<R_i<f*S_i,  v2(R_i)<=H_i.
```

Reject a nonintegral division or height violation; accept only the exact
t-return R_t=R_0. The [[theory/g0_cycles/L2715_exact_literal_branch_cylinder/_index|branch cylinder theorem]] decides every
fixed local height branch. Maximal source-zero blocks are compressed by
[[theory/g0_cycles/L2713_zero_block_carry_transfer/_index|the exact zero-block lattice]],
with all intermediate and terminal valuations retained. Enumerating all
integer entrances at a cut therefore gives the complete partial return,
not a replay of previously supplied targets.

For k=R-fP=A*U+eta, 0<=eta<abs(U), and open return defect
delta=R_t-R_0, direct subtraction gives

```text
(A_t+A_0+f)*U_0 = eta_t-eta_0-delta.
```

At exact return, periodic eta and A_t=-A_0-f follow by Euclidean division.
The return also gives D*R_0=f*N(q). At f=1 this is the full target
conductor. Its ordinary reference and integer U are the actual inputs of
the correction; neither can be replaced by a rounded surrogate.

## Complete retained strips

Each cut minimizes S over the source half. The source words come from
the enclosing exact evidence assets and L2113's two source inputs.

| Source | Entrance integers | Complete returns | Fixed states |
|---|---:|---:|---:|
| forcing47 | 534 | 15 | 7 |
| forcing2617 | 26660 | 74 | 16 |
| corridor233 | 4388 | 35 | 12 |
| projection233 | 10002 | 208 | 26 |
| closure2617 | 19604 | 122 | 46 |
| empty2483 | 111599 | 2 | 0 |
| empty6511 | 42338 | 2 | 0 |
| empty125 | 10520 | 2 | 0 |
| empty251 | 12312 | 4 | 0 |

All 107 fixed states agree with an independent complete legal-height
enumeration. They satisfy both carry seams and every inverse phase.

The empty sources retain full unit U and minimum above one in unit
normalization, but not ordinary unit S or global leastness. In empty2483
the only return pair is 53317 <-> 58283; in empty6511 it is
17914 <-> 24425; in empty125 it is 5198 <-> 5323. The return defects
have both signs without a fixed state. Empty251 has adjacent surviving
entrances 6031 -> 6533 and 6282 -> 5780, with defects +502 and -502.
Discrete sign bracketing is therefore not a forcing-uniform supplier.

## Operation premise controls

| Control | Unit S denominator | Unit U denominator | Unit P denominator |
|---|---:|---:|---:|
| den11 | 1 | 11 | 11 |
| den24917 | 1 | 24917 | 24917 |
| den1753 | 1 | 1753 | 1753 |
| forcing59 | 1 | 59 | 59 |
| forcing2741 | 1 | 2741 | 2741 |
| W1016 | 6487 | 1 | 6487 |
| W2337 | 43295774645 | 1 | 43295774645 |
| L1077 | 84997 | 439291 | 37338417127 |

The first five lack the integer-U remainder lattice; W1016/W2337 lack
an ordinary unit reference. Actual-forcing scaling supplies an ordinary
reference but keeps that forcing in every edge. L1078 has only a local
pair: its proposed endpoints 75 and 193 at length 4 and total 5 require
numerator 101, outside the exact set {65,73,85,103}. The branch decision
does not fill this gap by interpolation.

This complete operation is usable on an admitted source. Its universal
acceptance remains open; no control in the table supplies an ordinary
counterexample to that implication.
