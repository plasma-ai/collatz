---
name: theory/models_computation/tao_power_rate/L13904_matching_two_intervals
desc: |
  Every positive start reaches one exactly when one can
  match almost all of the first 3N integers to three copies
  of the next N, at equal time, site and odd count, along
  some sequence. Two other criteria allow reuse of partners
  near a prescribed ratio or even different meeting times.
  The proof does not construct the required partners
  without assuming convergence.
tags: []
sources: []
id: L13904
statement: |
  On positive integers use T(2v)=v and T(2v+1)=3v+2. Write
  J_n(x) for the number of odd departures in n steps.
  Say x and y synchronize if T^n x=T^n y and J_n(x)=J_n(y)
  at some common n>=0. Times are integers. Use binary logs,
  theta=log 3 and L=log(4/3). Each of the following is
  equivalent to every positive start reaching one.
  (A) Along some positive integers N tending to infinity,
  all but o(N) entries of 1,...,3N can be matched to three
  copies of 3N+1,...,4N with no entry used twice, each pair
  synchronizing. The time may vary by pair.
  (B) Along some X tending to infinity, all but o(X) positive
  integers x<=X have a positive integer partner y with
  x and y synchronizing and y/x=4/3+o(1).
  (C) For some fixed positive integer H along some X tending
  to infinity, all but o(X) positive integers x<=X have
  a positive integer y, times p,q>=0 with T^p y=T^q x
  and an integer 1<=j<=H with
  log(y/x)+q-p+theta(J_p(y)-J_q(x))=jL+o(1).
  In (B),(C) the choices may depend on x and X, partners
  may repeat and errors are uniform outside the exceptions.
  Either test also works on X<x<=2X in place of x<=X.
  Under convergence, (A),(B) hold at all large sizes with
  O(N/log N), O(X/log X) exceptions respectively and ratio
  error O(1/log X) in (B). At the prescribed common times
  ceil(5 log(4N)), ceil(5 log(4X)) respectively they hold
  with o(N), o(X) exceptions and the same ratio error.
  Under failure the minimum unmatched fraction in (A) has
  positive lower limit. Also under failure, for each fixed
  H there are c,eta>0 such that for all large X at least cX
  inputs in each range have absolute error at least eta
  in (C) for all partners, meeting times and allowed j.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13782, L13790, L13807, L13826, L13897]
created: 2026-12-15T23:18:46Z
updated: 2026-12-15T23:18:46Z
---

# theory/models_computation/tao_power_rate/L13904_matching_two_intervals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13904_matching_two_intervals/_proof|_proof]]: Compare the two joint laws after initial words differing
by two steps. Under convergence a lap removes the shift.
On any component missing one, a character of the accumulated
correction obstructs the list matching. A gap in the set
of corrections obstructs the test with separate times.

***

**Matching almost all entries of two lists at equal
time, site and odd count along one sequence of sizes
would force every positive integer to reach one.**

## Statement

Use the shortcut map $T(2v)=v$, $T(2v+1)=3v+2$ on
positive integers. It combines an ordinary odd step
$x\mapsto3x+1$ with the next halving. The skipped site
is even, so visits to one are unchanged. Call the
assertion that every positive integer reaches one
*convergence*. The shortcut cycle through one is
$1,2,1$. All times count shortcut steps and are
nonnegative integers.

Write $\log=\log_2$, $\theta=\log 3$, $L=2-\theta=\log(4/3)$
and
$$
 J_n(x)=\#\{0\le i<n:T^i x\text{ is odd}\},\qquad
 Z_n(x)=(T^n x,J_n(x)).
$$
Say that $x$ and $y$ *synchronize*, written $x\sim y$,
if $Z_n(x)=Z_n(y)$ for some $n$. Equality then persists
at every later time. In particular this is an equivalence
relation. Different pairs may use different times.

Each of the following conditions is equivalent to
convergence.

**(A) Two lists.** Along some sequence of positive integers
$N\to\infty$, match all but $o(N)$ entries of the first
list to entries of the second,
$$
        1,\ldots,3N
   \qquad\text{and}\qquad
        \text{three copies of }3N+1,\ldots,4N .
$$
Each pair must synchronize. Each entry can be used at most
once, with the three copies counted separately.

