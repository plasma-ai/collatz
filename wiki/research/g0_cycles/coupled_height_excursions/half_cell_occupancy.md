---
name: research/g0_cycles/coupled_height_excursions/half_cell_occupancy
desc: "The selector reduces to half-cell occupancy; integer forcing controls refute a covariant supplier while isolating ordinary unit sum closure."
tags: []
sources: []
created: 2026-10-26T12:54:00Z
updated: 2026-10-26T20:18:01Z
---

# research/g0_cycles/coupled_height_excursions/half_cell_occupancy

***

The target is the [restricted literal selector](_index.md). Write Occ_d(t,a)
when the odd 3x+d map has a positive integer cycle represented by a
positive word of length t and total a. The presentation need not be
primitive. For the original problem d=1.

## The complete target and its open link

[[theory/g0_cycles/L2111_half_cell_target_equivalence/_index|L2111]] proves
that for a nontrivial primitive integer source with totals (2t,2a), any
witness to Occ_1(t,a) automatically has a smaller primitive period,
shares no value with the source, and avoids 1. Finite enumeration selects
such a word if it exists. Thus the unresolved assertion is exactly

$$\operatorname{Occ}_{1,\mathrm{primitive},\mathrm{nonconstant}\ |h|}(2t,2a)
\ \Longrightarrow\ \operatorname{Occ}_1(t,a). \tag{H}$$

The coupled identities and affine correction transport supply possible
methods for H; they do not supply its conclusion. A common denominator
coprime to D is sufficient for the affine consumer, but is not a further
condition on every target. If g=gcd(2t,2a), H is equivalent to obtaining a
shorter same-slope cell at some level dividing g/2. The unrestricted
shorter-cell assertion also permits other levels. Its converse to H and
any strict-weakness classification remain unproved.

The first exclusion route has two separately open suppliers: passage from
an arbitrary source's seed intervals to controlled return words, and
unbounded ordinary closure for those words. The [minimum arithmetic](minimum_arithmetic.md)
closes arbitrary A/B order below an explicit count; the [recursive-pair
consumer](recursive_pairs.md) closes unbounded counts in its proved grammar.
Neither supplies the full source representation or H.

The [context-spacing consumer](context_spacing.md) excludes every ordinary
macro closure with relative spread at most 1+N^9, under the qualified
logarithm premise. Its residual consists of large ordinary excursions;
finite searches for comparison-map sources do not prove that this residual
or the constructive half-cell route is unrepairable.
The [unit-forcing laboratories](unit_laboratories/_index.md) retain exact
finite multiplier and Gaussian searches, including their completeness
bounds and the primitive-period check that excludes repeated presentations.

## A covariant attempt and an exact failure

Consider a primitive ordinary integer 3x+d source and divide its values
by d. This is one positive rational literal +1 cycle. The actual integer
coordinates S^(d), U^(d) become S=S^(d)/d and U=U^(d)/d. The latter
condition must not be confused with ordinary integrality of U^(d), which
is automatic for an integer source.

Antiperiodic unit closure gives M*U_i an integer, where M=2^a+3^t.
Also d*U_i is integral. Hence gcd(d,M)=1 ensures ordinary unit U.
Periodic unit closure gives D*S_i an integer, with D=2^a-3^t. When the
source has no common factor with d and gcd(d,M)=1, its full closing
equation implies d divides D. A fair target in the same 3x+d map would
require

$$\frac Dd\mid\rho(v),\qquad |v|=t,\quad\sum v_i=a. \tag{C}$$

One possible repair of the selector was that full integer closure at
forcing d, together with ordinary unit differences, forces (C).
[[theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/_index|L2113 refutes this supplier]],
including the following natural extra conditions:

| Proposed repair | Exact test | Result |
|---|---|---|
| All normalized source values exceed the nontrivial integer floor 5 | d=125, minimum 899/125>7; empty cell (37,59) | False |
| Keep only small sign-change seeds | The same source has one +1/-1 sign-change seed per half at height three | False |
| Require squarefree or prime forcing | Prime d=251, minimum 1445/251>5; empty cell (25,40) | False |

