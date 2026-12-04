---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars
title: "Ordinary-error carry selection from a complete source"
desc: "A finite all-scale carry construction pays decoding, full divisibility and every height cap, while its unit-source nonemptiness remains the exact open link."
created: 2026-10-28T09:37:00Z
updated: 2026-10-28T09:50:53Z
---

# Ordinary-error carry selection from a complete source

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/calibration|calibration]]: Source-only descents, complete collar controls, a failed local trap, and supplied-target scale optimization with the offset restriction explicit.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/evidence/_index|evidence/]]: Reconstructs source-only carry returns, supplied-pair optima, primitive singular support, control domains, and precisely bounded parity-code tests.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/support_and_limits|support_and_limits]]: Exact normalization and multiplicative support restrictions are separated from additive carries, finite intertwiner tests and unproved counting or geometry inferences.

***

The target is that the only positive integer shortcut 3x+1 cycle is
{1,2}. The construction takes one complete native source, including
every odd phase n_j and its literal gap ell_j:

    2^ell_j n_(j+1)=3 n_j+1,  sum ell_j=p.

Rotate to n_0=N=max n_j, put X=min n_j, and choose
R=min(X-1,(N-1)/2). Keep the physical error

    c_j=n_j-2^e_j y_j,

with e_j integral, y_j an ordinary positive odd integer, |c_j|<=R,
and y_j<N. The next y is its literal odd iterate; e changes by the
target gap minus the source gap. This keeps the whole source word.

## End-to-end argument and its gap

1. Assume a nonterminal unit source of least complete maximum M.
   Ordinary native labels give the displayed identities and p<2k.
2. [[theory/models_computation/L9590_finite_ordinary_error_carries/_index|L9590]]
   reduces every possible closed carry orbit in this collar, at all
   dyadic scales and all source windings, to integer seeds c=-R,...,R
   at the source maximum. Test them in order 0,1,-1,2,-2,... . A
   repeated physical pair with nonzero exponent drift is rejected,
   as are every collar or cap exit. No target cycle is supplied.
3. **[GAP 1, open]** The complete unit source forces at least one
   seed to reach a full state return while respecting both bounds.
   The finite test may have an empty return set. No nonemptiness
   theorem is established by its completeness or offset successes.
4. For an accepted return, L9590 constructs an integral certificate
   at a finite dyadic scale. Every native parity and intermediate
   shortcut phase is paid, as is the entire output affine divisor.
   The output has displayed type (ap,ak) for some a>=1 and maximum
   strictly below M. Since p<2k it is nonterminal.
5. This contradicts least M. The output may be repeated to increase
   displayed length; an increase of least period is unnecessary.

The universal supplier in step 3 is equivalent to the target under
this consumer and vacuity. It is not a strictly weaker keystone.
No lower bound on a source minimum from an external cycle theorem is
used by this construction.

## Which link moved

The finite reduction removes arbitrary scale and lap ceilings from
the carry test. The physical-error formulation also removes a
nonunit congruence restriction that ordinary native output does not
require. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/calibration|calibration certificates]]
include a source-only descent from maximum 141100 to 128932 at offset
10289, and a strict-interior certificate at offset 13. These establish
that the tested arithmetic repair can work, not that it must work on
a unit source. At offset one the physical and offset-divided error
classes already coincide, so this repair alone enlarges no unit class.

The [[theory/models_computation/L9593_dyadic_scale_minimax/_index|exact minimax theorem]]
optimizes all scales for a supplied same-slope target. Its existence
input remains explicit. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/support_and_limits|support and scope limits]]
explain why multiplication, local trapping, counting heuristics and
finite intertwiner windows do not supply the open implication.

## Next mathematical input

Use the closure of the complete unit source to force a nonempty
invariant subset of the finite return domain, or replace the collar
restriction with another source-selected family that still pays the
full divisor and every phase cap. Local edges alone are insufficient:
the explicit unit segment 37 to 7 has a bounded carry whose target
escapes the cap. Even the maximum residue constraints eliminate some
seeds without supplying a survivor. The source-only interior mechanism
has passed its first construction tests; its unit forcing implication
remains unproved and has not been refuted by those local failures.

## Controls and evidence

The same exact dynamics handles native 3x-1 and 5x+1 controls. The
larger 5x+1 control legitimately descends to the smaller one; the
smaller control has no accepted seed in its source-derived collar.
Consequently the dynamics alone proves no cycle exclusion. Rational
unit sources 19/5 and 5/7 cannot enter the integer maximum-anchor
step; clearing their denominators changes the offset.

The original all-r insertion exclusions and the offset-235 insertion
remain in the
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/window_repairs|whole-window certificates]].
The new construction changes none of their hypotheses or conclusions.

All results are author-recorded. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/evidence/_index|retained executable evidence]]
reconstructs the fixed witnesses and the stated finite searches from
ordinary source inputs. No cached success output is a premise.
