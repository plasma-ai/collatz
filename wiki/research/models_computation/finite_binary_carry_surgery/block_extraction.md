---
name: research/models_computation/finite_binary_carry_surgery/block_extraction
title: "Source blocks that pay integrality and full height"
desc: "Rotation defects and terminal bridges give conditional integer maximum descent, while full-divisor transfer need not preserve type ratio."
tags: []
sources: []
created: 2026-10-27T16:00:49Z
updated: 2026-10-27T16:00:49Z
---

# Source blocks that pay integrality and full height

***
Write T_s for n/2 on even n and (3n+s)/2 on odd n, with positive odd s.
For a binary word u of type (l,h), set A=3^h, Q=2^l, N=N_u,
D=Q-A and E=2h-l. Its fixed candidate is s N/D. These constructions
use a complete integer source and produce only final positive integer
cycles at the same s. The unit target uses s=1.

## Rotation blocks and cancelling defects

[[theory/models_computation/L5216_contracting_block_extraction/_index|L5216 proves]]
that a concatenation of equal-type blocks transfers integrality to u when
their defects relative to rotations of u sum to zero modulo D and the
rotation coefficient Lambda is a unit modulo D. If an intact rotation
has the smallest actual block fixed point, and the block fixed points
differ, its source entry is a strict convex average above that minimum.
All phases of the intact block then exceed the corresponding u phases,
including a phase at the maximum of u. Extracting u strictly lowers the
complete maximum. The proof supplies both arithmetic and full height.

In the exact rotation case, all defects vanish. If all selected rotation
fixed points coincide, the concatenation simply repeats the same cycle and
its maximum is unchanged. If some differ, the height inequality is strict.
This is consistent with
[[theory/models_computation/L5206_full_copy_height_obstruction/_index|the forward complete-copy obstruction]]:
forming the concatenation cannot lower the base maximum; extraction uses
the reverse direction.

Coprimality of Lambda cannot be omitted. For u=00111 and
w=u rho_2(u)=0011111100, D=5 and Lambda=0 modulo 5. At offset 59 the
source is the integer cycle

    532,266,133,229,373,589,913,1399,2128,1064,

while u still has denominator 5, with maximum 4484/5. There is no
integer output at that offset under the unqualified extraction rule.

Opposite adjacent swaps give a genuine defect extension. Take

    u=11010, N_u=23, D=5,
    v_0=11010, v_1=11001, v_2=01110.

The modified blocks have defects +8 and -8 relative to rotations 0 and
4 of u. Their actual numerators are 23,31,38, and Lambda=4 modulo 5.
Thus v_0 is an intact minimum block. At offset 13085 the source is

    82463,130237,201898,100949,157966,
    78983,125017,194068,97034,48517,
    79318,39659,66031,105589,164926,

and the output is

    60191,96829,151786,75893,120382.

Its maximum is 151786<201898. The output u^3 has the same excess as
the source. Enumerating heavy base necklaces through length nine, with an
intact minimum phase and opposite single adjacent swaps in two rotations,
gives 574 candidate pairs; 545 meet the full transfer and height conditions.
Every accepted pair is decoded at the source's reduced clearing offset.
These are native-offset calibrations, not unit sources.

## Nonproportional extraction across a terminal bridge

[[theory/models_computation/L5217_terminal_bridge_extraction/_index|L5217 gives]]
a second exact class. For w=u^q(10)^r, its closure numerator is

    N_w=3^r*((Q^q-A^q)/D)*N + Q^q*(4^r-3^r).

If D divides 4^r-3^r and q is prime to D, source integrality transfers
through the unit coefficient 3^r q A^(q-1) modulo D. Rotating u to its
maximum x and checking the actual first bridge peak pays full height.
That peak exceeds x for all sufficiently large q. Emitting u^q removes
the bridge while preserving total excess.

For u=00111, q=7 and r=4, the source has type (43,25), raw divisor
7948804412765, and transfer coefficient 3 modulo the base divisor 5.
At unchanged offset 7948804412765 its maximum is 146216176253242;
the base maximum is 120821827074028. The source type is primitive as a
pair, and its determinant against the base type (5,3) is 4.

Even at the level of bare types, 5 divides 2^13-3^7=6005 while the
determinant against (5,3) is 4. Thus full divisor containment does not
force proportional types. The
[[theory/models_computation/L5211_cycle_transfer_modulus/_index|common-divisor theorem]]
permits this: 5 divides both 2^4-1 and 3^4-1. It is not a theorem that
every source-dependent changed numerator uses only a common divisor.

## Scope and next link

The [[research/models_computation/finite_binary_carry_surgery/source_row_reassembly|complete factor test]]
exhausts every possible integral extraction of an intact source arc by a
proved dyadic bound. It fails on some offset sources that have smaller
heavy cycles; modified interiors or other row reconstruction are therefore
substantive enlargements. The
[[research/models_computation/finite_binary_carry_surgery/offset_calibration|least-offset controls]]
exclude any transported supplier whose full hypotheses they satisfy.

Neither restriction proves that a unit source cannot force a special
decomposition, cancellation, or another simultaneous edit. The open link
is still a source-dependent choice that gives both the entire closure
congruence and every final phase cap. Arbitrary blocks do not automatically
have cancelling defects or an intact minimum block.

The four native controls also delimit the argument. The positive 3x-1
cycles have expanding complete word multipliers, and their terminal fixed
point has positive excess. For 5x+1, 10 has multiplier 5/4 and its
nonterminal period-7 controls have excess -1. The literal plus-three
contracting and positive-excess hypotheses cannot be applied to both maps.

From the repository root, the [common evidence entry](evidence/main.py)
checks 2457 rotation pairs (2434 strict), 1079 deterministic multiblock
comparisons, all 574 prescribed defect pairs, the bridge, the nonunit
failure and the literal finite boundaries. General implications use the
written proofs, not extrapolation from those checks.
