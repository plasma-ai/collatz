---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/denominator_classes
title: Structured denominator classes
desc: |
  Narrow exponent bands and a tight distribution of factor
  degrees give signed, priced model exclusions. An exact word
  count prevents a uniform sparse-support supplier.
tags: []
sources: []
created: 2026-10-20T21:17:59Z
updated: 2026-10-20T21:17:59Z
---

# Structured denominator classes

This author-recorded argument by Plasma AI supplies further
literal non-equality classes for the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/_index|arithmetic-cover
sketch]]. The target remains a cover of every remaining
logarithmic-depth profile. These classes do not yet give
that cover.

## The evaluated classes and their price

Let d,M tend to infinity, D=3^d, x=2^a and q=x/D in
a fixed compact subinterval of (0,1). For nonzero integer
polynomials Q with degree O(M) and log coefficient height
o(Md), consider two conditions.

- The support lies in a fixed number of intervals of
  exponents, each of width o(M).
- In the irreducible factorization over Q, counted with
  multiplicity, the fraction of degree in factors of
  degree greater than T has limiting upper bound tending
  to zero as T tends to infinity.

The second condition permits dense denominators. A product
of arbitrarily many factors of uniformly bounded degree
satisfies it. It concerns degree mass, not the number of
exceptional factors.

[[theory/g1_tower/L767_structured_denominator_evaluation/_index|L767]]
proves for either condition that, when Q(q) is nonzero,

```text
log max(1,1/|Q(q)|)=o(Md).
```

The same bound holds after all factors Dz-x have been
removed. This removal costs no coefficient height:
division by one such factor reduces the coefficient norm
by at least D-x. In the first class, separated evaluated
bands force a common rational root to occur in each band,
so removing it preserves the band structure.

For the actual logarithmic family take
M=ceil(8k/d), ell<=5M/8+o(M), log C=o(Md), and a
contact-M row (P,Q). The candidate

```text
xi=-(1-2^d/D)P(q)/Q(q)
```

then has log max(1,|xi|)=o(Md). By
[[theory/g1_tower/L766_height_adapted_rational_model_exit/_index|L766's
signed real-growth conclusion]], a rational original seed
has log|y_k|=E_k log 2+O(1), with
E_k>=Md/8+o(Md). Thus xi is not the literal y_k=Z_k-1,
irrespective of either sign.

[[theory/g1_tower/L768_structured_denominator_model_exit/_index|L768]]
carries this separation through the integer form,
including zero evaluated pairs. Its base-two precision
minus height is at least

```text
[(3/8)(log_2 3-1)+o(1)]Md.
```

All of these prices refer to the same forward window.
No preceding-run certificate is needed once the
denominator belongs to one of these classes.
L768 applies to a formal contact row and its common-factor
divisions. Applying the evaluation theorem after a cheap
arithmetic-degree reduction requires retaining the original
contact row's literal form and price separately, since that
reduction need not preserve formal contact.

## Why the near-unit argument applies

For the first class, pass to a subsequence and merge bands
whose starting positions divided by M have the same limit.
Write Q=sum z^t_i B_i, where deg B_i=o(M). The entire
rational value B_i(q) has height exp(o(Md)).
Discard zero band values before any valuation comparison.

Different surviving bands have 3-adic valuations separated
by order Md. This proves nonvanishing of every subsum,
after all tied-face cancellations inside each B_i have
already been performed. Normalize by the first monomial.
The first resulting summand has height exp(o(Md)); the
other summands have height exp(Theta(Md)) and outside-S
height exp(o(Md)), for S={infinity,2,3}.

These are the literal hypotheses needed for the full
near-unit form of
[[../library/corvaja_zannier_2002_subspace_applications/theorem_4|Corvaja–Zannier
(2002), Theorem 4]], at the real place. They rule out a
loss exp(-eta Md) for any fixed eta>0. The argument uses
a fixed number of summands, its scalar-product height,
and the nonvanishing of subsums. Finite outside-prime
support by itself would give none of these estimates.

