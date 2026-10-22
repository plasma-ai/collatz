---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection
title: Arithmetic exclusion with varying block compositions
desc: |
  Arithmetic exclusion for varying 222/322 compositions. Single and
  interlaced quadratic event classes are excluded at author tier 0.
  A centered lift gives every binary source a large span of budgeted
  integer order pairs. Selecting a pair with nonzero evaluated
  remainder remains the uniform gap.
tags: []
sources: []
created: 2026-10-20T19:40:53Z
updated: 2026-10-21T00:03:55Z
---

# Arithmetic exclusion with varying block compositions

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/evidence/_index|evidence/]]: Exact shortcut-cylinder comparisons, event-position resummation,
weighted Padé coefficients, integer clearing, certified 2-adic
remainders, finite-prefix forms, and eight failure controls.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/finite_prefix|finite_prefix]]: The weighted remainder remains nonzero on finite literal realizers
once the cylinder precision exceeds its valuation. This gives an
effective prescribed-prefix bound, without asserting a uniform P5
escape time.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/_index|weighted_forms/]]: Centered integer lifting supplies order, paid-for height and a large
bounded span for every cumulative binary source. Aperiodicity supplies
arbitrary-height escape at unbounded levels. Escape inside the bounded
span remains open, with exact failures and finite repairs retained.

***

**Standing.** Author-recorded mathematics by Plasma AI. The single-stream
class exclusion below is proved at tier 0 in
[[theory/g2_divergence/L775_quadratic_event_block_exclusion/_index|L775]],
using
[[theory/g2_divergence/L774_weighted_tschakaloff_pade/_index|L774's weighted
integer forms]].
[[theory/g2_divergence/L776_interlaced_weighted_exclusion/_index|L776's
common product]] excludes two interlaced streams, with their full
cumulative counts. For arbitrary binary sources,
[[theory/g2_divergence/L777_uniform_weighted_order_height/_index|L777]]
proves uniform order and integral height, and separately proves
arbitrary-height escape at unbounded levels.
[[theory/g2_divergence/L778_centered_weighted_short_span/_index|L778's
centered lift]] supplies many short integer directions and a bound
on the dimension their span misses. Their joint short escaping
selection remains unproved.
[[theory/g2_divergence/L783_weighted_root_division/_index|L783's joint
division criterion]] would supply that selection from closure of
the actual bounded span at unbounded normal indices. Closure is
unproved; its separate root-agreement bound rules out a proposed
bounded high-multiplicity replacement. These are author-tier-0 results with
finite evidence and written proofs, not independent verification.
The uniform link, full P5, and L528 remain open.

## Editable proof sketch and exact source

The target is removal of the event-schedule restriction from the
genuinely varying-composition 222/322 exclusion within the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|unit-gap,
depth-two-or-three realizer problem P5]]. A source is an arbitrary
binary `eta`, coded by `0->222`, `1->322`; an actual positive
integer realizer must satisfy every individual prescribed depth,
not merely a rational macro recursion.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/_index|uniform
weighted-form sketch]] carries the main remaining argument. Its
centered integer matrix supplies a span of short order pairs missing
fewer than `r/16` dimensions at level r, with actual integral height
and its additional valuation paid for together. An aperiodic source
gives an escaping pair in the full rational order space at unbounded
levels by an elementary Hankel defect argument. That pair has no
sufficient height bound and need not lie in the short span. Selecting
a pair with both properties would exclude every remaining source
admitting the literal positive seed identity. The higher-level
implication from this macro family to the remaining full P5
decomposition is not supplied here.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/jet_selection/_index|short-frame and jet construction]]
identifies the first derivative that can escape inside the actual
bounded span, including higher multiplicities. It leaves its integral
representative unpaid. A single-pivot interpolation can exceed the
forcing budget even at two jets; selecting among all available
shifted generators remains the intended repair, with its exact
height and nonvanishing obligations stated on that page. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/_index|relative quotient refinement]]
pays integral lifting once a short escaping class is supplied. Its
small dimension does not supply that class, and complete scalar
saturation of one projected ray fails at three jets. A different
reciprocal construction meets height and sign requirements but can
miss order; positive Schur interpolation can instead miss degree.
The same uniform selector remains open.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/_index|actual-degree consumer]]
pays the final pair at its degree D, allowing centered norm
`K n^c 729^(2r-D) H_4` for fixed K,c. It therefore admits some
quotients outside the original H_4 box. Simultaneous polynomial
cancellation repairs a retained constant-relation failure, but a
uniform integral repair for the actual bounded span is still missing.
The required source is one fixed infinite positive literal realizer;
finite operation controls do not supply it or exclude a new class.