**(B) One partner near a fixed ratio.** Along some
sequence $X\to\infty$, all but $o(X)$ positive integers
$x\le X$ admit a positive integer $y$ with
$$
                   x\sim y,\qquad y/x=4/3+o(1).
$$

**(C) Separate times.** For some fixed integer $H\ge1$
and some sequence $X\to\infty$, all but $o(X)$ positive
integers $x\le X$ admit a positive integer $y$, times
$p,q$ and an integer $1\le j\le H$ such that
$$
 \begin{aligned}
             T^p y&=T^q x,\\
 \log(y/x)+q-p+\theta(J_p(y)-J_q(x))&=jL+o(1).
 \end{aligned}                                                   \tag{1}
$$

In (B) and (C) the choices may depend on $x$ and $X$.
The errors tend uniformly to zero outside the exceptional
sets. Partners may be reused and may be multiples of three.
In (C) there is no further restriction on size or time.
In either test one can replace $x\le X$ by $X<x\le2X$.

**Quantitative forms.** Under convergence, (A) and (B)
hold for all sufficiently large sizes with respectively
$O(N/\log N)$ and $O(X/\log X)$ exceptions. The ratio
error in (B) is $O(1/\log X)$. One can instead prescribe
the common time
$$
      \lceil5\log(4N)\rceil\quad\text{in (A)},\qquad
      \lceil5\log(4X)\rceil\quad\text{in (B)}
$$
with $o(N)$ and $o(X)$ exceptions and the same ratio
error. Under failure, the least possible unmatched
fraction in (A) has positive lower limit. In that case
for each fixed $H$ there are constants $c,\eta>0$ such that
for every sufficiently large $X$ at least $cX$ inputs
in each range have absolute error at least $\eta$
in (1) for every partner, meeting and allowed $j$.

## What it says

The lists have equal lengths. Thus (A) asks for almost
equal populations in the synchronization classes, with
the errors summed over all classes. In (B) one partner
per input suffices regardless of its other uses. In (C)
even the meeting times may differ. A visitor to one
satisfies (1) exactly by using itself at two times one
lap apart.

## What it does not give

The proof leaves open the construction of the partners
on ordinary positive integers without assuming convergence.
An unconditional comparison of the two distributions
gives the larger side two extra steps and one extra
odd departure. At
$y/x=4/3$ these shifts give $L-2+\theta=0$ on the left
of the second line of (1). The required multiples of
$L$ are strictly positive.

## Comparison

[[theory/models_computation/tao_power_rate/L13883_synchronized_meetings_on_one_progression/_index|L13883]]
uses synchronized partners less than half as large
on one progression.
Here the
[[theory/models_computation/tao_power_rate/L13904_matching_two_intervals/_proof|proof]]
tests whole intervals, allowing a vanishing exceptional
fraction. A single orbit missing one would obstruct
the matching at every sufficiently large size.

## Standing

Proved, tier 0, recorded by Plasma AI. A writer (GPT-6)
gave the three criteria and their arguments in a working
text. A second reader (GPT-6), distinct from the writer
and the card author, checked the comparison, the two
converses and the treatment of multiples of three.
The card author (GPT-6) derived the proof here, including
the uniform bounds for the scaled intervals, the passage
to the prescribed times and the two uses of the closed
set of corrections. The six filed inputs below are used
at their stated scope without rederiving their proofs.
These are author and collaborator checks. No independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
removes the odd congruence after a parity word, keeping
both site and count.
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
supplies the stopped walk comparison in (3) of its
proof for the prescribed times.
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826]]
gives the null closure of the reciprocal products and
their uniform positive lower bound.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives component densities and bounds the proportion
missing a finite initial interval.
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807]]
gives a limiting first-site law for that interval.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
gives positive lower density of visits to each fixed
odd target prime to three.

## How to verify

Check the two residual interval lengths and the
remaining time before erasing the congruence. Compare
the two fair binomials after shifting the count.
Check the factor four in the unmatched fraction and
charge late arrivals over all the short intervals
together. In the converse for (A) keep the factor
from the position of the input in its interval.
In (C) check the sign of the time difference, the
bounded gaps in the sequence of subtractions and
the extension from inputs prime to three to all
possible partners.

## Roadmap

The three equivalences are proved at tier 0. Independent
verification remains open. To force convergence it would
suffice to construct the actual partners in any one of
(A), (B) or (C) along a single sequence.
