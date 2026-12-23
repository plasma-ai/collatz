---
name: theory/spine_potential/record_incidence/L14459_counting_sources_for_two_rising_branches
desc: |
  The two rising branches admit n steps from at most
  O_K(Y^0.41189683) starts in any interval of length
  Y=K(3/2)^n. The bound uses four groups of parity pieces
  and the rational Subspace Theorem. The linear count at
  the positive origin remains open.
tags: []
sources:
  - "Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem."
id: L14459
statement: |
  Assume the finite-place rational Subspace Theorem at
  infinity, 2 and 3. Let F(k)=3k/2 for even positive k,
  (9k+1)/8 for positive k congruent to 7 modulo 8 and
  undefined elsewhere. For any fixed K>0, n>=1 integral
  and Y=K(3/2)^n, the number of starts admitting n steps
  of F in any real interval of length Y is O_K(Y^0.41189683),
  counting starts in the interval without restricting later
  sites. The same bound holds for positive starts in any such
  interval whose first floor(3961n/5000) shortcut parities
  have all zeros at least three positions apart. The constants
  are ineffective. [map: partial F and shortcut T]
status: proved
tier: 0
depends_on:
  - L13533
created: 2026-12-23T04:45:55Z
updated: 2026-12-23T04:56:43Z
---

# theory/spine_potential/record_incidence/L14459_counting_sources_for_two_rising_branches

[[theory/spine_potential/record_incidence/_index|..]]

[[theory/spine_potential/record_incidence/L14459_counting_sources_for_two_rising_branches/_proof|_proof]]: Group pieces by position modulo four. Bound each fourth
moment through projections, using a ternary recurrence
and seven integer vectors to control the local costs.

[[theory/spine_potential/record_incidence/L14459_counting_sources_for_two_rising_branches/evidence/_index|evidence/]]: Test seven positive vectors on the symmetry classes of
the ternary recurrence and verify the eight density
intervals by rational bounds on logarithms.

***

**The count of starts admitting $n$ rising steps is bounded by
a power below $0.412$ of the interval length at scale $(3/2)^n$.
The estimate is uniform in the location of the interval.**

## Statement

Use the finite-place rational Subspace Theorem at infinity, two
and three. On positive integers define
$$
 F(k)=\begin{cases}
 3k/2 & k\equiv0\pmod2,\\
 (9k+1)/8 & k\equiv7\pmod8.
 \end{cases}
$$
There are no other branches. For fixed $K>0$ and integer $n\ge1$
put $Y=K(3/2)^n$. For any real interval $I$ of length $Y$,
$$
 \#\{k\in I\cap\mathbb Z_{>0}:F^n(k)\text{ exists}\}
   \ll_K Y^{0.41189683}.
$$
Only the initial site must be in $I$.

For the shortcut map $T(2u)=u$, $T(2u+1)=3u+2$, take the first
$\lfloor3961n/5000\rfloor$ departure bits from each positive
integer in $I$. At most $O_K(Y^{0.41189683})$ starts have
every two zero positions at distance at least three.
Both constants are ineffective.

## What it says

The parity condition allows incomplete branches at either end.
It bounds the number of actual starts even when the tested
words use many copies of both branches. The argument works
by measuring the concentration of sums of four affine offsets.

## What it does not give

The count is still exponential in $n$.
[[theory/spine_potential/record_incidence/L8730_common_origin_upper_count/_index|L8730]]
asks for at most $n+O(1)$ starts in $[1,Y]$ along an unbounded
sequence for some fixed $K$. The present estimate is consistent
with the lower count of
[[theory/spine_potential/record_incidence/L8724_fixed_source_counting_consumers/_index|L8724]]
on a hypothetical infinite path. It leaves
[[theory/spine_potential/record_incidence/L8723_positive_path_exclusion/_index|positive path exclusion]]
open.

## What was on file and what is new

[[theory/spine_potential/record_incidence/L8725_fixed_letter_strata/_index|L8725]]
eliminates each fixed bound on the number of occurrences of
either letter. The
[[research/spine_potential/record_incidence/counting_repairs|stratum examples]]
show why an error of one per letter count cannot be assumed at
all cutoffs. Here a single bound counts all strata together.

[[theory/spine_potential/L13631_base3_spectral_transfer_operator/_index|L13631]]
uses a ternary pair recurrence. Here four copies with restricted
gaps give a finite operator, and a choice of projection orders
at each density bounds the count. The lower bounds of
[[theory/spine_potential/L13610_g_group_joint_projection_floor/_index|L13610]]
concern a different family of words.

**The search behind "new".** The ledger and standing table,
the record incidence cards and counting repairs, and the joint
projection argument were checked for the two branches, literal
steps, common origin, ternary shifts, L8730 and the bound
$0.41189683$. This comparison is internal to the corpus.

## Standing

Proved at tier 0 under the stated input. The parity embedding
comes from working notes on the two rising branches. Further
notes give the four-copy argument, the seven vectors and the
density choices. A separate mathematical reader of the further
notes reported checking the operator and the estimates. The
report does not identify the model or establish independence
from the writer. This reading was separate from the card.
The card author derived the estimates, used the spacing of
zeros to dispense with regularity assumptions, and checked the
vectors and density inequalities. The strict margin gives the
displayed power without an additional exponent loss.

**Dependency roles.** The tier 0
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533(a)]]
separates the omitted coordinates after projection. It uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
in fixed dimension. No other clause of that card is needed.

## How to verify

In the [proof](_proof.md), check the reversed gaps at a cut,
the division by three before taking the next residue, and
the width of the omitted coordinates for every batch choice.
The [integer checks](evidence/_index.md) test the seven
multipliers and all eight density intervals.

## Roadmap

A bound near the linear target must make further use of the
location of the source or of the remaining letters after the
tested prefix.
