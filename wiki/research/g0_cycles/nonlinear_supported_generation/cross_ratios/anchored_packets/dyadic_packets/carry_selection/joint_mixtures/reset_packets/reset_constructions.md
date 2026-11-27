---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/reset_constructions
desc: "Exact donor resets, source-first integer anchors, their successful native targets and their remaining return obligation."
tags: []
sources: []
created: 2026-10-29T00:19:34Z
updated: 2026-10-29T00:19:34Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/reset_constructions

***

## Literal identity and scope

Let $u_p$ be blocks of common odd length n starting at phases p of one
actual cyclic source. For positive $\alpha_p$ summing to 1, set
$z=\sum_p\alpha_px_p$. A literal target word t of length n and sum B is
accepted when
$$
\sum_p\alpha_p2^{A(u_p)}=2^B,\qquad
\sum_p\alpha_pC_{u_p}=C_t.
$$
Then $\beta_p=\alpha_p2^{A(u_p)-B}$ are positive and sum to 1, and
$T_t(z)=\sum_p\beta_px_{p+n}$. The identity follows by summing the
actual source equations $3^nx_p+C_{u_p}=2^{A(u_p)}x_{p+n}$.

A boundary may be reset to another positive mixture with exactly the
same scalar value. Equality of affine source-prefix maps is sufficient,
but pointwise equality on the actual periodic source is also legitimate.
One paid anchor suffices by
[[theory/g0_cycles/nonlinear_supported_generation/L9120_single_anchor_packet_integrality/_index|L9120]].
Positive endpoints do not bound a longer block's interiors; the complete
peak must be checked separately.

## Ordinary open reset

Write $P_j$ for the source prefix maps of 12122. Direct substitution gives
$12P_0-17P_1+17P_3-12P_4=0$, hence
$$
H=\frac{12P_0+19P_3+P_4}{32}
 =\frac{17P_1+2P_3+13P_4}{32}
 =\frac{2901x+1833}{2048}.
$$
The first representation has next moment 13/4, not a power of 2. The second
uses only exponent-2 phases and has moment 4. It accepts the step
$T_2(H)=(17P_2+2P_4+13P_5)/32$. The exact ordinary witness is

    source: 21371,32057,24043,36065,27049,20287
    target: 30273,22705

All exponents are exact and both target values lie below source maximum 36065.
This is an open window, not a cyclic ordinary input. Weights 18,2 in place
of 19,1 give $(1437x+913)/1024$, whose integrality fails on the entire
source residue class $x=379\bmod512$: its numerator is 256 modulo 512,
so its reduced denominator is 4.
For the displayed repair, target acceptance holds at $x=4987\bmod16384$.

## Clock-changing pointwise closure

At native offset 29, source word 112212134 has states
$11,31,61,53,47,85,71,121,49$, clock (9,17), D111389, C42251.
The weights (18,11,3)/32 on phases (0,3,8) give value 29 and moment 4.
After its literal exponent-2 step the weights are (9,11,12)/32 on
phases (1,4,0), again value 29. Resetting closes 29 to itself with clock
(1,2), which is not proportional to the source clock. This is a pointwise
identity, not a functional intertwiner. Its normalized target is 1 and its
source minimum is 11/29, so it cannot meet the nontrivial consumer. Prime 29
is absent from the source states, so support is not paid.

## A complete one-step native reset target

At native offset 499, let source $w=1111312123$ have states
$7085,10877,16565,25097,37895,14273,21659,16369,24803,18727$.
The target of
[[theory/g0_cycles/nonlinear_supported_generation/L9119_joint_swap_phase_packets/_index|L9119's joint construction]]
has word 1131113212 and states
$12085,18377,27815,10493,15989,24233,36599,13787,10465,15947$.
Their full conductor is 6487. At target phase i, these positive mixtures
give both its value and its required one-step moment:

| i | Source phases | Numerators | Denominator |
| --- | --- | --- | ---: |
| 0 | 0,2 | 112,125 | 237 |
| 1 | 0,3 | 560,941 | 1501 |
| 2 | 4,9 | 284,315 | 599 |
| 3 | 0,1 | 8,71 | 79 |
| 4 | 0,2 | 24,371 | 395 |
| 5 | 0,3 | 72,1429 | 1501 |
| 6 | 4,9 | 1117,81 | 1198 |
| 7 | 0,2,9 | 1312,1058,1185 | 3555 |
| 8 | 0,1 | 103,845 | 948 |
| 9 | 0,2,9 | 502,1868,1185 | 3555 |

Every denominator is prime to 6487. Evolved mixtures meet the next row's
scalar exactly. Every target phase is strictly inside the source hull,
so the complete maximum drops 37895 to 36599. The target was specified
before solving this table; it is a certificate, not a universal selector.
The normalized source class is 499, not 1, and its target support is unpaid.

For this fixed pair, an exact pair/triple solver allowing arbitrary
target windings finds minimum largest packet length 9 over
$\mathbb Z[1/6]$, and 1 over denominators prime to 6487. For the native-5
pair with source 11113111122412122 (minimum 347, maximum 3397) and target
11111211212321115 (minimum 187, maximum 2773), the corresponding minima
are 13 and 11. Even unrestricted rational positive coefficients, after a
separate anchor payment, still need 11 for this pair. These minima concern
these specified pairs, not all targets. The solver retains rank-two
affine-lattice feasibility, not just unique full-rank solutions.

## Source-first anchors

A constructor enumerates positive pair/triple weights with denominators
2,3,4,6,8,12,16 in that order, phase tuples in lexicographic order, then
positive numerator compositions. It keeps distinct odd integer means
different from source states, and traces their actual native orbits.
The trace ends on leaving its finite permitted interval or repeating a
state, so there is no iteration cap. This traces selected anchors only.

For a one-step target exponent b, real feasibility is the exact slice
$(z,2^b)\in\operatorname{conv}\{(x_j,2^{a_j})\}$. Rational positive
pair/triple representations are solved exactly. This real convex statement
does not alone pay their denominators. Once z is odd integral its literal
future is unique; changing representations cannot redirect that orbit.

On the native-499 source above, the 81st tested anchor is
$(x_0+x_1+x_3)/3=14353$. Its discovered cycle is

    14353,21779,16459,12469,18953,28679,10817,16475,12481,18971

with word 1221131212. Every step has a positive reset representation and
the maximum drops 37895 to 28679. The initial denominator 3 pays closed
3x+1 integrality conditionally on an ordinary source. Here the normalized
class remains 499. Among the new primes absent from the whole source are
29,31,37. The functional extension of this anchor is
[[theory/g0_cycles/nonlinear_supported_generation/L9122_padded_triadic_packet_descent/_index|L9122]].

On the higher native-5 source above, the 142nd anchor
$(2x_4+x_{15})/3=1389$ follows 1389,1043,1567,2353,883 and enters the
17-cycle through 187. Requiring all interior states above source minimum
347 would discard this legitimate coarse possibility. Positivity and the
strict upper bound suffice for interiors; a useful periodic target must
still meet the source hull at its chosen boundaries. On the terminal
native-5 and native-13 sources, respectively 1155 and 86 selected anchors
supply no such target. The complete obstruction is
[[theory/g0_cycles/nonlinear_supported_generation/L9123_native_convex_return_obstruction/_index|L9123]],
not an extrapolation from this dictionary.

The return theorem for every ordinary class-1 source is open. Native
successes, ordinary open realizations, extra denominators, and positive
scalar resets each leave that input unproved.
