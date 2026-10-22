---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/nested_antiperiodic
title: Nested anti-periodic selection in the low-collision residual
desc: |
  A computable source and an uncountable class with bounded signed
  scores have height-one integral selectors at unbounded actual full
  and untrapped jumps. A separate three-block transfer leaves pair
  balance. Universal residual selection and variable-contraction
  extensions remain open.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T18:19:12Z
---

# Nested anti-periodic selection in the low-collision residual

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/nested_antiperiodic/evidence/_index|evidence/]]: Exact replay of one literal two-channel window: integer order,
actual jump, direct and recurrence ranks, full signed-run scan,
first-stage label edges, corruption controls and proof constants.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/nested_antiperiodic/three_block_transfer|three_block_transfer]]: Substituting 223 and 322 for source signs gives contraction
1024/2187, an exact affine seed formula and a 1163-modulus
forcing criterion. Height-one selectors exclude an aperiodic
class outside pair balance. Variable total block depth remains open.

***

**Standing.** Author-recorded construction by Plasma AI. The precise
theorem and complete proof are
[[theory/g2_divergence/L773_nested_antiperiodic_selection/_index|L773]].
The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/nested_antiperiodic/evidence/_index|finite
evidence]] checks a literal qualifying window and the proof's
arithmetic anchors. Neither has independent verification.

The target is the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|sum-modulus
lead's integral-height gap]] on the eventual signed low-collision
residual. This construction supplies a new class of sources in that
residual, including an explicitly specified computable member. It does
not supply a selector for every residual source.

## Construction and current proof sketch

Write `a_(2j+1)=b_j`, `a_(2j+2)=c_j`, and a_0=1. At successively
larger stages choose comparable coprime channel lengths

```text
L=11^A,   M=2*7^B,   4/5<=L/M<=5/4,
u=min(L,M)>=max(1000K,49^n),   s=L+M,
```

where K is the previous retained length. Keep the preceding channel
prefixes, choose the remaining seed signs, and extend the channels
anti-periodically to length 3s each. The output prefix has length 6s.
The claim fixes the period search and an effective choice of every
seed sign.

The literal polynomial

```text
Q_n=(1+X^(2L_n))(1+X^(2M_n))
```

has degree 2s_n, height one and sum four. It annihilates F on
`[2s_n+1,6s_n]`, hence lies in the integer kernel Lambda_r for
every `s_n<=r<=2s_n`. No denominator clearing or integral lifting
remains.

The field argument retains two large cyclotomic factors per
channel over F_5. A restricted-alphabet count keeps the initial
difference complexity large. Together they force an actual
Berlekamp--Massey jump m in `(2s,4s]`. At
`r=ceil(m/2)`, the matrix is full and untrapped, and the same Q
is an integral escaping vector. Good stages occur eventually
almost surely, and at every stage in the effectively chosen source.

The collision argument works on primitive seed variables. At a
comparison ending at N, a seed label occurs at most 7^n times.
One channel supplies at least R/3 nonloop equality edges whenever
`9R>N+1`. Their constraint graph has rank at least
`R/(6*7^n)`, so the event probability is at most
`2^(-sqrt(N)/54)`. Summing over all endpoints and intervals
controls the one infinite source at all scales, including
comparisons crossing extension boundaries.

Effective tails give a deterministic conditional-expectation
algorithm avoiding all long-agreement events after
`N_cut=47775744` and every stage failure. Its output satisfies

```text
E_r<=7(N_cut-1)   for every r.
```

Thus its selected levels r_n satisfy E_(r_n)<r_n/10 for n>=3.
The set avoiding the same events has positive probability in
primitive-sign space and maps injectively to an uncountable
source class. No practical running-time estimate is claimed
for the effective seed algorithm.

**Held links.** At author standing, the source, all-scale
low-collision property, qualifying jumps, integral height and
modular escape are proved together. Its aperiodic outputs also
have irrational F(128/243), by L797's four-term relation bound.
The construction therefore supplies the occurrence of a
bounded-weight alternative, not just its conditional consumer.

**Pair-balanced composition.** Set
`d_(2j)=2+xi_j`, `d_(2j+1)=3-xi_j`, with
`a_j=(-1)^(xi_j)`. The selectors meet Theorem SM(a) with c=0.
Its SM0--SM2 proof, including the candidate THEOREM U and
I.5/(0.1) seed identification, excludes a positive integer
realizer. Alternatively, irrationality excludes the rational
value required by U. Both compositions inherit the author
standing of those interfaces; no L683 premise is used.

**Separate extension.** The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/nested_antiperiodic/three_block_transfer|three-block
transfer]] substitutes the depth words 223 and 322. It proves a
different forcing criterion, with modulus 1163 and contraction
1024/2187, and excludes the constructed sources after this
substitution. Aperiodic substituted words contain four consecutive
depth-two blocks, so this class is outside pair balance. This
does not extend the original 115-modulus statement by relabeling:
the new affine identity and forcing constants are derived there.

## Exact finite discriminator

The retained literal b and c seeds have lengths 121 and 98.
Their 1314-sign prefix has reduced reference denominator degree
438 over F_5. The actual difference complexity changes from
437 to 438 at input length 875, giving r=438. Direct ranks
are 438 and 439.

The integer selector is

```text
Q=1+X^196+X^242+X^438.
```

The complete signed-run scan has maximum rational upper-score
numerator 8918, so `E_438<8918/250<438/10`. Separate recurrence
rank checks verify both complexities. The first three period
pairs are checked by the exact search; later sign prefixes and
the effective infinite seed choice are not generated.

The finite example is not asserted to equal the computable
source. Its role is to test simultaneous local eligibility of
the construction; the infinite quantifiers are proved on L773.

## Failed transfers and what remains open

Using arbitrary first-stage random seeds as though they already
satisfied E_r<r/10 is invalid. Early accidental signed
agreements can violate that finite cutoff despite eventual
bounded scores. The construction uses an all-scale graph proof
and an effective cutoff, not extrapolation from the successful
literal seed.

Copying both channels with one common anti-period would also
fail the intended separation: the whole source prefix would
have a long signed agreement at twice that channel length.
The different coprime periods are what make at least one
channel contribute nonloop constraints for each even lag below
the retained length.

The earlier
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/cyclotomic_alternative/_index|cyclotomic
alternative]] provides other sufficient outputs but leaves their
uniform production open. Here the recurrence is constructed
with the source. That resolves the all-scale eligibility problem
for this designed class; it does not prove an inverse theorem
for an arbitrary short-pair space.

The hardest original obligation is still an integral escaping
vector at a fixed exponential rate c<5, or an entire rational
span of integral vectors at that rate, at unbounded qualifying
levels for every residual source. A common factor of maximal
minors would help only with a quantitative spanning conclusion;
a degree bound or a bound on one vector is insufficient.

Beyond the separate three-block calibration, a variable total
depth changes the contraction from block to block. The same
Toeplitz kernel is then no longer automatic. A further extension
must construct the altered coefficient system and prove its
degree, order, height and arithmetic nonvanishing together.
The fixed-composition substitution does not cover these words.
Full pair-balanced selection, unrestricted P5 and L528 remain
open.
