---
name: research/models_computation/recursive_source_guards/_terminal_macros
desc: "Unbounded terminal words, a summable original-source parameter tail, signed successor folds and the unresolved return to an eligible merger."
tags: []
sources: []
created: 2026-10-27T07:53:00Z
updated: 2026-10-27T15:07:13Z
---

# research/models_computation/recursive_source_guards/_terminal_macros

***

The local selectors on this page describe the later states. For their
original labels in the terminal family, [the earlier-phase certificate](_preterminal_phase.md)
already supplies a complete merger below the original rank under H(R),
at source clock 58. Local outward closure is therefore not a remaining
coverage obligation for those labels; general source coverage stays open.

The [terminal switch](_terminal_switch.md) exposes S=3^A-7 with
original rank R still unpaid. Its eligible companions need not all
have the same exponent. Write m_E=2*3^(E-1)-1, with rank2^E;
the original family permits every positive E<B as a candidate below
the old companion's rank. Eligibility alone is not a merger.

## A complete unbounded sublanguage

[[theory/models_computation/source_elimination/L5494_variable_terminal_guards/_index|L5494 proves two variable-run languages]],
both using one original source and an unchanged original threshold.
For (h,c,E)=(2,5,A) on A=11 mod16 or (4,37,A-2) on A=19 mod64,
the exact forward adapters reach

    z=(3^(A+1)-17)/2^(h+3),       X=2z+1.

The source word is EEO E^h. The respective companion words are
OEOEE and OEOEOEO. Each has length h+3. Put z+1=2^ell w with
w odd. If w=5*3^(-ell-1) mod8, the suffixes O^ell EO and
O^(ell+1) EE meet at the odd integer (3^(ell+1)w-1)/4.
Every finite ell>=1 is inhabited by infinitely many actual originals.
The whole source word remains above the original rank R.

This is not an enlarged finite word list: the proof cancels an arbitrary
odd-run length. Its pointwise estimate ell<=4B/3 gives the original
mass tail

    sum of 4/R^2 over these originals with ell>=H
       <=4*2^(-ceil(3H/4)).

This bound is summable in H and uses the size of each original.
It does not estimate residual mass after H successive returns. An
original taking many small unresolved macros is not controlled by it.

## Complete successor formulas and their limits

At a neighbor pair X=2z+1, let F=3^ell w-1=2^r U with U odd.
For r=1 the merger suffix above works, with the extra endpoint guard
needed for the stated early-rank conclusion. For r>=2 the unresolved
pair is exactly

    U at source clock ell+r,
    3*2^(r-1)U+1 at companion clock ell+2.

The clocks here are increments from z,X. This is a positive-power
pair, and [[theory/models_computation/source_elimination/L5495_signed_forward_macros/_index|L5495 compresses its entire forced forward block]].
For P=2^u3^v z+1 with z odd, let d=floor(u/2). Advance z by
one O and P by (OE)^d E if u is even, or (OE)^d OO if u is
odd. The next pair is P'=3^a z'+b, with

    u even: a=v+d-1, b=(1-3^a)/2;
    u odd:  a=v+d+1, b=(7-3^a)/2.

Both give a protected checkpoint. Returning from these signed states
to an eligible merger, while ensuring unbounded actual clock progress,
is still open. The exponent a cannot be bounded by the preceding
odd-run length: already ell=1 has arbitrary next even gap r on
inhabited original guards. The pair recurrence must retain those gaps.

The other first successor from X=2Z+3 is
Z1=2^(g-2)X1-1 for g=v2(A+1)>=3. Its forced source odd run
of length g-2 ends at3^(g-2)X1-1. This is an exact signed state,
not a protected checkpoint by definition. The g=3 subguard A=71 mod128
has a tested repair: m_(A+2) merges by source EEOEOEOO and
companion OEOEOEEEE. Although its rank exceeds2^A, it is below
2^B<rho(p)<R. Selecting it from the old terminal p is a strict
rank decrease. Other g guards have no complete selector here.

## Failed shortcuts and their surviving repair

The offset need not remain negative before payment. On A=19 mod128,
eight simultaneous steps from (3^A-7,3^A-1) give9S'=P'+1,
so the scaled offset is+1/9. This occurs on actual unpaid originals.
It still leaves a dominated checkpoint P'=9S'-1, and the h=4
adapter above supplies a lower-exponent neighbor pair on its full guard.
Thus the sign failure calls for a larger state, not removal of that mass.

The h=2 exit ell=1,r=2 gives a different occurrence of P=9Z-1,
at Z=(3^(A+3)+199)/512 on A=187 mod256. A new exponent does
not automatically reproduce the previous adapter. No forward word
from any m_(A+d) has an affine cylinder identity to2^u Z+1 for
any u>=1 at this fixed source checkpoint. Coefficient matching forces
word length10-u, and all resulting constant equations fail. The proof
is a short exact case split; the evidence also exhausts the1023 words.
Isolated integer coincidences and later source meetings are outside
that obstruction.

Continuing that very pair gives a finite return with the same companion:
OEE/EEO sends P=9Z-1 to P'=9Z'-1 with odd Z'=(3Z+1)/8, exactly
when v2(5Z-1)>=4. It decreases that valuation by three. The maximal
block has q=floor((v2(5Z-1)-1)/3) returns with odd source endpoints; all q occur on inhabited
original guards, but every fixed positive source has finite q.
Its three exits have valuations1,2,3. They respectively give a pair
3U-2 versus U, a fractional pair (3U-1)/2^r versus U, or
3^g U-1 versus U with g>=3. Both actual clocks and the original
companion survive the entire block. The local decrease is not a
potential for transitions through the other modes.

The remaining constructive task is a variable meeting or signed return
rule for those three explicit exits, with the word history, actual
valuations and original rank retained. The exponent adapters A-2 and
A+2, the unbounded odd-run terminal and the maximal finite return are
successful first tests of that mechanism. The fixed-checkpoint failure
identifies where the source clock must also be allowed to change. It
does not show that all such rules fail.

The [changed-companion construction](_changed_companions.md) gives a
complete replacement interface for the fractional exit, two unbounded
terminal sublanguages and a synchronized successor using both original
companions. It leaves recursive closure of that successor open; the
local valuation is still not a global decreasing parameter.

## Position in the whole proof

The finite-stage signed transport and conditional extinction consumer
remain available. The new macro gives an original-mass estimate for
one complete parameter family and literal early coverage on both an
integer successor and a fractional subguard. It does not close every
successor of this terminal family, nor show that every original source
enters such a family. Those are separate open links of the
[whole arithmetic catalogue](_index.md).

At each unresolved exit retain n,R, its4/R^2 atom, the selected m_E,
both full clocks and every guard parameter. Native parity belongs to
that integer. The actual OO entry excludes the complete 3x-1 cycles
through5,17 and5x+1 cycles through13,17. Reassignment preserves
mass; only literal absorption has signed terminal flux. All results
on this page have author standing only.
