---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/clock_controls
desc: Exact finite ceiling cylinders, fixed-source exit tests and completely normalized positive and signed grouping controls.
tags: []
sources: []
created: 2026-10-28T05:28:05Z
updated: 2026-10-28T05:28:05Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/clock_controls

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/clock_controls/evidence/_index|evidence/]]: Deterministic replay of ceiling, primitive-exit, full-row and signed grouping tests with exact normalization and finite domains.

***

These controls test candidate arithmetic suppliers for
[[theory/g1_tower/L3797_pointwise_growing_path_exclusion/_index|L3797's open exclusion of an infinite floor path]].
The generalized recurrence is

    2^{K_i}m_{i+1}=3^{D_i}m_i+C_i,
    N_j=sum_{i<j}K_i,       S_j=sum_{i<j}D_i,
    C_i^{1000}<=2^{951K_i}.

The floor paths have positive banks and tolls prime to six. An original
source M and one finite constant c must satisfy
log_2(m_j/M)<=(log_2(3)-1)N_j+c at every prefix. The controls distinguish
that requirement from finite realizers whose sources change with their
length. They supply no infinite counterexample, no exclusion theorem,
and no independent verification tier. The conditional consumer to L527
retains the lower-orbit premises stated by
[[theory/g1_tower/L3794_pointwise_normalized_path_reduction/_index|L3794]].

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/pointwise_paths/clock_controls/evidence/_index|portable finite evidence]]
retains every declared domain and the exact constructions. Its main
source-one input is the existing 256-edge path in the neighboring
pointwise-path evidence. The source, tolls, clock totals N=10769 and
S=10715, and common c=20 envelope are replayed exactly. The terminal
bank has 6214 bits.

## Ceiling and primitive-exit controls

For fixed clocks the canonical toll is -3^D m modulo 2^K. The tests
exhaust all source residues for the 125 three-edge words over
(1,2),(2,3),(3,2),(2,4),(1,3), checking the toll-vector bijection and
the exact product of the floor cutoffs. Unit restrictions can reduce
these cylinders. Exact uniformity over source lifts says nothing by
itself about the one lift occupied by a fixed positive integer.

At source-one path indices 0,1,2,8,16,32,64,128,256, the finite exit box
120<=K<=260, 2<=D<=K has respectively 10,14,7,17,18,24,29,28,30
admissible primitive exits. Deterministic random-source comparisons,
the same complete clock word on other sources, and full-prefix lifts
are included. These are selected finite controls, not estimates of
independence or asymptotic exit probabilities. They do not establish
a propagated initial-source deficit. Prefix-conditioned large sources
can give exactly the same bounded exit tests as the small source.

The primitive separation controls check that two exponents D,D+t at
the same bank and K satisfy (log_2 3)t>(49/1000)K+1. The exact
integer certificate is 3^{1000t}>2^{49K+1000}. Explicit two-exit
constructions at K=100,200,400 test why this does not imply a uniform
eventual absence of exits over all positive banks. Finite-word lifts
pay their original source and common envelope. The repeated bank-one
loop (D,K,C)=(2,4,7), followed by (4q+1,3,5) after 4q loops, tests the
failure of a local exponent bound derived only from a cumulative budget.

## Complete rows and every primitive charge

The grouping tests retain the whole eliminated row

    X_j=2^{N_j}m_j=tau_0+...+tau_j,
    tau_0=3^{S_j}M,
    tau_{i+1}=2^{N_i}3^{S_j-S_{i+1}}C_i.

For any tested positive partition, let Y_l be its sums, g their common
gcd and q=v2(g). With out(n) the positive part of |n| prime to six,
the tests compute

    c_l=out(Y_l/g),       x_l=Y_l/(g c_l),
    P=N_j-q-sum_l log_2 c_l.

Both tuples are primitive, the residual binary clock is N_j-q, and
the actual coefficient and point heights are log_2 max c_l and
log_2 max x_l. The exact rational 2^{N_j-q}/product_l c_l orders
the budgets and decides their signs. Logs only display heights.

The complete positive partitions of nine leaves into two and three
groups number 255 and 3025. They are exhausted for the eight-edge
source-one prefix and two actual finite words: a regular deep ramp and
a shallow-burst family. The latter words replay every parity letter
from one positive integer for each chosen finite length. Sources at
different lengths are not identified. Source groups may interleave
with the other groups, and all binary and outside common content is
paid before comparing a budget.

Prefix-source tests also compute an upper budget uniform over every
partition of the remaining tail. Write e for the cut and let Delta be
the sum of D_{e+1},...,D_{j-1} after deleting their largest R-2 entries.
For R=2,3,4 the exact test uses

    2^{N_j-N_e} gcd(m_e,m_j)^{R-1}/3^{Delta}.

On the retained source-one prefixes with j=128 and 256, this ratio is
strictly less than one at every cut retaining at least N_j/4 of the
binary clock. This checks a finite restriction of the shared-bank
content repair; it is no cofinal gcd bound.

Signed tests exhaust the two-row matrices with entries in {-1,0,1,2}
and column sums one. Modulo swapping rows, the source coefficient is
-1 or 0, so each nine-leaf control has 2*4^8=131072 matrices. Each
control has exactly one zero image; the other 131071 matrices are
normalized completely. Among those retaining at least N_j/4 of the
binary clock, every budget is strictly negative. This excludes only
the stated finite matrices on the three exact inputs. Larger integer
coefficients, more output coordinates and asymptotic word-dependent
choices remain untested by this census.

In particular, the constant rows -1 and 2 give (-X_j,2X_j); primitive
division gives (-1,2) and removes the entire binary clock. This
control explains the retained-clock guard. A small input matrix and
nonzero evaluation alone do not establish useful moving forms.

## Controls on scope

Fixed-window tests pay every term and outside part in 42 windows of
the original source-one path. Geometric-clock finite and rational
controls distinguish growing source height from one infinite integer
source. Smooth sums associated with L1457 are checked at
N=32,64,128,256,512,1024, both after support padding and against the
strict increasing-binary/decreasing-ternary staircase. Failure of that
particular representation to be a complete row does not rule out
every representation. Numerical clock-law profiles and their finite
integer realizers are explicitly separated; the profiles alone are
not asserted to form an infinite integer path.

Seed seven's source-one bank prefix 1 to 7 to 1 is retained. The
3x-1 and 5x+1 shortcut cycles are replayed as controls. Positive
grouping inequalities need positive tolls; they cannot be transferred
to negative tolls without a signed account. The positive ternary
closing coefficient .99-.6 log_2(3) reverses for multiplier five.
None of the finite tests establishes coherent nondegeneracy or a
moving-target theorem application.
