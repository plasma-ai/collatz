---
name: research/models_computation/exact_invariants_and_burst_ranks
title: "Exact invariants and complete-burst ranks"
desc: "Whole-conjecture sketches through invariant coefficients and exact integer burst addresses, with tested continuation and ranking failures."
tags: []
sources: []
created: 2026-10-26T06:09:39Z
updated: 2026-10-27T16:31:59Z
---

# Exact invariants and complete-burst ranks

[[research/models_computation/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/evidence/_index|evidence/]]: Exact rational partial-chart margins, complete outgoing trajectory closure and finite equal-successor quotient checks.

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/_index|growing_burst_arithmetic/]]: One-source burst arithmetic for L529, with exact primitive-lattice results and the remaining all-conductor gap.

[[research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/_index|rational_shadows/]]: A complete conditional convergence sketch, exact primitive costs, arbitrary unpaid literal packets, and the unresolved fixed-source budget.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|source_elimination/]]: Finite-stage source elimination, guarded fractional mergers, and the open original-integer selection problem.

[[research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/_index|sourced_occupation/]]: An open fixed-source square-norm bound, exact inverse tails, a bounded lowest-layer resolvent, and a finite-power-cone obstruction retaining the distinction between whole cones and sparse occupation.

[[research/models_computation/exact_invariants_and_burst_ranks/sourced_resets/_index|sourced_resets/]]: A bounded transient-block Green flow, failed joint-valuation repairs, and the unresolved survival estimate for exact reset transport.

[[research/models_computation/exact_invariants_and_burst_ranks/sourced_transport|sourced_transport]]: A positive sourced-flow formulation of convergence, its quantitative square-norm strengthening, and the exact arithmetic obstruction to continuous local corrections.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|sparse_transport/]]: Exact positive source transport, compatible prefix compression and complete finite exclusions; global selection and residual energy remain open.

***

The target is that every positive integer reaches 1 under the shortcut map
T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. Two exact formulations
expose different possible tools: formal coefficient transport and descent on
complete integer bursts. Neither has an unconditional final supplier.
All arguments and partial results here are author-recorded.

## Coefficient sketch

Let b(n) indicate that n never reaches 1, and put b(0)=0. Then

\[
b(n)\in\{0,1\},\quad b(0)=b(1)=0,\qquad
b(2n)=b(n),\quad b(2n+1)=b(3n+2). \tag{1}
\]

Conversely, if every positive integer reaches 1, any sequence satisfying (1)
is zero, by following the orbit of each integer. Thus uniqueness of zero
in (1) is equivalent to the target. This statement is pointwise, not modulo
a set of density zero.

For B(z)=sum b(n)z^n and a primitive cube root omega, (1) gives

\[
3z\{B(z^3)-B(z^6)\}
=B(z^2)+\omega B(\omega z^2)+\omega^2B(\omega^2z^2). \tag{2}
\]

Both sides select precisely the odd-index relation in (1). Equation (2) is
the Berg--Meinardus coefficient formulation, not a regularity theorem; the
[[../library/berg_meinardus_1994_functional_equations/_index|source record]]
provides its context. Only the coefficient identity, derived above by
coefficient selection, is consumed here.

If a nonzero b exists, its least nonzero index m is odd and m=3 mod 4.
The Hankel matrix (b(i+j))_(0<=i,j<=m) has determinant one. It therefore
fits a unique integer recurrence on the first m+1 rows. The tempting next
step, extending that recurrence to every row, is [GAP 1].
[[theory/models_computation/L5110_anchored_parity_defect/_index|L5110]]
proves that doubling itself forces residual -2 at a later explicit row.
Its complete finite model satisfies all retained relations but fails the
recurrence. An argument deriving global continuation from the full infinite
system would already have to exclude the hypothetical invariant; it cannot
merely extend a universally valid finite fit.

The consumer of a genuine global recurrence is elementary. A recurrence of
finite order makes every finite binary state determine its successor, so the
sequence is eventually periodic. An eventually periodic sequence satisfying
(1) is zero: reduce an eventual period q by its factors of 2 using doubling.
On the resulting odd period, the periodic function f satisfies f(2x)=f(x)
and f(3x+1)=f(x). If 3 divides q, the second identity removes a factor of 3.
When gcd(q,6)=1, the two affine maps are permutations of Z/qZ preserving f.
Writing A(x)=2x and C(x)=3x+1, the commutator A C A^-1 C^-1, with
composition evaluated from right to left, is translation by one. Hence f is constant.
Doubling pulls its constant tail back to every positive n, and b(1)=0
makes that constant zero.

