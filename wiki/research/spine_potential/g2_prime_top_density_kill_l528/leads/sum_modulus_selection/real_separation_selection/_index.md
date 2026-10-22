---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/real_separation_selection
title: Mixed-coefficient real separation and periodic completion
desc: |
  A norm-one mixed-sign construction works at unbounded normal levels of
  a fixed paired source class. Taylor-value prescriptions have an all-pair
  height obstruction. General fixed-source real selection remains open.
tags: []
sources: []
created: 2026-10-21T22:59:15Z
updated: 2026-10-21T22:59:15Z
---

# Mixed-coefficient real separation and periodic completion

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/real_separation_selection/construction|construction]]: Proves a mixed-sign norm-one construction at unbounded normal levels of
a fixed paired source class, an all-pair lower bound for Taylor-value
interpolation, and the limits of two-term denominators.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/real_separation_selection/evidence/_index|evidence/]]: Reconstructs primitive centered pairs, contact, normality, actual degree,
height and real tail certificates; checks Taylor-value arithmetic and
the full two-term exclusion on the multi-term repair.

***

The attempted theorem supplies one integral mixed-coefficient order pair
whose original centered height, actual degree and strict real separation
hold together at unbounded aligned normal levels of one fixed source.
The deciding tests are an all-pair height lower bound for a prescribed
value, and the actual occurrence of enough contact for a rational model.
The first test rules out every finite Taylor-value prescription. The
second supports a complete norm-one construction on a fixed paired
source class, while leaving its extension to the general positive
literal source open.

**Standing.** Author investigation by Plasma AI. The arguments in
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/real_separation_selection/construction|the construction and failure proofs]]
and the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/real_separation_selection/evidence/_index|exact witnesses]]
have author standing only. There is no independent verification or
claim-tier promotion. This page is the editable proof sketch and short
account; the companion proof gives the full derivations.

## Exact target and contribution conventions

Keep one infinite binary eta, with 0 denoting literal 222 and 1 literal
322, actual individual depths, and one even shortcut after each depth.
Set `S_j=sum_(i<j)eta_i`, `b_j=(2/3)^S_j`, `F=sum b_j X^j`,
and `x=512/729`. A hypothetical positive literal realization has one
fixed anchor Z_0, `A=217-128Z_0<0`, and `F_2(x)=A/217`.
The real sum `F_real(x)>0` is a different evaluation.

Normal s means `det(b_(i+j+1))_(0<=i,j<s)!=0`. Put
`r=ceil((2s-1)/3)`, `N=3r+1`, `d=2r`, and `H4=(2r+1)^16 3^(4r)`.
The integer vector u belongs to the original degree-d centered lift of
[[theory/g2_divergence/L778_centered_weighted_short_span/_index|L778]].
Its pair satisfies `QF-P=O(X^N)` and has actual degree
`D=max(deg Q,deg P)<=d`; smaller pairs are padded, never recentered.
The target is, for fixed K>0,c>=0,

~~~text
||u||_infinity <= K(2r+1)^c729^(d-D)H4,
Q(x)!=0,
|Q(x)F_real(x)-P(x)| < F_real(x)|Q(x)|.
~~~

The last inequality forces `0<P(x)/Q(x)<2F_real(x)`, escaping the
negative source line. One pair at unbounded favorable normal levels
suffices. Neither every level nor a short full basis is demanded.
Constants and source must stay fixed along those levels.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/_index|actual-degree consumer]]
is rederived in the companion proof: the contradiction ratio is at most
a fixed polynomial times `(3^18/2^29)^r`. Its threshold depends on
the fixed anchor. L777, L778 and that comparison remain author tier 0.
No conclusion here is equivalent to full L528. The original-sign c<5
selector, actual same-prime full/untrapped jumps, low-collision residual
and P5 remain distinct obligations in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/integrated_selector_sketch/_index|integrated selector sketch]].

## Current proof map

| Link | Standing and consequence |
| --- | --- |
| Literal seed identity and general normal-index framework | Held at author tier 0 in [[theory/g2_divergence/L777_uniform_weighted_order_height/_index|L777]]. |
| Original centered integral lift and actual-degree forcing | Held at author tier 0 in L778 and the degree-budget account; the consumed estimate is proved again here. |
| Positive evaluated ratio implies escape | Elementary, provided Q(x)!=0 and the strict real inequality holds for the same pair. |
| Prescribe value one, then a finite Taylor value | Exact mixed-sign pairs exist in the retained normal controls, but the entire prescribed-value family has an exponential height excess. Rejected as an unbounded supplier. |
| Periodic completion of a paired source | Proved here under the explicit gap condition; primitive centered norm one, actual degree, contact, normality and real inequality all hold together. |
| Supply those model gaps on every relevant source | Open. A source-only extension through arbitrary two-term denominators is false, even within paired sources. |
| Allow unrestricted denominators and let the value vary | Exact multi-term norm-one repairs survive a finite no-two-term control. Their same-source unbounded height and real-error selection theorem remains open. |

## What the construction supplies

For paired sources `eta_(2j)=rho_j`, `eta_(2j+1)=1-rho_j`, one has

~~~text
F(X)=(1+X)/(1-(2/3)X^2) - (X/3)sum_(j>=0)rho_j((2/3)X^2)^j.
~~~

Suppose rho_h=1 and its next one is at k. Truncate only the rho
series after h and keep the rational alternating tail. The resulting
pair has denominator `1-(2/3)X^2`, numerator degree s=2h+3,
and exact contact 2k+1. If

