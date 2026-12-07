---
name: research/g0_cycles/integer_root_arithmetic
desc: "Integer-root cycle identities, repeated-factor calibration, and an exact canonical-carry criterion; the uniform exclusion of primitive zero-carry words remains open."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-12-07T08:23:06Z
---

# research/g0_cycles/integer_root_arithmetic

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/integer_root_arithmetic/calibration|calibration]]: The exact repeated-factor upper bound, its Rhin qualification, and complete one- and two-block calibration with integer tail comparisons.

[[research/g0_cycles/integer_root_arithmetic/denominator_floor|denominator_floor]]: Reports and proved bounds on denominator floors for window words. The floor
DEN asks that every primitive word in the narrow window have
log2 q(w) >= c n / gcd(n, K) - C log2(2n); it would give L526 when
C/c <= 2500 (least cycle ratio above 7445.36), while the form without gcd
is refuted by L13520. General DEN remains open; L13575, L13576, and L13577
prove the master g-free repeat-discrepancy floor, low-complexity and
Hamming-2r floors, all-levels (j >= 3) letter-valid closure for r = 1, 2, 3
unit seams, and the signed dual-lattice and L_M kernel barriers.

[[research/g0_cycles/integer_root_arithmetic/evidence/_index|evidence/]]: Exact finite checks of carries, source-qualified tail arithmetic, small-block calibration, rational spacing controls, and every necklace in the (27,17) cell.

[[research/g0_cycles/integer_root_arithmetic/residue_tests|residue_tests]]: Exact rational and affine controls for canonical carries, the complete (27,17) census rejecting independence, and the limits of the proposed repairs.

[[research/g0_cycles/integer_root_arithmetic/roots_and_repeats|roots_and_repeats]]: Exact integer-root identities and repeated-factor separation, with a far rational witness and an unbounded family showing the scope of their relaxations. A last section reports tests for a cycle word, on four phases and on small prime powers, that saturated words with denominator above one pass.

[[research/g0_cycles/integer_root_arithmetic/run_boundary_test|run_boundary_test]]: On a cycle of integers the states at the two ends of a run of a
ones are 2^a u - 1 and 3^a u - 1 with u odd. Switching adjacent
unequal letters elsewhere moves the first state through an
interval, and an interval with no such u excludes every word of
the box. Arbitrarily long saturated primitive window words with
coprime counts and q > 1 have exactly one box short at both ends,
and it holds such a u. A second reader judged that it stands. No
cycle is excluded.

***

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]:
every positive periodic point of the shortcut map is 1 or 2. The integer-root
representation and its carry repair do not prove this statement. Their exact
remaining gap is the exclusion of primitive zero-carry words, an equivalent
form of the whole cycle problem with the source-qualified height input below.

## Whole argument and standing

| Link | Standing | Role |
| --- | --- | --- |
| Split a least cycle into polynomials on its even and odd roots | Proved | Polynomial closure is equivalent to a union of actual cycles when roots are simple literal positive integers of the assigned parities. |
| Extract mixed resultants and anchored products | Proved | The minimum divides an odd integer resultant. No unit bound or decreasing factor process follows. |
| Exclude a prime divisor of the minimum by local branch equations | False under the stated local relaxation | The rational cycles through 19/5 and 23/5 retain that relaxation. A global integer-root argument remains open. |
| Use integer separation after a repeated factor | Proved | The amplified and initial separations are the same normalized difference. A rational witness passes the stronger combined forward/backward tests. |
| Certify a denominator above one by a test on four phases or on the small prime powers of d | Reported, not derived here | Saturated words that are not cycle words pass each test. The reports and their standing are in the last section of roots_and_repeats.md. |
| Certify a denominator above one by a test on the two states at the ends of a run of ones | Reported; a second reader judged that it stands | Saturated words with coprime counts that are not cycle words pass the test. The report is on run_boundary_test.md. |
| Combine separation with the numerator window | Proved with the L328 input | Gives the exact repeated-factor upper bound and recovers the known one- and two-block exclusions. |
| Force a sufficiently long, one-rich repeat in every nontrivial integer cycle | Open | No lower bound is supplied. The proved upper bound does not refute such a lower bound. |
| Recover integer closure from canonical residues or nonnegative carries | Proved, L1140 | An elementary consumer of a residue condition, not a uniform exclusion. |
| Make the small-residue tests equivalent to integer closure for all N>=3 | Proved with the L328 input, L1141 | Removes the small-parameter exceptions but keeps the whole integrality problem. |
| Force a negative canonical carry in every primitive positive-conductor word of length N>=3 | Open, equivalent to the target with that input | This is the exact unsupplied uniform assertion. |