The first source has primitive totals (74,118) and gcd(74,118)=2. Thus
there is no shorter occupied integral cell anywhere on that same ray.
The second has primitive totals (50,80). In both cases the sum coordinate
has denominator exactly d at every phase, while U is ordinary throughout.
All data belong to the same closed source and all its inverse congruences
hold. These are not independent coordinate loops or finite unclosed paths.

The exclusions are complete. The target product bounds its minimum below
6221 or 7986 respectively. Exact iteration of all 3110 or 3993 smaller odd
starts gives no required return. The [retained proof and evidence](../../../theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/_refutation.md)
state the power inequalities, complete return lists and every normalization.
No probabilistic interpretation of target counts is needed.

There is also a distinction between existence and the natural coordinate
choices. The primitive 3x+47 cycle through 49 has half totals (8,14),
D=9823, M=22945, and ordinary unit U. It has 20 fair target words among
the 1716 positive ordered (8,14) words. At every source cut take alpha,
beta, and the shorter-exponent half window with its final exponent raised
by |h|. These form eight cyclic word classes, none with a fair target.
The [retained comparison input](../../../theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/evidence/assets/natural47.json)
and the same evidence entry point check the complete counts. Thus an
occupancy premise alone would still require a different choice rule; the
three natural families do not suffice even where a fair target exists.
This source does not satisfy L2113's stronger normalized minimum condition.

## The repair that retains the original problem

Requiring ordinary unit S at one phase, with ordinary U there, restores an
ordinary unit source. Indeed, solving for the two physical coordinates
expresses them as integers divided by powers of two. Each phase of a
rational literal +1 cycle already has denominator dividing the odd full
conductor 2^(2a)-3^(2t). Its denominator must therefore be one. Ordinary
integrality propagates around the source by the exact equations and the
same odd-denominator argument. This proves the repair's content; it does
not prove H from that content.

The forcing controls therefore distinguish the live premise precisely:
ordinary S in unit forcing cannot be replaced by actual integer S^(d),
unit U, positive values above five, or the small-seed structure. A proof
must use the full ordinary unit sum closure, or another hypothesis that
these witnesses fail. Neither counterexample refutes H, and neither
shows that an argument using the missing premise is impossible.

The [forcing-59 control](../../../theory/g0_cycles/L1075_forcing_59_short_cycle_control/_index.md)
fails unit U-integrality and addresses a weaker source package. L2113
keeps that premise and still has no fair target. The integral-S counterfeit
in [[theory/g0_cycles/L1081_integral_sum_half_target_supplier/_index|L1081]]
fails on the other coordinate. Both checks are needed before treating one
coordinate's closure as a substitute for the other's.

## Algebraic source tests and the ordinary integer boundary

[[theory/g0_cycles/L2119_split_prime_half_cell_selection/_index|L2119 refutes a split-prime ring extension]]:
full unit-forcing integral source coordinates and inverse congruences
in Z[pi], pi^2=pi-2, coexist with empty half cells. The ring is norm
Euclidean with units plus and minus one, but has no real order; its
sources have a=2t and the multiplier is a unit times a prime square.
Those are not ordinary integer sources.

[[theory/g0_cycles/L2120_ordered_prime_half_cell_countermodel/_index|L2120 supplies a different ordered algebraic model]]
with positive source values above 47, prime base and multiplier, strict
subcriticality, a<2t and the usual deep inverse order at the multiplier
prime. Its half cell is still empty. Here every normalized nonzero U
has real absolute value below one, exposing an exact failure of the
ordinary discrete lattice premise. No Euclidean or two-unit assertion
is made for this second ring. Properties of these two different models
cannot be combined into one purported counterexample.

The [joint-conductor legal-word test](joint_word_kernel/_index.md)
retains ordinary scalar arithmetic. Its proposed positive kernel has
failed relaxed factors and forcing controls, while the full unit-source
supplier remains unknown. Neither algebraic extension refutes H or
proves that all globally compatible corrections are impossible.