No unproved source classification is an implicit premise: an arbitrary
source need not be a union of quadratic event streams. The explicit
classes below are nonvanishing prototypes and retained exclusions,
not completion of the uniform target. For the single-stream class,
fix integers `m>=1`, `a,h>=0` and set

```text
j_k=h+m binom(k,2)+a(k-1),   k>=1,
eta_j=1 exactly at j=j_k,
0 -> 222,   1 -> 322.
```

The macro symbols are read in the displayed order. At each individual
depth `d`, the parity word is `1^d 0`, and the actual anchor coordinate
is `z=y+1` for the shortcut orbit variable `y`. The original symbols
have total depths six and seven and slopes `729/512` and `2187/1024`.
Their common translation is `217/128`.

Its scalar exclusion consists of four proved links:

1. **Literal seed identity.** With `x=512/729`, `t=2/3`, and
   `S_N=sum_{j<N}eta_j`, an integer realizer would force
   `z_0=-(217/128)sum_{N>=1}x^N t^(S_N)` in `Q_2`.
   Ordered return maps, a finite telescope, and literal parity cylinders
   prove this independently of any pair-balance premise.
2. **Controlled change of index.** Summation by parts at the events
   `j_k` gives the exact affine identity
   `z*=-4+(4/3)x^h T_(x^m)((2/3)x^(m+a))`, where
   `T_q(u)=sum_{ell>=0}q^binom(ell,2)u^ell`. The formal weighted
   series `F_w(Z)=T_q(uZ)` counts events, rather than macro positions.
3. **Order, integral height, and nonvanishing together.** For
   `p=m+a`, L774 supplies integer pairs of degree at most `n`,
   exact order `2n+1`, clearing factor
   `Lambda_n=3^n 729^(mn^2+pn)`, and coefficient norms below
   `1024 Lambda_n` and `2048 Lambda_n`. Their evaluated remainder
   has exact valuation
   `V_n=9mn(3n+1)/2+(1+9p)(2n+1)`, for every `n>=1`.
4. **Arithmetic exclusion.** A rational series value would make a
   nonzero integer divisible by `2^V_n` and bounded by a fixed
   constant times `Lambda_n`. The margin
   `V_n-log_2 Lambda_n` tends to infinity quadratically. Thus the
   anchor seed is irrational and no integer realizes the germ.

The complete derivations, with boundary terms and denominator factors,
are in the two claim proofs. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/finite_prefix|finite-prefix
consequence]] makes the same integer obstruction effective for a
prescribed finite germ segment.

**Held links.** All four scalar links have the author-recorded proofs
just named. Their composition remains tier 0. L776 carries all three
arithmetic estimates together for two interlaced event streams. L777
discharges uniform order and height for the general source, with its
precise conditional consumer. L778's centered replacement improves
the uniform integral estimates and bounds the dimension missed by
the budgeted span. The only unproved ingredient in either consumer
is the joint short escaping selection; their separate existence
statements do not supply it.

**Inherited interfaces.** The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|original
sum-modulus construction]] and the
[[theory/g2_divergence/L798_complement_splice_modular_selection/_index|tested
complement-splice selector]] motivate the joint order/height/arithmetic
requirement. The original construction remains at author standing; L798
retains its accepted tier-1 scope. Neither is a premise of
L774 or L775. The pair-balanced seed identity U, its positive-realizer
interface, and L797 likewise retain their own standing and are not
used here. L683 is context only, never an assumption.

## What replaces the original selection hypotheses

