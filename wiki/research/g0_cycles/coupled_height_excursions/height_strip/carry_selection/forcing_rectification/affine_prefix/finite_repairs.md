---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/finite_repairs
desc: "Complete short-tail tests and explicit detached native targets with full unit residues, canonical endpoints, charges and primitive ranks."
tags: []
sources: []
created: 2026-10-28T10:45:01Z
updated: 2026-10-28T10:45:01Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/finite_repairs

***

The [[theory/g0_cycles/L7930_detached_prefix_translation/_index|prefix correction criterion]]
is applied to the retained ordinary sources. For each eligible source phase
and r-word tail of total A=a-E, test d rho(u)-n modulo 2D, with
n=2^A x_0-3^r x_k. Counts are phase-tail pairs, not distinct cycles.

| Native forcing | r=1 tests/hits | r=2 tests/hits | r=3 tests/hits |
|---|---:|---:|---:|
| 59 | 4/0 | 14/0 | 36/0 |
| 2741 | 12/0 | 55/0 | 215/0 |
| 125 | 48/0 | 179/0 | 629/0 |
| 251 | 30/0 | 134/0 | 492/0 |
| 2617 | 12/1 | 43/6 | 133/18 |
| 5063 | 10/0 | 34/1 | 105/6 |
| 4371895 | 16/0 | 50/0 | 189/0 |
| 83066005 | 16/0 | 50/0 | 189/0 |

For each of the last two sources, r=4,5,6 give 658/0,2526/0,8431/1.
Thus a short-tail failure has a concrete longer-tail repair. The
[[theory/g0_cycles/L7932_five_tail_native_completeness/_index|finite completeness refutation]]
states its exact scope. The original 59/2741 cells are empty natively;
those failures cannot refute a hypothetical ordinary unit antecedent.

## Explicit endpoints

At forcing 2617, source phase 16 starts at 31889. Keeping eight exponents
gives E=13,A=2,n=28787,m=-1 and shift -16384. The target is

    v=(2,1,3,1,1,2,1,2,2),
    y=(15505,12283,19733,7727,12899,20657,16147,25529,19801).

Its normalized data are

    alpha=(3,1,3,1,1,2,1,2,1), q=(1,0,0,0,0,0,0,0,0),
    R=(31010,12283,19733,7727,12899,20657,16147,25529,19801),
    C=(741948,283464,430431,162720,245388,451827,380742,612985,480675),
    (P_0,Q_0)=(63778,50693), D=13085, M=52451,
    N=155050, N mod D=11115, charge=-428769280.

Here U_0=D and S_0>M, as the one-tail criterion requires. Target primitive
ranks (9,15) are below (18,30). The native divisor is 5; full unit D fails.

At forcing 5063, retain five exponents, all 1. Then E=5,A=7,n=65653,
m=8, shift=512 and

    v=(1,1,1,1,1,4,3),
    y=(6649,12505,21289,34465,54229,83875,16043),
    alpha=(1,1,2,1,1,3,3), q=(1,1,1,0,0,0,1),
    R=(13298,25010,42578,34465,54229,83875,32086),
    C=(114809,174746,343127,297849,487278,771421,299409),
    (P_0,Q_0)=(12274,14017), D=1909, M=6283,
    N=5014, N mod D=1196, charge=1954816.

Target ranks (7,12) are below (14,24); again full unit D fails.

At forcing 4371895, phase 3 retains prefix (4,1,1). Here E=6,A=11,
n=17469205687,m=-40599,shift=-5196672, and

    v=(4,1,1,2,2,1,2,1,3),
    y=(7386995,1658305,4673405,9196055,7990015,7085485,12814175,10703605,18241355),
    alpha=(4,1,1,1,1,3,3,2,1), q=(2,2,2,2,3,4,2,1,0),
    R=(29547980,6633220,18693620,36784220,63920120,113367760,51256700,21407210,18241355),
    C=(665457453,126959220,229051518,848539726,1832412149,3308220784,1380483434,552656447,431979915),
    (P_0,Q_0)=(12583667,17718088), D=111389, M=150755,
    N=752836, N mod D=84502, charge=1889637860757.

Target ranks (9,17) are below (18,34). Scaling by 19 gives forcing83066005,
the same v and q, nineteen times every ordinary coordinate and charge, and
shift -98736768. The exact integer envelope is recomputed after scaling,
not obtained by multiplying its already floored entries. The unit residue
is unchanged and nonzero.

## What the checks certify

For every accepted target, the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/evidence/_index|executable evidence]] checks
all source and target equations, both complete source modes, the canonical
height bound, positivity, exact valuations, the complete inclusive envelope
from all extreme words, and binary additions through the upper zero carry
boundary. It checks both internal source endpoints and

    D(R_0-P_0)=d sum_i c_i(2^q_i-2^ell_i)-2^a U_0 != 0,
    (R_0-Q_0)-(R_0-P_0)=U_0.

It also checks disjoint ordinary components and both original primitive
rank decreases. No accepted native target has full unit D-integrality.
The source words and all parameters are retained; cached success output
is not used as evidence.