For the factorization class, a fixed-degree version of
the same argument is uniform over factors whose
coefficient logarithm is at most epsilon d, with epsilon
chosen after the desired loss. The total logarithmic
height of the integer factors is at most log C+O(M).
Only o(M) bounded-degree factors can exceed that threshold.
The high-degree tail has small total degree by hypothesis.
The elementary rational lower bound prices both exceptional
parts. The number of factors may grow; the dimension in
each application of the source theorem remains fixed.

The source's primary notation and statement are on printed
pages 320 and 324. The result is used as a published
theorem. This construction does not use the unresolved
analytic coset-cover consequence, a growing-dimensional
version, L765, or L699.

## A sparse-support supplier is insufficient

The natural attempted completion is to demand a
narrow-band denominator from every dyadic contact kernel.
[[theory/g1_tower/L769_sparse_dyadic_contact_count/_index|L769]]
rules out this unconditional completion.

Among the 2^(M-1) dyadic coefficient words, the number
having any degree-L contact-M row whose denominator
has at most s nonzero coefficients is at most

```text
2^(L-1) sum_(j=1)^s 2^j binomial(L+1,j).
```

The bound permits arbitrary real coefficients and no
height restriction. For L<=rho M with rho<1 and s=o(M),
the proportion is at most 2^(-(1-rho)M+o(M)).
A fixed collection of o(M)-width bands has s=o(M), so
linear algebra alone cannot supply that structure for
every word.

The proof fixes a prefix and a denominator support.
Every genuine binary choice cuts an affine coefficient
space by one dimension, leaving at most 2^(s-1)
continuations. It also includes denominators divisible
by a power of z. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/evidence/_index|finite
controls]] include a degree-seven, contact-twelve space
of dimension four with no two-term denominator.

This settles the proposed unconditional sparse supplier,
not the combined cover. It leaves open whether the
actual preceding-run arithmetic rejects all profiles
outside this class, and it says nothing against the
dense factorization class. A useful replacement must
connect to those actual survivors rather than infer
universal coverage from a word count.

## External carries and the remaining link

One attempted supplier uses a much longer plateau window,
degree L close to M, and Q=(1+z)^(L-s) S with deg S<=s.
There are M-L-1 homogeneous contact conditions on S.
Choosing s larger than M-L by a fixed factor gives
dimension slack, and can make s=o(M) when M is of order k.
The high-degree factor mass then is o(M), even though S
itself has no controlled factorization.

This does not transfer the theorem's price to that longer
window. The usual coefficient bound and the elementary
estimate |S(q)|>=D^(-s) give a model-size cost containing
s d log_2 3 plus nonnegative height terms. Cleared-form
precision already needs (M-L)d log_2 3>E_k, before
paying those other terms. Since s>M-L, these particular
bounds cannot also put the model below 2^E_k.
The qualitative o(Md) evaluation theorem is too weak
when E_k is only of order M. A sharper evaluation
theorem for the remaining factor S, or a different
numerator estimate, would be a new required ingredient.
This is a failure of the stated padding argument, not
a proof that every padded row is unusable.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/profile_comparison|proper
predecessor recurrence]] determines at most one admissible
preceding bit at each step. Its lower coefficients can
retain size of order 2^delta C, while its top coordinate
has a contracting real multiplier and a forcing term
depending on recent bits. This does not give a polynomial
bound on the number of possible integer states or on
surviving history length.

The generic real contraction horizon is still
delta d log_2 3+log_2 C. Cases that fit inside the available
past were already covered by the real-size exit.
Likewise, sufficiently long 3-adic history can identify
at most one rational candidate at a prescribed height,
but uniqueness does not prove that the actual candidate
is absent. These arguments leave the external-past
supplier unresolved.

The remaining obligation is now explicit: for every
balanced, externally compatible profile outside the
existing size exits, either produce a failing actual
past congruence or produce an affordable contact row
with a proved denominator evaluation bound. Narrow
bands and a tight factor-degree distribution are two
sufficient conditions for the latter. No result forces
either one on the remaining dense rows with a positive
fraction of degree in unbounded-degree factors.
