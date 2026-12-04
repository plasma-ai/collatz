---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/physical_returns/arithmetic_limits
title: "Arithmetic inputs and exact limits of physical selection"
desc: "Full numerator transfer, terminal conductors, native positive-window failure, complete rotation gcds and inverse-lift exits identify the unresolved unit-source supplier."
tags: []
sources: []
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:40:00Z
---

# Arithmetic inputs and exact limits of physical selection

## Full numerator identities, not independent residues

For source and target words with divisors D,D_v, the sufficient
identity is

    C D S_v=D_v(A S_w+B D), gcd(C,D_v)=1.

[[theory/models_computation/L9600_full_affine_word_transfer/_index|L9600 proves full divisor transmission]]
from D|S_w and its native-offset version. A new cofactor of D_v is
an obligation of the complete numerator identity, not a reason that
different-density transfer is impossible. The explicit source
1000 and target 111100111111011011010000 give such an identity
with cofactor 186793, although that example is not a height descent.
The [[theory/models_computation/L5217_terminal_bridge_extraction/_index|terminal-bridge extraction]]
also supplies a conditional different-density descent on its stated
source language; forcing that language remains open.

A rule using the whole source may branch on D|S_w and use the
ordinary integer quotient S_w/D. It need not extend to every
nonunit word. Uniform identities are sufficient constructions,
not a proved necessary format for every possible selector.

If Y=(X-b)/2^e and a literal prefix u of length t with h ones leads
to a periodic Z, its full identity has

    C=2^(e+t), A=3^h, B=2^e S(u)-3^h b.

At a terminal odd hit Z=1 this becomes

    3^h S_w=D(2^(e+t)-2^e S(u)+3^h b).

For b integral it forces D|S_w. Nonunit calibrations therefore
cannot experience this terminal hit; ordinary unit sources are
exactly the conductor case for which that exclusion disappears.
The identity is necessary for the specified hit and gives no
converse termination theorem.

Raw native carries need not be integral normalized translations.
For the offset-5 source 19,31,49,76,38, the admitted carry c=9
gives 49-9=8*5 and the terminal native output 5,10. Its normalized
coefficient is b=9/5, so the denominator-preservation hypothesis
fails. Positive scaling of an offset does not repair this issue.

## Positive native phase windows do not force a unit-compatible output

At offset 71, the word

    111011111010101110100011100

has native minimum 3985, largest odd phase 34759 and complete
maximum 52174. Every normalized source phase is above 3. The
entire strict lower graph has exactly these cycles, listed by
minimum, maximum, length and odd count:

    (29,262,10,5), (31,496,10,5), (71,142,2,1).

The retained checker traverses all 52173 positive labels below the
cap and identifies every cycle without a time cutoff. Each has
normalized minimum at most 1 and excess zero. For an ordinary unit
cycle, 2^p=product(3+1/y)<=4^k, with equality only when every odd
y=1. Thus no nonalternating excess-zero word is an ordinary unit
cycle. Native integrality and a positive normalized source window
do not force a smaller cycle whose normalized phases exceed 1.
This is a counterexample to that native assertion, not to a supplier
whose premise includes D|S_w.

The raw carry 3015 gives 34759-3015=2^10*31. Its smaller physical
cycle is 31,82,41,97,181,307,496,248,124,62, with full certificate
781*31=71*341 and maximum 496. Synchronized exponent drift is 35;
the very next carry is -15897, outside the source collar of radius
3984. This verifies that physical closure is broader than old state
closure, but its normalized output lies below the unit window.
The offset-5 certificate in L9601 supplies the stronger test with
both normalized minima above 3.

## Rotation differences do not add an independent congruence

An arbitrary local swap need not preserve full integrality. In the
native 5x+1 word 1100100 starting at 17, replacing a local 10 by 01
gives word 1010100 starting at 61/3. The local numerator defect is
1, but its whole-word factor makes the full defect 10, not divisible
by the common word divisor 3.

Actual source rotations instead satisfy the same full unit equation.
Their common-flank differences are therefore divisible by D for a
unit source. However the proposed word-only bound making one such
nonzero defect smaller than D is refuted by
[[theory/models_computation/L9603_small_flank_rotation_defect/_index|L9603's complete 65-letter witness]].
The exact one-cut, scale-one, one-period translation repair also
fails on all 43550 permitted translations of that witness. Neither
finite exclusion covers other cuts, scales, types or windings.

Combining every difference gives precisely

    gcd(all raw rotation differences)
      =gcd(all maximally flank-divided differences)=gcd(D,S_w),

as [[theory/models_computation/L9602_complete_rotation_defect_gcd/_index|L9602 proves]].
This identifies the dependency on the original unit equation. A
structural strict upper bound on that gcd could still exclude a
source, but no such universal bound is held. The equality is not a
prohibition on all stronger word arguments.

## Integer rebasing and source-coalescing seeds

At a unit source phase x put y=x+b. For actual parities epsilon
and eta=(epsilon+b) modulo2, exact synchronous rebasing is

    b'=[3^eta b+(3^eta-3^epsilon)x+eta-epsilon]/2.

Ordinary integral x,b make b' integral. At rational x=19/5,b=1,
epsilon=1,eta=0, the next b is -19/5, so the integral-b lattice
does not persist. This is a real distinction made by ordinary
source integrality. With the full constraint 1-x<=b<=M-1-x,
however, the recurrence is exactly the bounded target map in new
coordinates. It does not force nonterminal recurrence. The native
control maps have their own integer rebase lattices too.

Synchronous binary truncation does not provide the missing path.
At the source minimum predecessor 2X->X, the projected labels are
X->floor(X/2), whereas X is odd and its unit successor is
(3X+1)/2. Retiming this seam requires a new closure argument.

Another natural arithmetic seed removes an inverse-predecessor lift.
If at positive odd offset s an odd y satisfies

    N=4^r y+s(4^r-1)/3, r>=1,

then 3N+s=4^r(3y+s), so y and N have the same odd successor.
If b=(4^r-1)/3 is in the seed range, it is an integral normalized
shift, but its orbit joins the old source after one odd step and
eventually reaches N. It necessarily fails the strict cap. For
the offset-5 source through 19, N=49=4*11+5 and b=1 is admitted;
the target path is 11,19,31,49,76 and exits at the old maximum.
The same algebra holds at unit offset, for example
3*29+1=4*(3*7+1), without asserting that 29 lies on a nonterminal
unit cycle. This excludes that seed mechanism, not all seeds.

A nonterminal unit odd maximum must be 5 modulo12: its outgoing
odd gap is at least 2, so N=1 modulo4; its smaller predecessor has
gap 1, so N=2 modulo3. These necessary congruences do not force
survival. The local label N=53 satisfies them, but the shift -11
gives N+11=64 and terminal seed 1. That last example lacks source
closure and is only a check on the insufficiency of the local data.

## Exact remaining input

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/physical_returns/_index|whole-source sketch]]
still needs ordinary unit closure to force a pure capped return
from a nonterminal odd seed, or another explicit construction with
the same guarantees. Every such return is fully paid by L9601;
nonemptiness is unknown. Neither a native positive window, a complete
finite range, a generic rebasing identity nor a population of native
successes supplies that implication.
