---
name: theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections
desc: |
  Every finite list of at least two distinct maps has an
  attainable split isolating one index.
  The coalescence metric has strict negative type. Under the
  Subspace Theorem the affine sections of a mark and the
  constant one are linearly independent over real rational
  functions exactly when the mark has positive variance.
tags: []
sources:
  - "H. P. Schlickewei, On products of special linear forms with algebraic coefficients (1976), p. 395, Theorem 4.1, (4.1)"
id: L14562
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 and the distinct maps, attainable
  splits, weights and distances of L14561. Some attainable
  split has just one index on one side. For any nonzero real
  vector c of sum zero, Q(c)=-sum_ij c_i c_j d_ij / 2 is positive.
  For the following conclusions assume the finite-place rational
  Subspace Theorem. A mark f is bounded real on the positive
  integers with f(Tx)=f(x) outside a finite set and zero on
  nonpositive arguments. Let V be its natural variance. Put
  gamma=1-(log_2 3)/2 and kappa=Pr(Z differs from Z') for
  independent draws from its natural law. The functions 1 and
  all sections f(3^a n+I) for integers a>=0,I are linearly
  independent over R(n) iff V>0, identifying functions equal
  for all sufficiently large n. For V>0 this still holds
  if identities may fail at o(X/sqrt(log X)) n through X.
  For fixed real polynomials P_i not all zero with sum zero,
  the count of n in [1,X] with sum_i P_i(n) f(alpha_i(n))
  nonzero, divided by X/sqrt(log_2 X), tends for V>0 to
  2 sqrt(gamma/pi) kappa times the sum of w_A for which
  sum_{i in A} P_i is a nonzero polynomial. This limit is
  positive. For constants c_i of sum zero, the sum through X
  of the squares of sum_i c_i f(alpha_i(n)), with the same
  normalization, tends to 4 sqrt(gamma/pi) V Q(c). The
  independence and support assertions hold also for unbounded
  nonconstant real f invariant at every positive integer.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13901, L14132, L14134, L14401, L14561]
created: 2026-12-24T09:48:43Z
updated: 2026-12-24T10:15:17Z
---

# theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_proof|_proof]]: Find one rational input with just one image reaching zero.
Its count stays bounded while the other counts grow at least
linearly. Comparing pair distances after this prefix forces a
singleton split. Count balanced relations on each split.

***

Let $T(2x)=x$, $T(2x+1)=3x+2$. For a finite family of at least
two distinct maps $\alpha_i(n)=3^{a_i}n+I_i$ with integer
$a_i\ge0,I_i$, use the attainable splits and weights of
[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]]. Coalescence requires agreement in site and in the
number of odd steps after addition of $a_i$.

## Separating one index

Some finite prefix gives two coalesced groups of which one
is a singleton. The index is chosen by the proof. For real
$c_i$ of sum zero,

$$
 Q(c)=-\frac12\sum_{i,j}c_i c_j d_{ij}
     =\sum_A w_A\left(\sum_{i\in A} c_i\right)^2.
$$

This is strictly positive for nonzero $c$, the property called
strict negative type. These two conclusions use only the fair
part of the pair and split laws.

## Independence with exceptions

For the rest assume the finite-place rational Subspace Theorem.
A mark $f$ is bounded real on the positive integers with
$f(Tx)=f(x)$ outside a finite set. Put it equal to zero on
nonpositive inputs. Write $V$ for its natural variance and
$\kappa=\Pr(Z\ne Z')$ for independent values of its natural
law. Let $\gamma=1-\tfrac12\log_2 3$.

The constant one together with all the affine sections
$f(3^a n+I)$ indexed by $a\ge0,I$ is linearly independent
over $\mathbb R(n)$ if and only if $V>0$. We identify functions
equal for all sufficiently large $n$. For positive variance
one may even allow a proposed identity to fail at
$o(X/\sqrt{\log X})$ integers through $X$.

For real polynomials $P_i$ of sum zero, not all zero, put
$S_A=\sum_{i\in A}P_i$. If $V>0$, then

$$
 \#\{1\le n\le X:\sum_i P_i(n) f(\alpha_i(n))\ne0\}
 \sim 2\sqrt{\gamma/\pi}\,\kappa
    \left(\sum_{A:S_A\ne0}w_A\right)\frac X{\sqrt{\log_2 X}} .
$$

For constant coefficients of sum zero,

$$
 \lim_{X\to\infty}\frac{\sqrt{\log_2 X}}X\sum_{1\le n\le X}
       \left(\sum_i c_i f(\alpha_i(n))\right)^2
       =4\sqrt{\gamma/\pi}\,V Q(c).
$$

Independence and the support asymptotic extend to every
nonconstant real function invariant at all positive inputs,
even if unbounded. The second moment claim concerns bounded
marks only.

## Visit indicators

The indicator of visiting five gives an example of independence.
For the indicator of reaching one, an identity between sections
indexed by distinct affine maps, with coefficients in $\mathbb R(n)$
not all zero,
exists precisely when every positive integer reaches one.
This extends the two-section comparison of [[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559]]. It
does not establish such an identity.

## Standing

Proved at tier 0. The [proof](_proof.md) gives the derivation.
No verification record for a higher tier is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]] expresses the distance and the leading probability
of a disagreement by split weights. The fair count estimate
in [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]] bounds the error after a prescribed prefix.
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]] at modulus one forces a mark of zero variance to be
constant at sufficiently large integers prime to three.
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]] gives positive density of every component for the
invariant case. [[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]] gives the two positive densities
needed for the example of visits to five.
The assertions on sections use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
through the cited inputs. The library records a check of the
printed statement. In Schlickewei's formulation take rational
forms and the full number of forms at each finite prime.

## How to verify

Check the extremal preimage with the reduced denominator held
fixed. Apply the triangle calculation to the smallest adjusted
count outside the distinguished path. For a proposed relation
apply strictness only after discarding zero coefficients.

## Roadmap

For ordinary translations alone the [[theory/models_computation/tao_power_rate/L14565_translations_and_recurrences_of_a_mark/_index|criterion]] is eventual
constancy. For the indicator of reaching one the question is
to construct an identity or to exclude every such identity.
