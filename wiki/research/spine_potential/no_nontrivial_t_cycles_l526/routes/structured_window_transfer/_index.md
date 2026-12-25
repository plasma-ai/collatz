---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/structured_window_transfer
title: Structured windows and exact integer closure
desc: |
  A ceiling-strengthened whole-conductor consumer and a fully charged rank-partition interface; closed rational controls and nonclosing integer paths locate the missing simultaneous integrality and closure.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-12-24T11:34:59Z
---

# Structured windows and exact integer closure

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/structured_window_transfer/arguments|arguments]]: Author proofs of the ceiling consumer, charged rank-partition estimate, unbounded integer-path complexity, aligned-gap equivalence and full excursion interface.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/structured_window_transfer/evidence/_index|evidence/]]: Deterministic exact checks of joint word complexity, closed carries, nonclosing integer paths and complete excursion data.

***

**Standing.** Author-recorded work by Plasma AI. The complete arguments
and finite evidence below test a structural supplier for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|combined
unrestricted-cycle target]]. They supply no uniform exclusion of its
remaining integral domain and no independent verification tier.

The repeated-factor consumer preserves the complete original conductor.
The unresolved step must use both exact integer unit forcing and cyclic
closure on the same state set. Closed rational rank rotation is
insufficient; local positive integer paths are also insufficient. These
are different missing hypotheses, not counterexamples to L526.

## Consumer and exact domain

Let \(w=(e_i)_{i<K}\) be a primitive positive exponent word, with
\(A=\sum e_i\), \(D=2^A-3^K>0\), and rotated numerators

\[
 \rho_i=\sum_{j=0}^{K-1}3^{K-1-j}2^{\sum_{t=0}^{j-1}e_{i+t}},
 \qquad x_i=\rho_i/D,\qquad g=\gcd(D,\rho_0),\qquad q=D/g.
\]

Indices are cyclic. The exact target domain \(\Omega\) has \(q=1\),
excludes \((2)\), and identifies cyclic rotations. Its positive-word
bridge supplies actual distinct positive odd integer states and exact
exponents. The necessary equation L2 alone is not used as a sufficient
integer-cycle bridge. The excluded sets \(\mathcal E,\mathcal F\)
and all their qualifications remain those of the combined sketch;
\(\mathcal F\) still has twelve sufficient overlapping classes.

Two occurrences at distinct positions \(i,j\) of a proper nonempty
factor of length \(h\) and sum \(a\) give the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/repeated_factor_selector|original-gcd
divisor]]

\[
 T=\frac{\rho_i-\rho_j}{2^{a+1}}
  =\frac{\rho_{i+h}-\rho_{j+h}}{2\,3^h}
  \in\mathbb Z\setminus\{0\},\qquad g\mid T.
\]

Nonvanishing holds already on primitive rational words. Put
\(p=p_w(h)<K\) and \(S=\max x_i-\min x_i\). A largest factor
class has at least \(\lceil K/p\rceil\) distinct endpoints. Sorting
them supplies a pair with

\[
 0<\frac{|T|}{D}\le
 \frac{S}{2\,3^h(\lceil K/p\rceil-1)}. \tag{1}
\]

A strict upper bound below one contradicts \(g=D\), without a source
floor. Replacing the ceiling by \(K/p\) is a stronger sufficient
hypothesis; using actual endpoint gaps is more flexible than either
global-spread bound. [The proof](arguments.md) keeps every divisor and
the direction of each inequality. None of these consumers extracts a
useful pair uniformly on \(\Omega\setminus(\mathcal E\cup\mathcal F)\).

## A diagnostic with actual carries and ranks

