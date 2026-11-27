---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/inverse_carry
title: Additional odd steps and the original ternary source phase
desc: Exact affine merge banks yield smaller predecessors in some source classes; a complete endpoint counterexample and incomplete finite covers locate the remaining infinite supplier.
tags: []
sources: []
created: 2026-10-28T00:10:00Z
updated: 2026-10-28T01:50:44Z
---

# Additional odd steps and the original ternary source phase

***

All deductions and finite checks are author-recorded. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/phase_and_descent|inverse-basin minimum formulation]]
asks for a smaller positive ancestor of some endpoint of one original
divergent H2 source. Call 110 and 1110 blocks 2 and 3. Their language F
is a test instance, not a proved reduction of general H2.

## What fixed odd count cannot do

An inverse segment is I_e(y)=(2^e y-1)/3, e>=1, used only when integral.
The endpoint may be even. Reversing a block of depth d gives exponents
(2,1,...,1), d entries. If an alternate inverse path has excess
exponent s and value 2^s y+K relative to the original path, its update is

$$s'=s+b-a,\qquad K'=(2^bK+2^{s'}-1)/3.$$

[[theory/g2_divergence/L4714_fixed_odd_inverse_minimum/_index|L4714 proves that s cannot first become negative]]
on an F prefix. A positive alternate predecessor with no more than the
original odd count is at least n. A smaller predecessor must therefore
pay additional odd steps. This is an exact obstruction to one shortcut,
not to inverse descent with unbounded reach.

## Larger merging sources and a phase-dependent descent

Increasing the last inverse exponent of one block by two gives the
relative state (s,K)=(2,1), hence source 4n+1 with the same odd count.
After any two F blocks there is also source 2n+1, using one extra power
of two. Make the preceding modification on the first reverse block;
then use exponent one throughout the second. The first step of that
second block sends (2,1) to (1,1), and its remaining steps preserve
(1,1). These larger sources genuinely merge with the original endpoint.

Further inverse steps can make the source smaller, depending on its
ternary phase. For

$$n=188629308582567,\qquad
y=(243n+251)/128=358100953012219,$$

the original blocks are 32. The inverse exponents

    (2,3,1,1,1,2,1,1,2,2,1,1)

give

$$m=(2048n-2163)/2187=176640523080519<n.$$

The original path has five odd steps and seven powers of two. The
inverse path has twelve odd steps and eighteen powers of two: seven
additional odd steps and eleven additional powers of two. Its inverse
offset is 1039657, so
3^12 m=2^18 y-1039657. The first five inverse steps give 2n+1; the
remaining seven pay its ternary phase.

The exact source conditions are n=39 modulo 128 and n=897 modulo
2187. Their least positive simultaneous source is 110247, giving
m=103239. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|source-preserving checker]]
replays every inverse step for both integers. Reusing the certificate
at a later endpoint by reversing the actual suffix gives no new gain
from that suffix. This is a ternary inverse-descent certificate, not
an S3 binary congruence form of unbounded quality.

## A complete local counterexample

Source 39 has blocks 32 ending at 76. No positive source below 39
reaches 76: all sources 1 through 38 have complete checked histories
that avoid 76 and reach the 1,2 cycle. Hence allowing arbitrarily many
inverse steps at this one endpoint does not suffice. This refutes a
pointwise supplier, not eventual descent on a divergent orbit.

## A finite sufficient phase bank

Impose 0<=s<=S at every intermediate step in the relative-carry update.
This constructs a finite sufficient bank; it does not bound every
possible inverse path. Intersect the attainable states for the four
two-block words. Each remaining (s,K) gives an affine 2^s n+K which
merges for all four words, with a witnessed inverse exponent path.
It also applies after any longer F prefix: reverse the later suffix
by the original path, then use the bank on the first two blocks.

Append r additional odd inverse steps, with exponent sum E and offset
D. The resulting source has the exact form

$$m=(2^{s+E}n+C)/3^r,\qquad C=2^E K-D.$$

For slope below one, the checker enumerates every positive exponent
composition with 2^(s+E)<3^r, inside this chosen bank. It records the
precise residue class modulo 3^r and a threshold ensuring 0<m<n.
Contained cylinders are removed, so the following are disjoint finite
class counts, with no asymptotic density conclusion.

| Intermediate cap S | Extra odd steps at most | Covered classes | Modulus | Sufficient source threshold |
| --- | --- | --- | --- | --- |
| 2 | 8 | 3219 | 6561 | 2 |
| 4 | 10 | 29409 | 59049 | 3 |
| 8 | 12 | 268710 | 531441 | 3 |

The last bank has 17 universal affine states and tests 104979 candidate
extensions. It still misses the zero class modulo 3^12, among others.
CRT makes such missed phases compatible with arbitrarily large
positive finite realizers of every original two-block word. This
refutes completeness of the bounded bank; it is not an infinite
positive survivor. The phases of 1644539 and 188629308582567 are
covered, while 16324603 is not.

The finite construction retains complete exponent costs and uses exact
integer arithmetic. Neither the transient carry cap nor the additional
odd-step cap has been justified for all useful inverse paths. Increasing
these caps or counting more covered classes does not itself prove
exhaustion for any fixed original integer.

## Target bridge and next construction

If n is least among positive divergent-H2 sources, every positive
ancestor of any x_t shares that divergent H2 tail and is at least n.
A proof could therefore force one integral inverse path from some x_t
whose source satisfies 0<m<n. The real inequality and the full ternary
congruence must hold at this same original n.

A smaller predecessor of a shifted anchor need not be smaller than n.
A least source whose tape starts in F need not be least among sources
that eventually enter F. Thus local descent cannot silently change the
minimality class or discard an initial non-F prefix. General H2 has not
been shown to force the F grammar.

The word-dependent relative-carry bank, with source-dependent extra
reach, is an unrefuted construction problem after its first tests.
Its required input is an exhaustion theorem at one fixed ordinary
source, with the extra odd steps and ternary congruence charged. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/return_content|paid return forms]]
offer a parallel exact construction whose individual quality is still
bounded by its unit part. Neither route closes L528, and no weaker
keystone standing is asserted.

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/word_acceptance|word-dependent continuation]]
constructs states outside the universal bank and certifies saturation
over every future suffix within a cap. Its complete source-height
acceptance query allows mixed tails without an arbitrary length cutoff.
Neither result supplies the infinite original-source intersection.
