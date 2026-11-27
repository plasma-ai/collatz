---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth
title: "Cyclic depth, mechanical controls and complete-return tests"
desc: "The exact limit of fixed-depth residue floors, a weighted two-sided length bound, and the unclosed consumer excursions."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T07:52:21Z
---

# Cyclic depth, mechanical controls and complete-return tests

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|..]]

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closing_depth/evidence/_index|evidence/]]: Large primitive rational controls, a complete logarithm certificate, and independent cylinder-leaf replay.

***

The mixed return maps are R_t(u)=3^t*u/2^(t+8)+1/8, t>=11. Their
positive rational closing value is N/D, where D=2^(T+8m)-3^T and N
is the exact composite numerator. The open input remains D not dividing
N for every positive-closing word, as
[[theory/g0_cycles/shifted_gcd/L2761_mixed_return_nondivisibility/_index|the unrestricted mixed-closing problem]]
states. All conclusions here are author-recorded, with no independent
verification or Lean warrant.

## What fixed depth cannot supply

[[theory/g0_cycles/shifted_gcd/L10105_fixed_depth_near_balance/_index|Mechanical return words give an infinite family of controls]].
For coprime 0<n<m, let t_j=13+floor((j+1)n/m)-floor(jn/m). Two full
rotations differ by one adjacent exchange, giving gcd(D,N)=1. This is
the specialization of the rotation-defect mechanism, not an assertion
about arbitrary perturbations.

With eta=((T+8m)ln2-T ln3)/m>0, balanced partial sums give uniformly

    1/[12(1-exp(-eta))] <= u_j <= 3/[16(1-exp(-eta))].

Choosing odd prime m and n=floor(beta*m), where
beta=(21ln2-13ln3)/ln(3/2), makes eta positive and smaller than
ln(3/2)/m. The minimum tends to infinity. Every specified future/past
depth L has combined residue modulus at most 2^(22L)*3^(14L), so these
controls eventually lie above all its least positive representatives.
Their literal cycles are primitive, have minimum above one, denominator
D and G=6. They remain noninteger at every return phase.

This defeats a fixed-depth relaxation. It does not refute adaptive depth,
whole-divisor arithmetic, or every method using complete returns. In
particular the full-rotation argument excludes the same controls by
ordinary closing arithmetic.

## Exact large controls and failed coprimality repairs

The retained input m=4563,n=3085 has T=62404, B=98908, and 98895-bit
D with gcd(D,N)=1. Every depth-one ordinary floor is exceeded by a
factor greater than 7/4. Every phase fails the depth-two residue floor
by a factor greater than 450000. Its primitive literal cycle has 124808
phases, exponent sum 197816, and minimum strictly between 38659306 and
38659307. These are exact inequalities, not rounded certificates.

Let A be that word and B its rotation by 3325. The word A,A,B,B has
18252 returns and a primitive 249616-phase literal cycle. Its raw gcd
has 98912 bits, reduced denominator 296709 bits, all depth-one floor
ratios exceed 7/4, and its literal minimum lies in (38657588,38657589).
The common geometric factor in
N_(AABB)=(P+Q)(P^2 N_A+Q^2 N_B) explains the large cancellation.
[[theory/g0_cycles/shifted_gcd/L10104_adjacent_swap_block_exclusion/_index|The cyclic lattice theorem nevertheless excludes ordinary switching between A and B]].

Exchanging the disjoint pairs at positions zero and six in A instead
gives raw gcd 25 and a 98890-bit reduced denominator. The total and
length remain coprime. All depth-one floors again hold with factor
greater than 7/4; the primitive literal period is 124808 and its minimum
lies in (38653210,38653211). Every control in this paragraph has G=6.
Thus neither large values nor a nearby balanced arrangement supplies
raw coprimality.

Even a single swap need not preserve it:
[[theory/g0_cycles/shifted_gcd/L10107_perturbed_mechanical_coprimality/_index|the eleven-letter counterexample has raw gcd seven]].
The repetition obstruction in
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_closing_repairs|the common-multiplier repair sketch]]
also applies: when gcd(T,m)=1, any common-multiplier blocking of a
repeated word consists of identical whole-word powers. That operation
cannot supply a nonconstant block grammar.

## A uniform two-sided necessary floor

[[theory/g0_cycles/shifted_gcd/L10106_two_sided_length_floor/_index|The ordinary two-sided CRT floor]]
uses z_j=u_j/2^(t_j+5), with

    2^(t_j+8)z_j=1 modulo 3^11,
    3^t_j*z_j=-1 modulo eight.