Set \((K,A)=(17,27)\),
\(c_i=\lfloor(i+1)A/K\rfloor-\lfloor iA/K\rfloor\).
Choose arbitrary bits \(b_i\) at the seven positions
\(0,2,4,7,9,12,14\), zero elsewhere, and set
\(e_i=c_i+b_i-b_{i+1}\). The 128 labelled words have 64 rotation
classes. For each word the evidence reconstructs its unique closed
rational states, actual dyadic normalization and all proper factors.
It does not identify the proposed bits with actual heights.

| Tested data | Exact result |
| --- | --- |
| Unit rows and closure | Every row, common denominator and rational 2-adic exponent is exact. |
| Actual ranks and bands | Every word has dyadic minimum scale 64, maximum height one or two, ordered affine carries, and rank rotation by ten modulo 17. |
| Proposed heights | None matches the actual height vector up to a common shift. |
| Numerical odd-integer endpoint bounds | 17 words pass and 111 fail. |
| Positive upward-height odd-integer gap test | 118 fail; the other 10 do not pass the endpoint bounds. This sparse test is not integrality. |
| Original gcd | 100 words have \(g=1\), 25 have \(g=5\), 3 have \(g=71\). There is no \(q=1\) sample. |

The continuous bound fails at every proper length for seven masks, even
though four pass the numerical endpoint bounds. The ceiling in (1)
repairs this finite family: every word has \(p_w(5)\le14<17\) and
\(S<486=2\,3^5\). The maximum, over these words, of the minimum
exact factor ratio \(|T|/D\) is \(39281/1015513\). Every joint
complexity/spread row and failed spacing witness is retained in
`evidence/assets/diagnostic.csv` and recomputed. The empty integral
sample proves no assertion about integral-cycle structure.

## The ceiling and exact-gap repairs still fail before integrality

The closed rational word

\[
 (1,2,2,1,2,3,2,1,2,2,1,1,3,1,1,1,1)
\]

has \(D=5077565\), \(\rho_0=1722085759\), \(g=71\),
\(q=71515\), actual minimum scale 64 and heights through two. It
satisfies the full affine rows, actual rank rotation by ten, separated
branch images and numerical endpoint bounds. Nevertheless,

\[
 S=\frac{31684182}{71515},\qquad
 (p_w(1),p_w(2),p_w(3),p_w(4),p_w(5),\ldots)
       =(3,8,12,15,17,\ldots),\qquad
 \min |T|=5330751>D.
\]

The minimum is over every pair of occurrences of every proper repeated
factor. It is attained at positions 13 and 14 on \((1,1,1,1)\), with
\(T=-5330751\). Both global-spread bounds and all exact literal-factor
gap choices fail. The missing integer premise is visible in
\(x_8-2x_{13}=361393/71515\), which is positive and nonintegral.
The control does not refute a cycle-specific estimate or prime-power
selection from a large \(T\).

Complete removal of powers of 2 and 3 from pair differences helps that
word: its minimum is 1776917. The existing
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/permutation_carries|complete-pair
control]] \((1,2,2,1,1,4,2,1,2,3,1,1,2,1,1,1,1)\) defeats that
one-pair repair. It has the same \(D\), \(g=1\), minimum scale 32,
heights through four, actual rank rotation by ten and numerical endpoint
bounds, but the minimum of all 136 completely stripped pair differences
is 6505951, greater than \(D\). Unrestricted Euclidean closure returns
the original gcd problem; no uniform small multi-pair certificate follows.

## Integer paths do not supply the missing closure