The root and separation deductions are in [roots_and_repeats.md](roots_and_repeats.md).
The exact constants and finite small-block checks are in [calibration.md](calibration.md).
The closure consumer is [[theory/g0_cycles/L1140_nonnegative_carry_closure/_index|L1140]],
and [[theory/g0_cycles/L1141_uniform_dyadic_cycle_criterion/_index|L1141]] proves
the qualified equivalence. [residue_tests.md](residue_tests.md) records the
controls, full finite census, and precise failure of the independence model.
All newly retained results here have author standing only, except the
reports in the last section of [roots_and_repeats.md](roots_and_repeats.md)
and on the pages [denominator_floor.md](denominator_floor.md) and
[run_boundary_test.md](run_boundary_test.md), which carry their own
standing.

## Exact open input

For a primitive binary word \(w\) of length \(N\ge3\), with
\(K\ge1\), \(M=2^N\) and \(d=M-3^K>0\), let

\[
 r_i=[-\rho(\operatorname{rot}_i w)3^{-K}]_M,
 \qquad q_i=\frac{3^{w_i}r_i+w_i-2r_{i+1}}{M}.
\]

The missing assertion is \(\min_i q_i<0\) for every such word.
L1140 proves that any nonzero carry implies a negative carry. It supplies
no reason for a carry to be nonzero. Literal integer roots appear as
\(q=0\), exactly the case that the sign argument cannot contradict.
Calling this an available input or a strictly weaker keystone would be wrong.

## Source and barrier context

[[../library/lagarias_1990_rational_cycles/theorem_2_1|Lagarias's rational-cycle
dictionary]] explains why every positive-conductor word already has a
positive rational realization. Scalar elimination alone cannot distinguish
the denominator-one case.
[[../library/simons_2005_no_two_cycles/_index|Simons's two-cycle exclusion]]
and [[../library/hercher_2023_no_mcycles_91/_index|Hercher's block exclusions,
with the retained corrigendum]], provide the fixed-block comparison. A new
per-block Diophantine ladder would leave the uniform target unresolved.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity/_index|finite-support
cycle dictionary]] and its
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity/boundary_quotients|boundary-quotient
analysis]] separate exact representations from missing dimension inferences.
[[theory/g0_cycles/L974_binary_unit_ternary_kernel/_index|L974]] identifies a
kernel without proving its finiteness;
[[theory/g0_cycles/L975_periodic_basin_restriction_rigidity/_index|L975]] needs
an independent restriction-rigidity input. The
[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_index|Hardy-space
obstruction L1130]] does not prohibit arithmetic root methods, but supplies
no arithmetic input for them.

## Post-mortem and reopening condition

Multiplying root relations retains correct arithmetic identities without a
proved decrease. Pair separation uses genuine integer lattice spacing but
admits a positive rational witness. The carry repair restores an exact
integrality test and stops at the zero-carry case itself. The exact census
rules out the proposed independence model, not every possible counting method.

No concrete supplier for the open input is constructed here. Reopening needs
a new operation on literal integer roots, or an estimate on the complete
unit-forcing carry vector that excludes primitive zero-carry words. Its first
tests must retain the zero-carry positive 3x-1 and 5x+1 cycles through 17 and
identify the precise sign and multiplier distinction. Another finite census
or another equivalent formulation does not provide that operation or estimate.
