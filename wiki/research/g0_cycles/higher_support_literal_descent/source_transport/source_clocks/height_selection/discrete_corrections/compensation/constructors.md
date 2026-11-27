---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/constructors
desc: "Finite source-only height and integer-clock constructors, exact retained prime cancellation, sharp native tubes and literal controls."
tags: []
sources: []
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/constructors

***

Every source is one actual ordinary native cycle at the stated offset,
except the explicitly rational retained unit source. Native successes do
not replace the positive ordinary unit source required by L526.

## Coupled levels after block repairs

For each of(10,20,3,181),(12,20,3,1753),(14,24,3,6283), take the two
canonical primitive classes with largest rational maximum among classes
admitted at the displayed full primitive part. The source offset is its
exact reduced conductor; all source phases are then ordinary integers.
The exact six source words and offsets are retained in
evidence/assets/witnesses.json, and the source selection is regenerated.

For each source, consider all four-block reorderings at every cyclic
anchor, identify target rotations and reject the source class. None
admits in these six tests. Binary heights h in[0,1], normalized by
min h=0 rather than h_0=0, likewise give no lower target. The repair
allows heights in[0,2] and prunes only impossible adjacent exponents
before applying the full native modulus and original rank.

| Source slice and ordering | Four-block targets | Depth2 feasible heights | Admitted heights | Lower classes |
| --- | ---: | ---: | ---: | ---: |
| (10,20), first | 50 | 369 | 2 | 1 |
| (10,20), second | 95 | 548 | 3 | 2 |
| (12,20), first | 73 | 1120 | 1 | 0 |
| (12,20), second | 140 | 2844 | 1 | 0 |
| (14,24), first | 433 | 17724 | 1 | 0 |
| (14,24), second | 392 | 14832 | 3 | 1 |

The first source has native offset 5467 and starts at 421, with maximum
95135. Height(0,0,0,0,1,1,1,2,0,2) produces the literal target word
(1,1,1,2,1,1,2,1,6,4), root 757, and maximum 45431. Source carry 76201
and target carry 137017 are respectively181*421 and 181*757. The last
source has offset 1909, full native modulus 6283, and starts at 2731.
Height(1,1,1,1,1,2,2,1,2,2,1,0,0,0) yields a closed primitive 14
target through 2027 with maximum 26489 below 47249. Both examples retain
every determinant factor required by their own native forcing.

## Integer clocks and tubes

[[theory/g0_cycles/literal_compensation/L10610_integer_clock_completion/_index|The integer-clock consumer]]
uses r_next=(m*r+b*2^v2(r))/2^e and checks integrality, positivity,
the full return, normalized heights and original primitive rank.
A cap H gives x_i<=r_i<=2^H x_i; thus every seed in the finite original
phase interval is tested. An accepted trace gives full native admission
because D*r_0=b*sum W_i2^h_i. No merely integral transient is accepted.

A common rounded ray r=floor(alpha*x) is too narrow: native 347 has
no lower output at any scale. Radius9 integer coordinate corrections
repair it, and this radius is globally sharp. Native131 instead has
globally sharp lower radius 53, refuting the proposed cap 2*abs(b)=26.
The proofs and complete witnesses are respectively
[[theory/g0_cycles/literal_compensation/L10611_sharp_native_ray_obstruction/_index|L10611]] and
[[theory/g0_cycles/literal_compensation/L10612_sharp_native_fold_tube/_index|L10612]].

The source-only cap 3 results below are finite, not all-height counts.
Target classes are cyclic classes, not individual integer seeds.

| Source; rule | Seeds | Normalized closed clocks | Target classes | Lower classes |
| --- | ---: | ---: | ---: | ---: |
| 1;3x+1 | 8 | 1 | 1 | 0 |
| 5;3x-1 | 36 | 2 | 1 | 0 |
| 17;3x-1 | 120 | 7 | 1 | 0 |
| 13;5x+1 | 92 | 3 | 2 | 1 |
| 17;5x+1 | 120 | 5 | 2 | 0 |
| 181;3x+59 | 1268 | 29 | 6 | 2 |
| 217;3x+59 | 1520 | 33 | 6 | 0 |
| 19;3x+281 | 134 | 12 | 5 | 2 |
| 347;3x+5 | 2430 | 5 | 2 | 1 |
| 131;3x+13 | 918 | 4 | 4 | 3 |
| 421;3x+5467 | 2948 | 9 | 8 | 7 |
| 2731;3x+1909 | 19118 | 17 | 14 | 12 |

The negative 3x+1 cycles through-1,-5,-17 are replayed under exact
sign conjugacy to the positive 3x-1 controls. This checks algebra and
valuations, with no positive-rank conclusion from a negative orbit.
The control through 13 for 5x+1 reaches(17,43,27), maximum 43 below 83;
the reverse rank fails and is rejected. Offset59 through 181 returns,
among others,(221,361,571,443,347,275), below the original maximum 751.
Offset281, anchored at 19 on the word(1,2,3,5), returns
(25,89,137,173) from clock(25,178,274,173), with radius 35 and maximum
173 below 197. It also returns(41,101,73,125). These offset 281 tests
retain the literal control under the integer-clock formulation.

An exact rounded-ray event sweep on theta in[0,3], with r=x+floor(theta*x),
and on[0,7] for native 347, gives a lower class only for 5x+1 through 13:
theta in[4/13,26/83) yields clock(17,43,108). No lower class is found
for the other named controls in those finite intervals. The global
obstructions for native 347 and 131 rely on their separate complete
cycle censuses and all-scale interval proofs, not on these bounded sweeps.

## Retained four-phase return

For the retained rational unit word e=(1^12,2,3,7), D=2428309=13*186793.
An explicit target is

    f=(1,1,1,3,1,1,1,1,1,2,1,2,1,2,5),
    y=(131,203,311,473,179,275,419,635,959,1445,
       1087,1637,1231,1853,1393)/13,
    y_0=-13561*x_7+100198*x_11-86610*x_13-26*x_14.

Its carry 24469883=131*186793 removes the requested prime with support
four and literal closure. Its primitive period is 15 and maximum 1853/13
is below the original2188171493/2428309. It remains a conductor 13
target, the known L10593 class, not an ordinary target or a new cycle.
Four-block reorderings of the retained source give115 distinct
candidates and none cancels186793. Coupled source levels leave that
failed multiset-preserving class, as the explicit target demonstrates.
