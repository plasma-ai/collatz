---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/sum_repairs
desc: "Exact cyclic seams and global correction minima distinguish native repairs from a unit supplier."
tags: []
sources: []
created: 2026-10-28T16:58:29Z
updated: 2026-10-28T16:58:29Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/sum_repairs

***

Use the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/_index|source notation]], first with constant multiplier
3 and actual forcing d. Write L(R)_i=2^alpha_i R_next-3R_i and
F_i=1+2^H_i, so L(S)=dF. A positive ordinary periodic two-row split
R+C=S requires

    2^q_i+2^r_i=1+2^H_i, hence {q_i,r_i}={0,H_i}.

At H_i=0 both heights are zero. Require both physical words to be
positive. The periodic seam has root R_0=dN(q)/D. For the exchanged
seam, use q_t=r_0,r_t=q_0 and solve instead

    R_0=(2^a S_0-dN(q))/M, R_t=S_0-R_0.

This tests the two different full seams on the same exact returned S.

| forcing / multipliers | (t,a) | ordinary periodic orientations | ordinary exchanged orientations |
|---|---|---:|---:|
| 59, constant 3 | (3,5) | 0 | 2 |
| 2617, constant 3 | (9,15) | 0 | 2 |
| 2741, constant 3 | (9,17) | 0 | 2 |
| 5063, constant 3 | (7,12) | 0 | 2 |
| 4371895, constant 3 | (9,17) | 0 | 8 |
| 1, repeated (9,1,3,3,3) | (5,8) | 0 | 2 |

The unit-scale rational 59 and 2741 sources have zero ordinary
orientations at either seam, despite their ordinary S. The counts
include all orientations, not just those of the original source.

The scheduled unit source has

    e=(1,1,1,1,2,2,3,1,3,1),
    x=(17,77,39,59,89,67,151,19,29,11),
    alpha=(2,2,1,1,2), H=(2,1,1,1,3),
    S=(135,305,77,117,177), U=(1,3,1,1,1), D=13, M=499.

Its only legal periodic conservative orientations are q=0 and q=H,
with roots 439/13 and 1316/13. Its two exchanged roots are 68,67.
The whole half cell nevertheless has three ordinary targets. Rescaling
the source by (3,1,3,3,3) makes all multipliers 3 but changes the
forcing to (1,3,3,3,3); it is not a constant-3 unit source.

## Scalar and constant-shift repairs

The [[theory/g0_cycles/L7937_two_power_scalar_rigidity/_index|scalar lemma]]
shows that nonconstant H with max H>=2 admits only dyadic dilation,
which divides back to the same conservative split. The exception
H={0,1}, b=3*2^s is real. This is not a nonlinear obstruction.

For constant multiplier 3 and t<a<2t, alpha contains both an exponent
1 and an exponent at least 2. Any constant integer shift B that
allows a native two-row split must satisfy d|B: the alpha=1 edge
gives coefficient 2-3=-1 modulo d. Write B=d*k. The exact positive
forcing inequalities give the complete bounds

    k>=max_(alpha_i>=2)(floor(-(1+2^H_i)/(2^alpha_i-3))+1),
    k<=min_(alpha_i=1)2^H_i.

At 59 the range is -2..2, with two-power candidates -1,0,1; the
extra candidates force a zero physical exponent. At 2741 the range
is 0..1 with only candidate 0. Both unit-scale rational fixtures have
the same ranges. The other complete ranges are in
[[theory/g0_cycles/L7939_returned_sum_correction_minima/_proof|L7939's proof]].
No constant-shift candidate supplies two ordinary periodic rows.

## Phase-dependent repair

For any periodic integer vector b, the exact changed forcing is

    d(2^q_i+2^r_i)=d(1+2^H_i)+2^alpha_i b_next-3b_i.

At 2617 a unique unordered minimum pair is

    R=(49100,19721,30890,48952,41948,68156,53734,83218,31861),
    C=(19733,7727,12899,20657,16147,25529,19801,31010,12283),
    b=(354,787,-128,-192,-144,-216,-162,-243,236).

Its words are (1,2,3,1,1,1,1,2,3) and (3,1,1,2,1,2,2,2,1).
Both have primitive ranks (9,15) and unit denominator 2617. The
exact minimum max|b| is 787.

At 5063 the minimizer is

    R=C=(13298,25010,42578,34465,54229,83875,32086),
    b=(305,2989,7015,6527,7259,8357,2501).

Its word is (1,1,1,1,1,4,3), primitive ranks (7,12), unit
denominator 83. The exact minimum is 8357, or 137/83 times d.

At 4371895 it is

    R=C=(26532880,18693620,18392110,31960060,7085485,
         12814175,21407210,36482710,59095960),
    b=(21557965,20653435,20954945,33618365,6030200,
       9045300,13567950,24723820,41457625).

The word (1,1,2,2,1,2,1,3,4) has ranks (9,17), unit denominator
29. The minimum is 41457625, or 275/29 times d. Thus a bound by
one forcing unit fails on inhabited native cells.

For the scheduled unit source, use R=(47,106,27,41,62), C=2R
and b=(6,13,4,6,9). Both rows have odd cores (47,53,27,41,31),
word (3,1,1,2,1) and ranks (5,8), strictly below (10,16).
The global minimum is 13, disproving a bound by one when constant
multiplier 3 is omitted. The general finite reduction establishing
all these exact minima, including noncanonical dyadic scales, is
[[theory/g0_cycles/L7939_returned_sum_correction_minima/_proof|proved with L7939]].

The correction removes the conservative restriction on these controls;
it does not establish unit-source nonemptiness. At a genuinely ordinary
unit source, unrestricted b is equivalent to target existence, since
one target gives R=C and b=2R-S. A source-conditioned bound or selection
still needs proof. [[theory/g0_cycles/L7938_unit_midpoint_drift/_index|The midpoint family]]
rules out the tested local rounding shortcut while leaving global
selection from both exact returns open.

**Verification.** Author-recorded finite results; the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/evidence/_index|exact executable evidence]] solves
all cyclic equations and recomputes the complete finite domains. No
ordinary constant-3 unit closed source is asserted by these controls.