Consequently the full conditional argument is: failure of convergence gives
a nonzero invariant; [GAP 1] continuation gives a global finite recurrence;
the recurrence gives eventual periodicity; periodicity contradicts the
nonzero invariant. The hardest implication is equivalent to the target,
not a strictly weaker result. Mixed dyadic/ternary determinant transport is
the proposed tool, but no valid global transport bound is obtained.

### What the bordered repair retains

For a fitted matrix A, right-hand side v, coefficient vector c=A^-1 v and
later row w_n, the bordered determinant is

\[
\det\begin{pmatrix}A&v\\w_n&b(n+m+1)\end{pmatrix}
=\det(A)\{b(n+m+1)-w_nc\}.
\]

Thus borders honestly retain the missing recurrence defects. They do not
bound all future ranks. A global finite Hankel-rank bound would provide a
finite recurrence and the same consumer, but that bound is [GAP 2], still
equivalent to zero-invariant uniqueness. Distinct affine argument pairs
for sections, such as (3^r,3^r-1), prove neither independence of the resulting
functions nor finite-dimensional closure.

On any finite coefficient graph, b(n)=b(m) simply identifies the bits within
each connected component. Subject to the forced zero component, every other
component bit remains independently selectable. Polynomial identities in
these bits are taken modulo x^2=x and the component equalities. A determinant
rewrite cannot add a new constraint unless it uses a relation outside that
finite graph or proves an additional global theorem. The finite witness
through 64 is killed by adding 53->80->40; a uniform boundary theorem is
not supplied by killing one component.

## Complete bursts retain one actual integer

For positive odd n, write n+1=2^k u with k>=1 and u odd. The k consecutive
odd shortcut steps end at 3^k u-1; removing its factors of two gives the
next positive odd integer P(n). Every such burst is finite. For example,

    27 -> 31 -> 121 -> 91

has starting run lengths 2,5,1 and returns to run length 2 at the larger
integer 91. Therefore log(n)+f(k) cannot decrease at every burst, for any
function f. This is an actual orbit segment, not an independently selected
valuation word.

A finite nonnegative U(k,u) with U(1,1)=0 and

\[
U(\operatorname{address}(n))\ge
1+U(\operatorname{address}(P(n)))\qquad(n>1) \tag{3}
\]

would prove convergence, because an infinite sequence of bursts would force
U below zero. Conversely convergence supplies the remaining burst count.
Thus unrestricted existence in (3) is equivalent to the target. Strict
real-valued decrease alone is insufficient; the unit decrement matters.

The additive supplier F(k)+G(u) is false by the exact twelve-row cancellation
in [[theory/models_computation/L5111_no_separated_burst_rank/_index|L5111]].
Allowing the slope to depend on the unit, A(u)k+B(u), does not repair it:
[[theory/models_computation/L5112_no_affine_burst_rank/_index|L5112]]
uses 41->31->121->91->103->175->445->167 to force a negative slope at
unit 21. Such a slope violates any lower bound on that positive integer ray.

A partial affine chart illustrates why closing outgoing edges matters. On
the sources 2^k u-1 with odd u<=63 and 1<=k<=8, an exact rational chart
satisfies all 95 transitions whose target unit is in the same range, while
160 transitions leave it. The first omitted edge is 127->1093, from unit
1 to unit 547. The retained evidence checks the chart and every omission.
Closing all those trajectories to 1 gives 610 source edges, 370 units and
at most 40 bursts per original source. The seven-burst obstruction is among
these retained paths, so no bounded-below unit-affine chart extends to this
closure. The finite chart is a counterexample to extrapolating partial
feasibility, not a surviving global supplier.

## Exact reduction before another rank attempt

Write n+1=2^k 3^s v, with gcd(v,6)=1, and let pi(n)=(j,v)=(k+s,v).
The fiber consists of n_k=2^k 3^(j-k)v-1 for 1<=k<=j. All its members
have the same actual burst successor oddpart(3^j v-1). Therefore