[The integer-path construction](arguments.md#actual-integer-paths-can-have-exponential-single-word-complexity)
proves that for every \(m\ge1\), one primitive positive-conductor
word contains \(2^m\) distinct actual factors of length \(O(m)\)
and is realized by a distinct positive odd integer path in two adjacent
dyadic bands. Every prescribed exponent is exact. Local endpoint and
spacing conditions hold, and the normalized source-to-target rank map is
a rotation between different point sets. The path is nonclosing.

The retained instance has \(K=3271,A=5185\),
\(p_w(16)=845>64\), \(p_w(38)=3269\), and \(p_w(39)=3271\).
Its nonwrapping factors already exceed 64. In actual source rank order,
the exponent labels change 990 times and the two height labels change 496
times. The generative input retains all 128 embedded windows and the
integer entrance cylinder. A smaller exact integer path goes from
429949787 to 413684443, with closing defect \(-16265344\).
Neither path spread may replace the closed rational spread in (1).

The analytic family shows why even two local bands do not bound rank-label
fragmentation. It does not disprove the uniform supplier on closed
positive integer cycles. A repair must use closure on the same integer
state set, beyond local forcing, positivity and spacing.

## Partition cost, full gaps and induced itineraries

For an actual temporal permutation \(\pi\) on cyclic ranks, let
\(B_e\) be the edges where exponent labels change and \(B_\pi\)
the edges where \(\pi(j+1)\ne\pi(j)+1\pmod K\). The elementary
[partition argument](arguments.md#a-rank-partition-estimate-with-every-piece-charged)
gives

\[
 p_w(h)\le\min\{K,\max(1,h|B_e|+(h-1)|B_\pi|)\}.
\]

Writing \(R=|B_e|+|B_\pi|\), conditions \(1\le h<K\),
\(Rh<K\) and \(S<2\,3^h\) suffice in (1). If \(H\) is maximum
actual height, qualified L328 permits
\(h_*=H+10+15\lceil\log_2K\rceil\), so \(Rh_*<K\) suffices.
Every rank and height cost remains charged; no bound supplies this
condition uniformly. This optional corollary retains
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's qualified width input]]
and Rhin's unverified source-proof/computation dependence. It needs no
Hercher floor. Earlier consumers keep their separate source qualifications.

For closed rational unit rows with normalized exponents in \(\{1,2\}\)
and at least two heights, integrality of every aligned unequal-height
gap is equivalent to \(q=1\). The proof uses the connected graph of
height classes and \(2^{c_i}-3=\pm1\) modulo \(q\). A sparse positive
gap test can be vacuous; imposing all gaps restores the original
denominator condition rather than a weaker compression premise.

Outside the local bands, the
[full excursion interface](arguments.md#full-excursions-outside-the-local-bands)
retains \((k,a,\rho)\), entrance cylinders, all intermediate first-return
guards, the actual permutation and normalized denominator \(a+b'-b\).
The integer paths from 23, 25, 27 have output ranks \((1,0,2)\) and
denominator exponents \((5,2,3)\). A fixed inversion carry four can
transport unbounded valuation and height. A small induced window is not
an original-letter factor until all variable return lengths and labels
are paid. No universal circular first-return induction is supplied.

## Post-mortems and exact remaining task

- Actual closed rank rotation does not imply the continuous spread bound.
  The ceiling is a valid finite repair, not a uniform structural theorem.
- The three-band rational control defeats the ceiling and exact literal
  gaps; the five-band control defeats complete smooth stripping of one
  pair. A retry must explain its use of exact integrality or a new
  multi-pair relation, not merely enlarge the diagnostic.
- Local integer paths can have exponential single-word complexity and
  unbounded rank-label fragmentation in two bands. Their nonclosing
  endpoint is the hypothesis a cycle-specific proof still must exploit.
- The partition lemma prices a proposed operation but leaves its cost
  unbounded. Requiring all aligned gaps simply returns \(q=1\).

The combined target still owes a uniform certificate on
\(\Omega\setminus(\mathcal E\cup\mathcal F)\). No new class is
subtracted here. L526 remains open. L576 and L587 have tier 0 proofs.
The universal residual supplier is equivalent to residual emptiness under the held exclusions,
so merely restating it as a partition bound provides no logical slack.
The next construction must use exact integer unit forcing together with
the cyclic seam, or replace this extraction mechanism. A finite binary
carry-strip boundary invariant is a proposed test of that conjunction;
it is not a supplied invariant or a proof of an easier estimate.