~~~text
2k+1 >= 3ceil((4h+5)/3)+1,
~~~

its original centered coordinates are exactly `u=e_0-e_2`.
Coprimality proves that this same s is normal. A positive geometric
tail bounds the real error strictly below F_real(x). Thus every fixed
paired source with unbounded such cutoffs has the required pair on
unbounded aligned normal levels, with K=1,c=0.

For a concrete infinite example, let rho_j indicate powers of three.
At `h=3^ell`, ell>=1, the next one is k=3h, so the condition
holds at every such cutoff. The same aperiodic eta is used throughout;
its ones have density one half and its runs have length at most two.
Its numerator has mixed signs. This is an actual fixed-source theorem,
not a collection of finite prefixes with changing anchors. If this
source had a positive infinite literal realization at any fixed anchor,
the consumed comparison would contradict these pairs. No such realizer
is asserted.

## Failed suppliers and the replacement decision

**Prescribed value one.** Contact and degree can be met rationally, and
the primitive integer vectors at small normal controls pass the real
test. At larger controls they exceed the allowance. The decisive result
is not the displayed vectors: every pair with P(x)=Q(x)!=0 has
normalized height at least
`(2^29/3^18)^r/[2(2r+1)^17]`. The prescribed value one cannot
be made cheap merely by choosing a different basis vector in that
same family.

**Prescribed Taylor value.** Moving the target to
`tau_M=sum_(j=0)^M b_j x^j` improves its two-adic approximation
but gives the exact reduced denominator `3^(6M+S_M)`. Charging it
adds the factor `(729/512)^M(3/2)^S_M2^(-eta_M)` to the lower
bound before replacing its last factor by one half. The obstruction
holds even when M depends on r. More precision is therefore the wrong
repair. Let the evaluated value be selected by the integral pair.

**Periodic completion without a source condition.** The norm-one
construction succeeds because an actual stretch of the coefficient
recurrence supplies the missing contact. That stretch has not been
derived from the general positive-source hypothesis. A probability argument proves the
existence of a single infinite paired source with no denominator of
at most two terms at any r>=128, at any height. This covers every
shift, period and rational coefficient in that family. It rules out
its unrestricted source-only extension, not the hypothetical
positive-realizer subclass or all mixed-sign pairs.

**Unrestricted short-kernel selection.** At a normal r=31 control
with no two proportional contact columns, a multi-term primitive vector
of norm one has actual degree D=62 and a mixed-sign numerator. Its
strict real inequality is certified for every binary continuation of
that control. The finite repair survives; the general inference from
contact and a short-vector theorem does not. The available automatic
lower bound on nonzero |Q(x)| is too weak to compare with the real
tail. A source-sensitive lower bound, or a direct integral selection
inside the real cone, is still needed. Neither dimension nor this
finite witness is an unbounded theorem.

The inherited
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/reciprocal_series|reciprocal failures]]
remain distinct: truncation misses contact after 2r+1; zero-tail
Schur interpolation has excessive actual degree and unpaid parameter
denominators; coefficientwise nonnegative numerators are impossible in
a qualified small normal control. Periodic completion repairs contact
and final degree through a proved recurrence and explicitly pays its
integer normalization. It does not revive those stronger suppliers.

## Next discrimination and remaining scope

The hardest link is an unbounded favorable-level selection theorem
for the free integral order lattice of the same hypothetical positive
literal source, with a real-error comparison and the original centered
height paid simultaneously. The next useful question is whether the
positive-source hypothesis forces enough recurrence structure, or
whether a multi-term selection can control its evaluated denominator
without prescribing a costly rational slope. A new theorem must state
which of these source conditions it proves; another successful finite
word does not decide it.

The exact evidence retains all displayed primitive vectors, reconstructs
P and Q, verifies normality, order, actual degree, centered height and
strict tail intervals, and checks the full two-term exclusion on the
finite repair. The infinite conclusions come from the proofs. No
independent review, general escaping-height theorem or L528 solution
is claimed.

## Mechanisms not in this map

**Paired-series reduction with many denominator terms.** The attempted
theorem would construct small integral B,A with controlled positive
evaluation for `B(Y)E(Y)-A(Y)` at `Y=(2/3)x^2`, then transport them
through the exact paired identity while paying both resulting degrees
and the original lift. Its first test is a coefficient and degree
transport lemma, including odd original centers. It is deferred because
the periodic theorem only needs a two-term denominator and the general
multi-term height selection is still unproved; the identity alone does
not supply it.

**A source-sensitive lower bound at the real evaluation.** The attempted
theorem would choose a short integral order pair with |Q(x)| bounded
below relative to its real error, using positive literal realization
as well as coefficient monotonicity. Its first test is an exact
separation statement on the full contact kernel of a fixed source,
without fixing P(x)/Q(x). It is deferred because neither the supplied
short-span theorem nor rational cone dimension gives that quantitative
bound. The finite r=31 repair is a test input, not its proof.

**Approximation with controlled poles and actual degree.** The attempted
theorem would directly produce order-N approximants with D<=2r,
no real pole at x, and a primitive centered normalization within the
allowance. Its first test is to prove a source hypothesis that controls
poles and integer denominators simultaneously. It is deferred because
positive monotone coefficients do not establish a moment or disk-map
representation, and no such hypothesis is granted for these sources.
