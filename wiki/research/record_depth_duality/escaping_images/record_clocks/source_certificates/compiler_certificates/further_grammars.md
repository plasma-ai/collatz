---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/further_grammars
desc: "The 9/8 and 2187/2048 native exclusions have exact clocks, affine comparison tests and one-way Z-number implications, with separate source floors unpaid."
tags: []
sources: []
created: 2026-10-28T20:20:39Z
updated: 2026-10-28T20:20:39Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/further_grammars

***

The two explicit native exclusion problems are:

* [[theory/models_computation/L9577_native_nine_eighths_exclusion/_index|E_9]]: no positive integer has an infinite concatenation of 110 and 101.
* [[theory/models_computation/L9578_native_2187_2048_exclusion/_index|E_2187]]: no positive integer has an infinite concatenation of
  11110111000 and 11110110100.

The [[theory/models_computation/L9570_negative_cycle_z_transfer/_index|negative-cycle
dictionary]] gives the exact continuing-source interfaces

    E_9:    x=2g-5,   8g'=9g+epsilon,
    E_2187: x=128g-17, 2048g'=2187g+epsilon.

The respective original native offsets are (5,7) and (2363,2491). The
epsilon-one source residues are 7 modulo 8 and 221 modulo 2048; zero
uses residue zero. Both families diverge if they continue forever. Their
exact shortcut rates and corresponding clock thresholds are

| Extra target | Rate rho | 1/rho |
| --- | --- | --- |
| E_9 | (2 log2(3)-3)/3 | 17.654847577... |
| E_2187 | (7 log2(3)-11)/11 | 116.110298603... |

For each row, SLOW_C would exclude it if C<1/rho, and FAST_Cprime would
exclude it if Cprime>=1/rho. Since C<Cprime, a successful complete consumer
would cover each row. Both suppliers are still unpaid. The present
243/128 compiler certificate does not exclude either new target.

Exact compiler-interface tests compose all 3 and 330 native output words
with the same length and odd count. They replay all 64 six-block input
words at each base with their original source. Among integer affine maps y=u g+c, u>0,
valid for both input digits, the least slopes are

    E_9:    u=2, c=-5, the original two words;
    E_2187: u=1, c=-34, output words
            01111011100 and 11011001110.

The latter is another valid comparison orbit, with a different output
grammar, not an exclusion. These finite native alphabets make the affine
minimizations exact, not an extrapolation in a source-height cutoff.

The outstanding mathematical price is separate uniform original-source
exclusion at both new bases. A generalized compiler family for either
qg'=pg+epsilon would pay

    g > 2/delta - 1/(p-q),

by the fixed-source compiler theorem, provided its maximal source slope
delta tends to zero. No such family is supplied at either base. The
existing periodic numerator floor and zero-run source bill do not pay
nonperiodic recurrence.

At its recorded **author standing**, L9570 gives
Z_(9/8) existence => a positive E_9 path, and Z_(2187/2048) existence =>
a positive E_2187 path. Consequently L529, or the relevant whole grammar
exclusion, implies the corresponding Z-number nonexistence assertion.
The weighted native sublanguages have their narrower equivalence in the
retained proof. No converse is inferred for the whole grammars and the
negative real fixed-point argument is not used to exclude arbitrary
nonperiodic integer codes.

The [[theory/models_computation/L9574_vanishing_compiler_source_floor/_index|compiler
source-floor theorem]] supplies the displayed conditional inequality
separately at each base. No compiler family with slope tending to zero
is known here.

The published general proper-residue ceiling-stopping assertion in
[[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|Dubickas--Mossinghoff,
Lower bounds for Z-numbers, Math. Comp. 78 (2009), 1837--1851]]
implies the binary macro exclusion by its 243/128 specialization,
allowed residues 0,127 and initial coset 106 modulo115. No converse
is established. The rational-point periodicity conjecture for the
Collatz 2-adic coding is another sufficient premise, not an available
theorem. No implication to the original Mahler 3/2 problem or the
twin-prime conjecture is established here.

The finite native evidence retains the cycles through 5 and 17 for
3x-1 and through 13 and 17 for 5x+1. Those cycles are not strict
record paths; the conditional positive-source arguments do not
declare them excluded.
