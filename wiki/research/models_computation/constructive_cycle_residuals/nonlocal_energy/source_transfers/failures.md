---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/failures
desc: "Exact local gcd and relative-window failures, their source witnesses and surviving repairs."
tags: []
sources: []
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/failures

***

**Failure: failure of the two-cut test means both positive truncations are at
most delta.** With delta > 0 the exact threshold is the weighted average

    delta < (alpha_0 l_0+alpha_1 l_1)/(alpha_0+alpha_1),

not the maximum of l_0 and l_1. For w=(1,2,2), cut after the second letter,
and weights (17,15),

    delta = 44/5,  (l_0,l_1) = (4,12),
    threshold = 1848/425,  sharp interval gap = -1892/3.

The certificate fails while l_1 > delta. The weighted-average formula survives;
the asserted both-truncations characterization must be dropped.

**False at fixed weights: a full-word lookahead makes the relative certificate
the gcd test.** Let

    U=(1,1,2,1,1,3,3),  V=(4,1,2,1,1,1,2).

For UV the two cut values are 485/83 and 319/83, with differences -2 and 2.
They are nonintegral but their differences are integers. Every lookahead
contains these actual differences in its integer congruence classes. The
telescoping identity prohibits a strict relative certificate at every r with
unit weights. Arbitrary weights still give the saturation of L9634. The
[[theory/models_computation/L9638_joint_source_energy_congruences/_index|absolute source congruence]]
also removes this example without changing weights.

## The proposed two-block gcd descent fails at its local input

Take the exact 29-step ordinary trajectory starting at 313. Its word is

    (2,1,2,2,1,1,2,2,3,1,1,1,1,4,
     1,2,1,1,2,1,1,1,2,3,1,1,2,1,2).

Split after 14 letters into U,V. The actual cut values of this finite path are
313,91,319. The closed rational word UV has

    D_UV = 1738366812781,
    B_UV = 966321277466437,
    gcd(D_UV,B_UV)=1,      a_V=22,      M=2^23=8388608.

For every pair of odd weights 1 <= h,h' <= 31,

    h' pi(VU)-h pi(UV) = 91h'-313h (mod M).

The right side has absolute value at most 9612 < M/2. All 256 weighted
differences on the left are nonintegral. Thus all 256 centered residues are
small, despite gcd one and no integer-difference collision.

This is not independent CRT data. If an ordinary path follows UV from n to y
at the U boundary, cylinder uniqueness gives the same identity with h'y-hn
for every bounded weight pair. A local trapped-residue lemma must distinguish
these genuine finite paths before it can infer any divisibility.

Complete closure and positive rational height do not fix this local implication.
Append (1^10,8) to the displayed word. The resulting word is primitive (it has
one occurrence of 8), has (K,A)=(40,64), and retains these two blocks as
consecutive blocks of its own complete source. Its original conductor is
6289078614652622815, and its minimum rotation is

    12272811422519510413 / 1257815722930524563 > 1.

Its source-dependent three-block contraction test has eight weight triples
in the box through 31 for which this local edge is trapped within the actual
fixed-point spread. For example (7,23,5) gives the small lift -98 and spread
291989715991484/525391417475. The adjacent UV gcd is still one. These examples
refute the stated local inference, not a theorem assuming an entire ordinary
integer cycle or a stronger simultaneous condition on every cut and weight.
A classification that retains finite ordinary paths as an explicit exception
would still need a global escape theorem for that exception.

A finite census uses two deterministic random positive compositions at each
K in {40,41,53,60,80,100,120}, split into three and four blocks, with all odd
weights through 31. Among its 28 fixed parsings, 16 admit a contracting
weight tuple, and each of those has a relative certificate. The other 12
have no contracting tuple in that box: they are not certificate failures
after contraction. No tested tuple traps every edge within its spread.
Many adjacent two-block words have negative conductor although the complete
word has positive conductor. A descent to positive shorter sources therefore
also needs to select the positive pairs; it cannot send every adjacent pair
to that target.

**Standing of the repaired descent.** A simultaneous, source-consistent escape
statement is open. The local large-gcd substitute is false. The replacement
attempt below retains actual ordinary values and their exact continuations.

## Stopping-time and buffering repairs

The first-contracting-prefix escape input is the open stopping-time/minimum-residue
gap, not an available consequence of these cylinder identities. See
[[theory/g0_cycles/L896_minimum_residue_stopping_equivalence/_index|the minimum-residue equivalence]]
for its exact content. No unrestricted stopping-time agreement is assumed here.
Buffering an expanding Stern--Brocot parent with enough contracting copies
produces a repeated child pair; the resulting contracting grammar falls under
[[theory/models_computation/L9639_contracting_parent_interleavings/_index|the parent-pair theorem]]. This does not cover arbitrary
unbuffered interleaving. Equal-type multiblock parsing also forces the number
of blocks to divide gcd(K,A), excluding any such parsing of a (41,65) source.
