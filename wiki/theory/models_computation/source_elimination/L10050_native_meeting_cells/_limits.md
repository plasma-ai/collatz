---
name: theory/models_computation/source_elimination/L10050_native_meeting_cells/_limits
desc: Exact counterexamples to bounded carry, formal-only donor coverage and payment by donor termination deadlines.
tags: []
sources: []
created: 2026-10-28T17:30:31Z
updated: 2026-10-28T17:30:31Z
---

# theory/models_computation/source_elimination/L10050_native_meeting_cells/_limits

These author-recorded consequences delimit the meeting classifier. They
do not refute Collatz or unrestricted original-priced numerical supply.

## No uniform carry bound in the exponent

In the family of initial states (d,10*3^d-1), d>=1, use an all-O
source word. To calculate its companion bits, take the diagnostic
source x=-1 and positive integer companion z0=3^(d+2)-1. The
initial relation is still z0=3^d*x+10*3^d-1. The companion has
infinitely many even letters: an eventual all-O tail at a positive
integer u would require 2^k to divide u+1 for every k, impossible.

At the clock t_d of its d-th even letter, the defect is zero and
t_d>=d. The formal source constant starting at -10 is
-1-9*(3/2)^t, whereas every formal companion word starting at -1
has constant at least -1. At this zero-defect clock, therefore,

\[
c\ge9(3/2)^{t_d}\ge9(3/2)^d.
\]

The carry at exponent zero is unbounded. This is not merely a rational
exception: every finite all-O source word has arbitrarily large positive
j lifts in the progression of L10051. Its initial exponent A=2 modulo
4 makes the first four bits O; multiplication by 3^DA parametrizes
every subsequent binary residue, as proved in
[[theory/models_computation/source_elimination/L10051_original_priced_word_mergers/_proof|L10051's guard argument]].
The same pair state occurs on those lifts, and for fixed d sufficiently
large lifts have 2^(A+d)<R, making the power donor eligible. In the
retained finite instance d=64, t_d=121 and
c=18250923939139110176196. Thus a uniform |c|=O(3^|e|) bound on
this family is false. An arithmetic restriction sensitive to the one
prescribed integer, rather than all finite lifts, would be needed to
reopen a bounded-state argument.

## A complete lower-rank counterexample at 27

The odd positive originals with rank below rho(27)=28 are exactly

\[
1,3,5,7,9,11,13,15,17,19,21,23,25,29,35,53.
\]

For completeness, every odd head has form 2^a*3^(s-a)*w-1 with
1<=a<=s, gcd(w,6)=1 and rank 2^s*w. The inequality 2^s*w<28
gives s<=4 and the displayed finite list. All positive originals of
lower rank are even aliases of this list.

Their full native orbits all reach 1, their maximum value is 80, and
their latest first-1 clock is 16. At source clock 16, 27 has reached
233. Its first rank drop is at clock 57, to 92 of rank 16; its first
meeting with the union of these **odd-head** orbits is at clock 59,
at 23. The earlier value 92 is an even alias of 23 and must be counted
as a valid rank payment. Thus even the maximum termination deadline
over the complete odd representative list does not force payment by
that deadline. Lower-rank termination alone supplies no such stopping
bound for the source.

There is also an all-clock failure of formal-only synchronous coverage.
For a terminating integer m let tau(m) be its first-1 clock, o(m) its
odd count up to that clock, and alpha(m)=tau(m)-2o(m). Equal-clock,
equal-odd-count coalescence preserves alpha: continue the equal points
to 1, observing that every added 1,2 cycle changes this statistic by
zero. For 27 the triple (tau,o,alpha) is (70,41,-12). Exact complete
orbits give alpha>=0 for all sixteen lower-rank odd heads. An even
alias 2^h*m has alpha(m)+h>=0. Consequently 27 has no equal-clock,
equal-odd-count merger with any lower-rank positive original at any
clock. Equivalently, starting those pairs at exponent zero never gives
formal absorption.

The corrected numerical and physical-clock tests preserve the actual
payments. Examples are T^69(27)=T^69(1)=2, T^59(27)=23 and
T^57(27)=92. Aligning the 59/0 witness with the eligible even alias
23*2^59 gives an earlier first meeting at clock 57, value 92, with
e=-37 and c=41426119341971757304. Both then reach 23 at clock 59.
Its donor rank is still 16. These are exact witnesses, not a theorem
that every original has one.

## Reproduction and the surviving repair

The `cells` panel of the shared evidence recomputes the complete
rank-28 representative set and every full orbit, the carry examples
for d=1,...,64, and the displayed numerical payments. It also compares
the diagonal predicate against literal pairs x,z=1,...,31 and
e=-3,...,3 through 40 steps, and power pairs A=3,...,12,
d=-2,...,3 through 300 steps.

The repaired method retains numerical roots, independent physical
clocks and complete original prices. The unresolved assertion is that
one of those witnesses exists for every prescribed remaining original,
or that a well-founded update forces its appearance. The examples
refute the bounded-carry, formal-only and deadline shortcuts, not this
broader supplier obligation.