\[
Q(j,v)=\pi(\operatorname{oddpart}(3^jv-1))
\]

is an exact quotient, with pi(P(n))=Q(pi(n)). Its terminal fiber is the
singleton {1}. A quotient orbit reaches (1,1) precisely when the original
integer reaches 1. No orbit information about termination is lost.

This reduction changes the coordinates before choosing a rank, but additive
separation still fails. The actual paths 37->7->13 and
223->425->319->911 exchange primitive units 19 and 7 in opposite directions
at fixed endpoint values j=1 and j=5. L5111 shows that H(j)+J(v) would
require J(19)>J(7)>J(19). L5112 likewise excludes C(v)j+D(v) bounded
below on each ray.

The complete surviving conditional sketch is:

1. Divide any positive integer by two until odd [proved].
2. Pass to its exact address pi(n) and transition Q [proved].
3. Construct finite nonnegative W, zero at (1,1), with
   W(j,v)>=1+W(Q(j,v)) outside that state [GAP 3].
4. Its finite initial value bounds the number of bursts [proved].
5. The singleton terminal fiber transfers termination to the original
   integer [proved].

GAP 3 is equivalent to the conjecture: if convergence holds, the remaining
burst count is constant on each fiber and supplies W. The concrete tools
tested were finite affine chart extension and additive elimination after
the exact quotient. Both are refuted. No nonlinear supplier is in hand.
The quotient enables exact elimination of equal successors but, by itself,
only changes the state representation.

Finite feasibility cannot fill this gap by compactness. On the infinite
chain 0->1->2->..., each finite prefix of length N has nonnegative rank
N-i at vertex i, while every such rank at the original vertex must grow
at least as N. Allowing an infinite limiting value does not prove termination.
The necessary bound is finite at each fixed original integer as boundary
information is extended; no uniform bound over all initial integers is
required or asserted.

The
[[research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/_index|positive sourced-occupation construction]]
tests a nonlinear supplier: uniform square summability for one explicit
positive source would make finite superlevel sets into a strict rank.
An exact lowest-layer resolvent is bounded, but finite power cones fail
even after that layer is eliminated and unit classes modulo five are
separated. The fixed-source cumulative estimate remains open; this
obstruction concerns the cone estimate, not the source itself.

## Controls and post-mortem

All witnesses use the orbit of one positive integer. Its n+1 has a finite
nonzero factorization and a finite integer fiber; n=-1 in the 2-adics has
no such finite odd run, and rational coordinates with denominators are
outside the argument. No density or word-family estimate supplies (3).

The exact quotient construction has corresponding control cycles, retained
with L5111: the 3x-1 bursts through 5 and 17, and the 5x+1 bursts through
13 and 17. Its algebra leaves those cycles in place. Summing rank inequalities
around them forbids a rank, exactly as required. There is no coefficient-blind
claim that every such quotient has a termination rank.

The minimal recurrence and the partial affine chart each hid a missing
continuation obligation. Exact later rows and closed outgoing trajectories
expose those failures. The equal-successor reduction is valid, but separation
of its remaining coordinates still loses necessary interaction. Reopening
requires a genuine global rank-control theorem or a nonlinear arithmetic
supplier whose value at a fixed original integer stays finite. A larger
finite fit, additional distinct formal sections, or the quotient formula
alone supplies none of these. This is an open link, not a prohibition on
all determinant or nonlinear-potential methods.

The [sourced-transport construction](sourced_transport.md) supplies a
different conditional consumer: positive occupation with finite superlevel
sets gives a finite integer rank. Its missing uniform occupation estimate
is explicit. A fixed-source square-norm bound also imposes a quantitative
burst-time bound, while sublinear occupation energy is equivalent to
qualitative convergence.
[[theory/models_computation/L5113_no_continuous_binary_burst_flow/_index|L5113 excludes a nonzero continuous binary power-tail supplier]]
for that construction; source-dependent global
transport remains outside its hypotheses.

The
[[research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/_index|primitive rational-shadow construction]]
keeps each actual word and its original positive source. Its local
odd-step credit is exact, while primitive anchoring supplies no savings.
Arbitrarily long unpaid finite return packets and the stated
logarithmic-height obstructions rule out uniform suppliers; the full
word-dependent budget remains open and equivalent to convergence.