The scalar consumer requires the literal necessary seed identity,
the quadratic event schedule, and L774's exact arithmetic forms.
The simultaneous consumer uses L776's strict interlacing and common
product. The uniform consumer uses L777's actual degree, order and
integral norm-sum budget, plus a selected nonzero evaluated remainder.
L778 instead uses its centered integer box, extra valuation and the
explicit comparison `3^18<2^29`, with nonvanishing on that box at
unbounded levels. L779 pays for tail shifts up to r/4 in the same box,
or up to r in a smaller box, and tests a growing three-adic modulus
determined by the preceding source. Each unbounded selection remains
open. None invokes the old sign-kernel matrix
or asserts actual full, untrapped, low-collision jump levels. Those
requirements remain in force for any use of the original residual
selection problem and do not follow from these weighted order equations.

In L774 and L776, the remainder has a unique term of least 2-adic
valuation, so the purported small integer is nonzero at every
constructed level. Direct
polynomial denominator clearing supplies its integrality. Neither a
modular rank computation nor a real approximation supplies a lattice
lift.

L778 gives a further sufficient arithmetic test after a fixed actual
macro shift: the seed numerator is divisible by 729, so a budgeted
integral pair whose leading numerator coefficient is not divisible
by 729 has nonzero evaluation. The existence of such vectors at
unbounded levels remains unproved. This condition retains the literal
positive-realizer hypothesis instead of assuming it for an arbitrary
rational seed.

[[theory/g2_divergence/L779_moving_tail_weighted_separation/_index|L779's
moving-tail consumer]] strengthens this arithmetic interface. The full
preceding word gives an exact residue for the current seed; the proof
bounds the growth of that seed uniformly as the tail moves with r.
A separating integral pair in a bounded family's rational span suffices,
even when its own coefficients are large, because nonvanishing transfers
to an original bounded member. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/three_adic_separation/_index|joint
saturation account]] gives the complete certificate, a higher-digit
control missed by the valuation-only test, and the limitations of
saturation and adjacent-tail transport. Existence at unbounded eligible
windows remains the hard link.

[[theory/g2_divergence/L780_primitive_seed_hankel_forms/_index|L780's
fixed-anchor alternative]] constructs primitive integral linear forms
in the initial anchor. Their literal valuations and unbounded
nonvanishing are proved, but the needed primitive-height margin is
not. A finite failure persists after their complete scalar content
is removed. This shifts the same local exclusion to a precise height
condition; it does not prove that condition or the full P5 implication.

The fixed-tail alternative in L783 retains precisely L778's integral
box and valuation. It requires joint-division closure at source
normal indices s with `r=ceil((2s-1)/3)`. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/root_division/_index|root-division
account]] states its missing relation membership and supplies a
full bounded integer basis on the retained r=128, s=192 prefix.
Correct full-lattice restriction at one index is not a uniform
height bound or an unbounded realizer exclusion.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/module_saturation/_index|small-defect
module construction]] proves a rational repair bound on the number
of determinant factors, while leaving their integral cost unpaid.
An exact binary family defeats the proposed costing of an arbitrary
two-row repair. Using all generators pays for all but four rational
quotient directions within L778's actual box. Those missing directions
can still contain the whole required escape; its arithmetic selection
and higher-jet variants remain open.

## Why this class is beyond fixed composition

Threes occur at the depth positions `3j_k`, with strictly increasing
gaps `3(mk+a)`. They occur infinitely often but have density zero.
The resulting mean depth is two. Both phases of pair balance have mean
depth `5/2`, and every `223/322` substitution has mean depth `7/3`.
More generally, no tail of this class can be partitioned into words
of uniformly bounded length that all contain the same number of threes:
a positive number would force positive density, and zero would remove
all later threes.

Regrouping between events has one three per group but an increasing
number `3(mk+a)-1` of twos. Its slopes still vary. The change of index
in the proof therefore does not restore fixed symbol composition.

L775 also proves finite equal-factor collision excess directly. Two
matching windows at different positions cannot contain two threes:
they would repeat one of the strictly increasing event gaps. Their
length is consequently `O(sqrt(t+1))` in the later starting position
`t`, while the negative drift term in the collision score is linear.
This rules out the equal-factor collision criterion on the entire
class. There are no adjacent threes, so the PB4 prefix `32233` used
by TW cannot occur. Finite depth prefixes preserve these asymptotic
and arithmetic conclusions.

These comparisons are precise class separations. They are not a claim
that the Padé method or its scalar irrationality theorem is new, or
that every published Collatz family has been compared.

## Failed transfer and discriminating controls

