---
name: research/g0_cycles/recursive_denominator_targets/complete_source_carries/cyclic_selection
desc: "Full-source integrality, the two-sided residue equivalence and the remaining carry-seed selection."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:57:06Z
---

# research/g0_cycles/recursive_denominator_targets/complete_source_carries/cyclic_selection

***

For a complete source with G=gcd(N,D), delta=D/G, the native phases
X_i=delta*x_i form one positive odd3X+delta cycle. For each valley,
let r be its following one-run and n its preceding two-run. Then
T=(X-delta)/(2*3^n), H=(X+delta)/2^(r+1) are odd integers and satisfy
both coupled equations displayed in the sketch. Ordinary delta=1
also imposes the mod-six conditions there. The weak real screen is
T,H>=delta; the strong screen is T>=5delta and H>=(1 or5)delta according
to the parity of r. Keeping these inequalities with rational delta>1
is a control, not ordinary admission.

## Two-sided digits do not supply independent closure

For a prefix U of ell letters and suffix V of j letters, periodic if
needed, an ordinary source at that cut satisfies

    x=-N(U)*3^(-ell) mod2^A(U),
    x=N(V)*2^(-A(V)) mod3^j.

Both congruences also hold for the closed rational point N/D. Their
CRT combination is exactly x=N*D^(-1) modulo M=2^A(U)3^j.
At the actual minimum cut let B=floor((K2^A-1)/(3D)), the delta=1
bound proved in L9064. If M>DB+N, its residue lies in[1,B] iff D|N:
the integer D*residue-N is divisible by M but has absolute value below M.
The converse uses the same minimum bound for an ordinary source.
Thus the procedure is an exact admission equivalence, not a uniform
exclusion. No estimate here forces the residue outside the interval.

Exact evidence checks all2031 positive binary presentations through K12,
three stress words and eleven native controls. The76- and141-letter
examples have caps80 and155 and sufficient equal-direction depths40,74;
these depths are not claimed necessary.

## Carry construction and controls

L9069 replaces independent congruences by one bounded deterministic carry
on all rows of the original source. The22 retained binary input words
have65538 total seeds; each has a strict exact-G target. The full
294-step strong-size atlas obstruction has an explicit carry from its
two-window target, including the cut at the actual minimum.

L9072's rational level-one no-carry word has75842 rejected seeds and fails the
weak screen. Its weak-size comparator has572162 seeds and13 exact-G
carries. All206 retained L2445 chosen representatives, including38
repeated presentations, are separately tested for their complete source
quotients, original gcd and repetition transport. None of these chosen
representatives passes the weak screen. This is domain rejection, not
coverage of entire denominator classes and not a search of all their
potentially enormous carry intervals.

[[theory/g0_cycles/L9073_variable_height_divisor_transport/_index|Variable-height carries]]
replace the binary pulse digit by2^L-2^h and retain the exact full-gcd
charge. [[theory/g0_cycles/L9075_level_two_full_gcd_repairs/_index|Level two repairs the fixed no-carry word]]
with two exact-G targets and also repairs eight additional rational
calibration words. [[theory/g0_cycles/L9074_complete_height_target_language/_index|Free initial height at level A-K represents every same-cell admitted target]],
including nonbinary ones. This is a complete target parametrization,
not a uniform rank selector.

Positive1 and22 retain an empty nonzero carry-seed interval. Native
3x-1 cycles through1,5,17; negative3x+1 through-1,-5,-17; and5x+1
through1,13,17 retain their own forcing, multiplier, closed states and
exact valuations. The positive unit-three input is identified in each
proof: the literal coefficients, the full divisor prime to six, the
effective2/3 bound, and actual delta=1 integrality at strict selection.

The open link is a rank-decreasing variable-height carry or a contradiction
for a globally least ordinary binary source. A nonzero carry with free
initial height need not lower rank, since constants or rotations can
survive. The [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/_index|unit quotient seed interface]]
uses all actual cyclic rows and the source minimum together. The
independent nonbinary ordinary gap survives even if the binary link closes.
