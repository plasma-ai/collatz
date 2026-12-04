---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/neutral_insertions
title: "Modulus-specific neutral blocks and periodic tails"
desc: "The unit interval barrier and a native tail certificate separate closure from offset transfer."
tags: []
sources: []
created: 2026-10-29T19:30:00Z
updated: 2026-10-29T19:30:00Z
---

# Modulus-specific neutral blocks and periodic tails

***

For J=01 at offset d,

    J^h(y)=2d+(3/4)^h*(y-2d).

Let h be the multiplicative order of 3/4 modulo the full source divisor D.
Then J^h is the identity modulo D. Distributed insertions of these blocks
pay the old divisor by a relation specific to D, outside the universal
complement-identity hypothesis. They still owe the full edited cofactor
and literal bounded integer realization.

[[theory/models_computation/L12779_unit_cycle_modulus_above_height/_index|L12779]]
proves M<D for an ordinary nonterminal unit source with its stated
power-separation qualification. Every individually neutral inserted
block then has equal bounded integer endpoints. Deleting all of them
recovers the source maximum. Thus no such construction descends, for any
block lengths, placements or number of windings. Only jointly neutral
corrections with non-neutral constituent blocks escape this argument.

## Exact native tests

The full-D orders at the native sources 11010101 (d=13), 11100
(d=235), and 0000111111101 (d=233) are respectively 6,4,232.
All two-cut J^h placements on the first two sources are rationally capped
(28 and 10 placements); none is native integral. The smallest tested
complete maxima have the following exact whole-numerator certificates:

| Offset | Cuts | H=D_output/D | dS_output/D | Remainder modulo H | Maximum |
| --- | --- | --- | --- | --- | --- |
| 13 | 0,1 | 320448241 | 11775157370 | 239020694 | 16494031994/320448241 |
| 235 | 2,3 | 384001 | 58202873 | 218722 | 345872342/384001 |

The least positive ordinary seed of each output parity class is computed
from A*y+dS=0 modulo Q. Its full prefix cost is:

| Output source | Actual offset | Seed | Endpoint | Complete prefix maximum |
| --- | --- | --- | --- | --- |
| 13 | 13 | 2518331418 | 75720689 | 2518331418 |
| 13 | 1 | 3827920898 | 115097114 | 3827920898 |
| 235 | 235 | 1908473 | 161348 | 4294358 |
| 235 | 1 | 329387 | 27824 | 741122 |

These are parity-class seeds, not the maximum-arc canonical seeds of L9605.
Every parity and prefix value is checked and none of these four closes.

A literal J^h run starts at y=2d modulo 4^h. If y is in (0,M) and
4^h>=max(M-2d,2d), this forces y=2d, the terminal start. This excludes
all placements of J^6 at d=13 and J^232 at d=233 without expanding an
edited word. At d=235 only h=4 among positive multiples of the neutral
order can pass this run bound. Its complete possible start set below 3572 is

    214,470,726,982,1238,1494,1750,2006,2262,2518,2774,3030,3286,3542.

Follow each deterministic trajectory to cap exit or first repetition.
Only 470 is recurrent from its starting value, in {470,235}. Thus no
nonterminal positive-excess closed native output contains this J^4 run.
The claim that all eventual capped cycles from these starts have
nonpositive excess is false: 1750 has a one-step preperiod to the
positive-excess cycle below. It must not be mistaken for a recurrent start.

## Periodic-tail repair and its exact unit failure

The seed 1750 reaches 875 and then the native cycle

    875,1430,715,1190,595,1010,505.

Its word is 1010101 and maximum 1430<3572. It has a genuine source
embedding from 11100: insert J^3 at each of cuts 0,1,2, J^2 at cut 3,
K J^2 at cut 4, and K at cut 5. The output is

    01010110101011010101101010110101011,
    D_output=30872953967,
    N=-16578776280279=-537*D_output.

It starts at 1430 and displays five turns of the seven-letter cycle.
The source label 893 and the full signed defect agree: 893-1430=-537.
All positive phases and the entire new divisor are checked.

Its actual maximum-arc certificate, rotated to minimum 505, is

    U=110101, Delta=47, J=60207, h=1281, 329<h<1786.

The canonical native exponent is 55, endpoint exponent 49, and peak
(9*2^55-118440)/324 at prefix 2. The unit canonical exponent is 25,
endpoint exponent 19, and peak (9*2^25-504)/324=932066 at prefix 2.
These whole-prefix costs are retained independently of the native cycle cap.

The full tail family V_h=1J^(h-1) has

    Q=2^(2h-1), A=3^h, D_h=Q-A, S=2Q-A,
    x=dS/D_h=2d+dA/D_h, gcd(S,D_h)=1.

The formula follows by composing the displayed J iterates after the first
one branch. Coprimality follows from gcd(Q,Q-A)=1. Its positive members
have h>=3, D_3=5 and D_(h+1)=4D_h+3^h, so D_h>=5 for all of them.
Native integrality therefore requires D_h|d and is impossible at d=1.
For h=4, D_h=47 divides 235, giving exactly the native success. Repeating
the word leaves conductor 47 after cancelling the common geometric factor.
This disproves unit transfer for the entire explicit tail family.

Under M<D a bounded integer path whose whole affine map is the identity
modulo D closes automatically. This observation still requires a real
parity-class seed and every intermediate bound. Without a construction of
that path it is the same finite-graph nonemptiness obligation, not a new
selector mechanism.
