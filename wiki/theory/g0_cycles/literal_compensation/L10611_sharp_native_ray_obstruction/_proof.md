---
name: theory/g0_cycles/literal_compensation/L10611_sharp_native_ray_obstruction/_proof
desc: "The native 3x+5 source through 347 has sharp integer source-ray tube radius 9 for any lower same-count literal return."
tags: []
sources: []
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# theory/g0_cycles/literal_compensation/L10611_sharp_native_ray_obstruction/_proof

***

The source phases are

    x=(347,523,787,1183,1777,667,1003,1507,2263,
       3397,2549,1913,359,541,407,613,461).

A complete finite lower-cycle census starts each positive odd integer
below 3397, follows at most17 accelerated3x+5 steps, and retains only
closed17-step cycles of total 27 whose every phase is below 3397. It
finds precisely the class through 187. Since gcd(17,27)=1, no proper
repetition can have the presented counts, so this is complete for lower
rank, not merely for a height family. The evidence recomputes this
census independently of L10603's corresponding classification.

For each target rotation, integrate f-e and normalize its minimum to0.
This is the unique compatible height vector up to adding a constant.
Its clock is r_i=2^h_i y_i. Every other integral clock for the alignment
is 2^q r with q>=0. L10610 supplies the exact minimum radius and shows
that scaling cannot reduce it. The17 normalized minima, in target
rotations starting with 187, are

    12,9,14,17,29,22,17,50,118,93,127,100,80,127,70,74,34.

The minimizing alignment starts at 283. Its certificate is

    h=(2,2,2,2,2,1,1,1,2,2,2,3,1,1,0,0,3),
    r=(1132,1708,2572,3868,5812,2182,3278,4922,7388,
       11092,8324,6248,1174,1766,1327,1993,1496),
    y=(283,427,643,967,1453,1091,1639,2461,1847,
       2773,2081,781,587,883,1327,1993,187).

At radius 9 the alpha interval is [5803/1777,1506/461). The point209/64
gives integer corrections

    (-1,1,2,5,9,4,3,1,-2,-1,0,1,2,0,-2,-8,-9).

Every target phase is positive odd, the rows with forcing 5 and the
seam hold, and the rank drops from(17,3397) to(17,2773). Radius0 fails
for all alignments and all scales, proving the rounded-ray obstruction.

Separately, the source-only cap 3 search of L10610 visits2430 integer
seeds from 347 through 2776. It finds25 complete traces,8 closed clocks,
and 5 normalized closed clocks. Three are source rotations and two are
alignments of the lower class; the best radius is 9. This search takes
only the source and cap, not the target. The saved witness and a
separate scalar replay verify every adjacent equation and closure.
No analogous nonemptiness theorem for unit forcing is asserted.