The literal sign selector cannot be transferred to cumulative weights.
For the source prefix `eta=1101001`, let `a_j=(-1)^eta_j` and
`G(X)=sum_{n>=0}(2/3)^(S_n)X^n`. At degree three,

```text
[(1+X)sum a_j X^j]_3=0,
[(1+X)G]_3=8/9 != 0.                                (F1)
```

More generally a nonzero polynomial with nonnegative coefficients
cannot annihilate a coefficient window beyond its degree in `G`,
whose coefficients are positive rational numbers. The failed inference
is that complementing a source symbol negates the relevant coefficient.
It changes a cumulative multiplicative factor instead. This refutes
that transfer, not the original SM criterion or all weighted selectors.
No actual-jump or low-collision status is claimed for this tiny control.
The repair is the exact discrete derivative at event positions, proved
in L775, followed by a different arithmetic consumer.

For `(m,a,h)=(1,0,0)`, the first event positions are `0,1,3,6`.
Writing `q=x` and `u=(2/3)x`, the degree-one pair is

```text
Q_1(uZ)=1-quZ,
P_1(uZ)=1+(1-q)uZ.
```

Its degree-two remainder coefficient is zero. Replacing the factor
`q^(kn)` by `q^(k(n+1))` gives the nonzero coefficient
`q(1-q)u^2` instead. Omitting `3^n` from the clearing factor leaves,
at `n=1`, the coefficient `-2*512^(m+p)/3`, which is not integral.
These are deliberate falsification controls, not separate unsuccessful
research programs. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/evidence/_index|retained
literal witness]] includes the prefix, its shortcut cylinder, and the
exact degree-one polynomials.

The inherited
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/modular_fiber_count|fiber-count
attempt]] leaves an integral selection estimate unproved, and the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/difference_quotient|difference-coordinate
attempt]] leaves an uncontrolled integral lift on the relevant
complement of large agreements. Those failures do not obstruct the
direct integral pair here. The steady-drift lead's order-and-height-only
attempt also leaves evaluated nonvanishing open; L774 addresses this
by proving the remainder valuation in the same construction.

## Prior art and remaining scope

The pair is the classical Tschakaloff–Szász construction, recorded in
[[../library/zudilin_2005_tschakaloff_irrationality/displays_3_10|Zudilin's
finite algebra]] and adapted at different parameters in the steady-drift
lead's Lemma TQ. The published
[[../library/vaananen_wallisser_1991_jnt/theorem_1|Väänänen–Wallisser
Theorem 1]] also corroborates the scalar irrationality at `D=1`:
for `q=2^(9m)/3^(6m)` its parameter is
`gamma=1-9/log_2(729)<1/10<(3-sqrt(5))/2`. The first inequality
uses `729<2^10`; the second uses `sqrt(5)<14/5`. The point
`u=(2/3)x^p` is nonzero rational and the ratio condition at `D=1`
is empty. This is a comparison with the published statement, not a
use of its unread proof or its quantitative constants. L774 supplies
the elementary proof consumed here.

The contribution is the varying-composition seed reduction, its exact
arithmetic parameters, and the resulting class exclusion. It leaves
the universal height problem on the original sign kernel separate.
An arbitrary event schedule need not have the product remainder (1)
of L774. L776 supplies a common product with controlled least valuation
for two interlaced streams, but repeating its same clearing estimate
at four streams loses the sufficient margin, as the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/interlaced_events|dimension
calculation]] explains. This is a limitation of that estimate, not
a theorem about all simultaneous constructions.

The attack on uniformity uses the centered integral order space
and its exact evaluation functional. Automatic real positivity of a
canonical weighted Padé pair fails on a retained literal prefix.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/_index|selection
page]] records that post-mortem and a failure of the all-index
two-row height bound even after integral saturation. Overlapping
primitive cancellation spans the larger rational kernel but fails
the centered box on a retained finite input; two deflated forms
still pass a finite joint test there. Complete integer row
restriction supplies a full bounded basis on that same input.
Its uniform height, like joint-division closure for the actual
bounded span, remains open. The remaining question is
integral control of an escaping direction beyond the proved short
span, now allowing the paid-for moving windows and their source
residues, or a restriction from actual realization to favorable indices.
The general varying-composition
selection problem, P5, and L528 remain open.