The unweighted least residue varies with t. Its exponential weights have
global minima at t=12,z=128743: 3^t*z>=68419308663 and
u>=16874602496. The check t=11,...,80 and the elementary tail z>=5
prove the uniform statement. The cyclic logarithm identity then forces
m>=111457; (m,T)=(111457,1524296) is the first aggregate pair admitted
by this scalar test. These are return counts, not primitive block counts.

This estimate still has fixed arithmetic depth. The infinite controls
above eventually exceed it.
[[theory/g0_cycles/shifted_gcd/L10110_context_length_floor/_index|Context spacing strengthens the necessary return count to 992331170]]
by bounding the entire reciprocal sum independently of the period;
[[theory/g0_cycles/shifted_gcd/L10111_binary_context_floor/_index|binary words satisfy a stronger minimum and period bound]].
Neither estimate nor an admissible aggregate pair resolves the full
closing equation.

## Consumer-cell zero-shadow tests

The (3,5) pair signature S(l,a) means (u,8^l*u-a). A signed shadow -a
reaching zero requires 5 dividing a. The three focused nonzero-offset
roots 8048,10472,11176 have 5 not dividing a, an invariant, so the
zero-shadow mechanism does not cover their components.

For multiples of five up to 200000, the exact shadow scan has 41 hits
of zero and no exhausted cutoff. The strict crossing roots are
(4,1050), (5,8380), (5,8855), (6,66280), (6,67210), (6,67215).
The first three are covered by the retained low-level exclusions;
67215=64*1050+15 is their sibling lift. The two other roots admit
complete first-repeat cylinder partitions with respectively 297 and 78
leaves, and 26 and 8 returns. Every leaf is a forced rejection or a
first repeat; no unfinished cylinder is treated as a return.

Their repeated signatures are among S(4,1575), S(3,295), S(3,215),
S(2,40), S(2,60), and S(1,0). Only S(1,0) has an expanding repeat,
namely 3u/2; the other recorded return slopes are below one. These are
first-repeat covers. They yield a further whole-path reduction through
[[theory/g0_cycles/shifted_gcd/L10108_zero_shadow_root_reduction/_index|the held coalescence interface]]:
all eight repeats from S(6,67210) reach L2766 states, excluding that
root and all its sibling lifts as cycle pairs. Twenty of the 26 repeats
from S(6,66280) are absorbed the same way. Its remaining six cylinders
reach S(3,215), S(2,40), S(2,60), twice each.
[[theory/g0_cycles/shifted_gcd/L10112_residual_coalescence/_index|Complete covers at these three signatures have 43 leaves]]:
37 forced rejections and six equal-clock transitions to S(3,295) or
S(4,1575). This discharges the six-cylinder obligation and proves
coalescence at S(6,66280) and every sibling lift. Thus all six listed
strict crossing roots are excluded as distinct cycle phases. The bounded
shadow scan supplies no classification of every crossing root or of all
zero-offset levels.

After common exponent-one rows from S(l,0), a first odd low exit with
exponent 1+3k has target

    S(l+k,a), a=5*8^l*(8^k-1)/14.

All 4096 tests with 1<=l<=256 and 1<=k<=16 reach a forbidden signed
shadow row before zero. This refutes that simple closing template only
in the tested range. A positive ordinary input with smaller valuation
can leave the shadow earlier. The existence of a mixed recurrent
component in this cell is still unknown.

[[theory/g0_cycles/shifted_gcd/L10113_zero_offset_tail/_index|A separate physical reference-orbit argument excludes the unbounded first-valuation tail]]
whenever X_l=2*3^(3l-1)-1 has a proved forbidden exponent. At
l=4,6,8 it leaves only k=1. The same exact reference family has
arbitrarily long allowed prefixes, so a uniform finite rejection horizon
is false. Complete ordinary returns in the remaining domains are open.

## Exact remaining inputs

The productive complete-cycle repair is
[[theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/_index|the normalized intercept lattice criterion]],
which uses ordinary integrality around the entire cycle. Its existing
block grammars leave unblocked coprime-total words outside their scope.
The consumer branch separately needs a complete argument for the three
focused roots with offsets not divisible by five, for the external
excursions from the finite excluded components, and for the remaining
zero-offset levels. An integer cyclic argument covering those omitted
words or excursions is missing.

Divergence of the least positive full-word residue a_m, minimized only
over positive-closing words, would exclude integer cycles by repetition.
It is not proved equivalent to exclusion of every infinite allowed path.
Likewise a uniform reduced-denominator estimate q_W>=D_W^c for some
c>0 would be stronger than nondivisibility, not an equivalent restatement.
These suppliers remain unproved. No all-method impossibility follows.
