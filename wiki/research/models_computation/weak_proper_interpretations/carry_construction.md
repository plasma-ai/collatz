---
name: research/models_computation/weak_proper_interpretations/carry_construction
desc: "The nonnegative row-growth criterion is excluded; its exact carry algebra and singular counterexamples remain useful boundaries."
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-11-17T00:21:39Z
---

# research/models_computation/weak_proper_interpretations/carry_construction

***

## The finite sufficient system

[[theory/models_computation/weak_proper_interpretations/L5327_carry_comparison_criterion/_index|The carry-comparison criterion]] asks for nonnegative
F,T,B_0,B_1,B_2, alpha>=0 nonzero, beta>0 and lambda>1. Its three initial,
six carry and two terminal inequalities give weakness, and strict digit
row growth gives uniform properness. A solution would orient all eleven
mixed rules and prove boundedness. [[theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction/_index|The positive-terminal spectral theorem]]
proves that no such solution exists, even on singular or reducible strata.
Its proof uses canonical weakness and row growth without carry relations.

## What the algebra forces

Put M=F+T and S=B_0+B_1+B_2. [[theory/models_computation/weak_proper_interpretations/L5328_carry_slack_rigidity/_index|The carry slacks sum to [M,S]]].
If M is irreducible, positive left and right Perron vectors make every
nonnegative slack vanish. This converts inequality synthesis to exact
algebra on that stratum. Reducible M can retain off-diagonal slacks.

When F,T,B_0 are invertible, [[theory/models_computation/weak_proper_interpretations/L5329_invertible_carry_normal_form/_index|the exact normal form]] is

    U=F^-1 T, F^-1 U F=U^2, B_0^-1 U B_0=U^3,
    B_1=B_0 U, B_2=B_0 U^2, A_b(n)=F^L U^(n-2^L).

Its finite root-of-unity phases cannot be suppressed: the evidence gives
a representation with a nontrivial fifth-root phase. The normal form
produces polynomial profiles on each finite length/residue phase.
[[theory/models_computation/weak_proper_interpretations/L5330_positive_core_carry_obstruction/_index|The positive-core theorem]] combines these profiles with
positive matrix growth and actual finite odd prefixes. Irrational
translation of the binary mantissa then contradicts a fixed-factor weak
comparison. This uses a continuous circle, not a finite additive control.

Stable-image arguments extend the exclusion to irreducible tuples with
both digits invertible, even when the carries are singular, or with all
carries invertible, even when the digits are singular. Separate rank-one
arguments exclude either digit having rank one. [[theory/models_computation/weak_proper_interpretations/L5331_two_state_carry_obstruction/_index|Every one- or two-state tuple is excluded]],
including reducible boundary cases and arbitrary allowed alpha,beta.
The result is about this criterion; signed quadratic pairs are outside it.

## The common-core repair fails exactly

[[theory/models_computation/weak_proper_interpretations/L5332_no_core_carry_counterexample/_index|The rational four-state tensor witness]] has positive digits
of rank two, exact carries of ranks (2,4,2), and row growth at least 21/8.
Its two digit images have zero intersection. Thus exact carry algebra and
positivity do not force any common invertible core.

It is also not a successful certificate. Its initial B_1 comparison fails
for alpha=e1; more generally a common positive left eigenvector bounds
every allowed scalar value above and below by fixed multiples of 4^L.
The finite families 2^k-1 -> 3^k-1 then contradict weakness. This is the
first test of a moving-image extension: the universal common-core lemma
is false, while this particular two-image model is fully excluded.

The reset-factor images are span(u) and span(x), so every nonempty tensor
word has one of exactly two images. Each digit maps each of these spaces
onto its own image. A finite diagram of images is therefore a concrete
replacement for the false common-space assertion. The example only tests
that idea; it does not show all singular carry tuples have finitely many
images or have the profiles needed by the positive-core argument.

## Exact first test in dimension three

The 32 fixed positive integer matrix pairs in
`evidence/assets/carry_pairs.json` have rank types (2,2), (2,3), (3,2),
and (2,2) with a common kernel, eight pairs of each type. For each fixed
pair the six exact carry equations form a homogeneous linear system with
27 unknown carry entries and 54 scalar equations. Exact elimination gives
rank 27 for all 32 systems. Only B_0=B_1=B_2=0 is possible there, which
fails the initial comparisons. The research evidence rechecks the stored
matrices, their rank types, and these linear ranks. It certifies full rank
modulo the prime 1000003, which proves full rank over the rationals; this
avoids expensive symbolic rational elimination.

This excludes these pairs only. It does not exclude any entire rank
stratum or bound the dimension of a successful model. The consequence for
synthesis is to parameterize nonzero carry solutions before optimizing
the boundary inequalities, rather than treating generic positive digit
pairs as promising candidates.

## Exact remaining boundary

The spectral exclusion L5335 closes this entire row-growth construction,
so a moving-image parameter search cannot supply its missing model.
The common-core counterexample and generic carry ranks remain exact
boundaries of the algebraic approach, not surviving certificate strata.

The broader reduced construction remains open after changing the format.
Positive terminal nonnegative values at block-sum radius two might have
polynomial properness; terminal zeros are outside the averaging theorem.
General signed readouts and mixed counter dynamics have different exact interfaces. Real min-plus values with arbitrary support are excluded by [[theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction/_index|the endpoint-matched rate argument]]. The tested counter continuation, recorded in the [[research/models_computation/weak_proper_interpretations/counter_construction|counter invariant note]], is excluded by [[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|L8281]].
