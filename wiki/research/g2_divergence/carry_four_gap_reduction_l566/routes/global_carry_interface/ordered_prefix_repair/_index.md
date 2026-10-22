---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/ordered_prefix_repair
desc: |
  Exact repair of an entire actual parity prefix would give descent
  below one fixed origin. The ordered carry tree is complete at its
  finite scope, but no accepting path is forced. Equal-count repairs
  have an all-time convergent obstruction; long local runs supply
  only two smaller same-horizon neighbors, not a global repair.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-10-21T12:39:23Z
updated: 2026-10-21T12:39:23Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/ordered_prefix_repair

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/ordered_prefix_repair/evidence/_index|evidence/]]: Complete short repair trees against direct smaller-origin simulation,
signed carries, strict and enlarged suffix cuts, convergent clock
obstructions, and exact inverse-retiming controls.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/ordered_prefix_repair/local_replacements|local_replacements]]: The early-edit and terminal-residue constraints obstruct local prefix
repairs. Two-zero balanced words have only the unit-neighbor rewrite;
retiming a fixed number of inverse odd steps within a run overshoots
its left edge. Earlier separators and extra inverse steps remain open.

***

**Target and standing.** This is an open alternative to the event
inventory in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|global
CARRY sketch]]. It tries to replace a whole actual parity prefix by
one starting below its fixed positive origin. The finite construction
and scoped obstruction proofs are author-recorded, tier 0. No
Div/H2/NT forcing theorem, DEEP exclusion or SAT exclusion is supplied.

## The fixed-origin implication and its unpaid premise

Fix `V` and let `F_V(n)` mean the conjunction of `Div(n)`, `H2_V(n)`,
global `NT(n)` and unbounded depths at the odd points, with precisely
the definitions on the global route. Suppose this class is nonempty
and choose its least positive member `n`. The desired operation is

\[
 0<m<n,\qquad T^s(m)=T^t(n)                         \tag{D}
\]

for some finite nonnegative `s,t`. Such an operation would contradict
minimality. The two orbits share a tail, so divergence and unbounded
depths transfer. Present domination depends only on the future; hence
the cofinal pd checkpoints and their same bound `V` transfer. Adding
or removing a finite prefix changes `3^(odd count)/2^(length)` by a
fixed positive factor, so global NT transfers too.

These implications establish the consumer only. Minimality supplies
no instance of (D). In the initial construction one further requires
`s=t` and the same odd count. These extra restrictions are not known
consequences of `F_V`, and the failures below forbid treating them as
automatic properties of arbitrary positive orbits.

## A complete finite ordered repair

Fix an actual prefix `w` of length `t` from `n`, with odd positions
`0<=a_1<...<a_k<t`. Its carry is

\[
 C_w=\sum_{i=1}^k3^{k-i}2^{a_i},\qquad
 2^tT^t(n)=3^kn+C_w.
\]

For replacement positions `0<=b_1<...<b_k<t`, define the carry
`C_v` in the same way. Accept exactly when

\[
 D=\frac{C_v-C_w}{3^k}
   =\sum_{i=1}^k\frac{2^{b_i}-2^{a_i}}{3^i}
   \quad\hbox{is an integer with }1\le D<n.          \tag{A}
\]

Then `m=n-D` is positive and has the same endpoint. This is an actual
guarded path, not merely a formal affine identity. Reducing
`3^km+C_v=2^tT^t(n)` modulo two forces the first parity; applying that
branch and dividing by two repeats the argument through all `t`
letters. Positivity follows from the positive shortcut map.

The following backward recurrence enumerates exactly (A). Start at
`c_k=0`, `b_(k+1)=t`. For `i=k,...,1`, choose

\[
 i-1\le b_i<b_{i+1},\qquad
 c_{i-1}=\frac{c_i+2^{b_i}-2^{a_i}}3\in\mathbb Z.    \tag{R}
\]

Accept `1<=c_0<n`. Successive reductions of `C_v-C_w` modulo three
prove necessity of every divisibility condition. Iterating (R) gives
`c_0=D`, proving sufficiency. At a state `(i,B,c_i)`, the residue
`2^(a_i)-c_i (mod 3)` is zero, one or two: zero has no child; one
requires an even `b_i`; two requires an odd `b_i`. All positions of
the required parity remain unless a justified bound excludes them.

One such bound retains the signed carry. Put

\[
 A_i=\sum_{j=1}^i3^{i-j}2^{a_j},\quad
 V_{\min}=3^i-2^i,\quad
 V_{\max}=2^{B-i}(3^i-2^i).
\]

If `B<i`, no ordered completion exists. Otherwise these are the
minimum and maximum possible carry of the remaining `i` positions
below `B`. Every completion has

\[
 c_0=\frac{c_i+V-A_i}{3^i},\qquad
 V_{\min}\le V\le V_{\max}.                         \tag{I}
\]

Thus the integer enclosure from (I) can be rejected if it misses
`[1,n-1]`. The enclosure does not assert attainability of every value
between its endpoints. Equal states can be memoized with their
reconstruction data; negative intermediate carries cannot be removed.

For example, the actual words from `369` and `368` at time nine have
odd positions `(0,2,8)` and `(4,5,6)`, endpoint `20`, and carries
`277` and `304`. Their backward carries are

\[
 c_3=0,\quad c_2=-64,\quad c_1=-12,\quad c_0=1.
\]

The exact successful repair is lost if intermediate carries are
required to be nonnegative. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/ordered_prefix_repair/evidence/_index|finite
driver]] compares the whole repair output with direct simulation of
every smaller positive origin for `2<=n<=64`, `1<=t<=18`, and retains
this signed example separately. It imposes no state cutoff on these
trees.

## Deep runs seed debts, not independent choices

The actual local identity

\[
 1^d00\quad\longmapsto\quad0\,1^{d-1}01             \tag{U}
\]

increases the carry by `3^d` and replaces a positive local input `x`
by `x-1`. If the block starts at time `a` after `j` odd steps,
leaving the earlier word fixed would decrease the original seed by
`2^a/3^j`, which is nonintegral for `j>0`. Instead (R) starts its
earlier-prefix repair with debt `c_j=2^a`.

A strict splice requires the earlier replacement odd positions to
be less than `a`. The first odd in the new block is at `a+1` when
`d>=2`, but at `a+2` when `d=1`. Using this first odd as the bound
in (R) allows extra earlier positions at or after `a`. It is a valid
larger algebraic search, but the actual local input at time `a`
need not remain `x-1`.

The distinction occurs on the actual paths from `63` and `62`:
their words `11111100` and `01111101` meet at `182`. Applying (U)
at each suffix cut `a=0,...,5` of the depth-six run gives six seeded
searches. The enlarged searches all return only `62`. The strict
search succeeds only at `a=0`. At `a=1`, the original value is `95`
and the replacement value is `31`, not `94`. Multiple suffix cuts
have therefore produced one repair, not independent chances to
reach a new earlier origin.

Two further restrictions are exact. If two positive seeds share
their first `a` parity bits, they are congruent modulo `2^a`.
Consequently every `0<m<n` repair changes a bit at some
`a<log_2(n)`. Late edits of uniformly bounded extent cannot suffice.
Also, at a maximal run start preceded by an odd-length even
separator, the first earlier-prefix equation in (R) has residue
zero and dies. These facts, the single-even-gap complement and the
uniqueness of (U) among two-zero balanced local words are proved in
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/ordered_prefix_repair/local_replacements|local
replacements]].

## An all-time obstruction to the equal-count relaxation

For a positive seed which reaches `1`, let `tau(n)` be its first
hitting time and `K(n)` the odd count before that time. Define

\[
 \lambda(n)=2K(n)-\tau(n).
\]

Two such seeds have a common endpoint at the same elapsed time and
with the same odd count if and only if their `lambda` values agree.
For necessity, extend the common endpoint to `1` simultaneously.
Any visits to `1` after the first differ by copies of the two-step
cycle `1,2`, each with one odd step; they leave `2K-tau` unchanged.
For sufficiency, equality of `lambda` implies equal parities of the
first hitting times. At a common later time when both are at `1`,
their counts are `(t+lambda)/2` and therefore agree.

Literal finite iteration gives `tau(27)=70`, `K(27)=41`, so
`lambda(27)=12`; every `1<=m<27` reaches `1` with
`-4<=lambda(m)<=0`. Thus **no horizon** admits a smaller equal-time,
equal-count repair of `27`. In particular, the actual maximal
depth-six run at time `33`, followed by two even steps, does not
force this restricted whole-prefix repair. This is a convergent
control with an all-time proof, not a counterexample on `F_V`.

The deciding lesson is that a universal positive-orbit propagation
law for these restricted repairs is false. An argument restricted
to `F_V` must genuinely use its infinite hypotheses; longer scans
on the same convergent controls do not test that missing implication.

## Relaxing the local count and clock

[[theory/g2_divergence/L888_long_run_local_coalescence/_index|L888,
tier 0]], removes the equal-count restriction locally. For
`d>=(2e+2)(2^(e+1)-1)`, a positive input `x=2^d u-1` with actual
prefix `1^d0^e` has only two possible smaller positive competitors
at time `d+e`: `x-1`, and `(x-2)/3` when integral. Both require
`e>=2`. Their exact words are (U) followed by `e-2` zeros, and
`1^d01` followed by `e-2` zeros. The second has one extra odd step.

The proof uses a finite set of rational shadows determined by `e`.
Each shadow either reaches `-1` or takes too many even steps within
the explicit depth threshold; a final carry identity leaves the
two neighbors. It does not assume convergence of rational or
negative trajectories. Deepening the run at a fixed following gap
therefore cannot create an expanding collection of local choices.
On a divergent orbit both neighbors still tend to infinity, leaving
the original fixed-origin problem unpaid.

The second neighbor at an internal cut is the preceding point's
half-neighbor:

\[
 \frac{x_s-2}{3}=\frac{x_{s-1}-1}{2}.
\]

The next attempted relaxation changes accelerated inverse exponents
while retaining the number of inverse odd steps within that run.
The exact height inequality in
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/ordered_prefix_repair/local_replacements|local
replacements]] shows that every nontrivial legal retiming overshoots
the run's left-edge value. It supplies no new smaller branch there.
This rejects that specified retiming mechanism, not changes crossing
the earlier separators or arbitrary additional inverse odd steps.

## Live obligation and post-mortem

The finite repair carries the complete earlier congruence and proves
actual realization of every acceptance. Its defining gap is still
existence: for one least positive `F_V` seed, force a nonzero accepted
decrement strictly below that same seed, or construct an asynchronous
version of (D) with equally explicit guards and height control.

The attempted suppliers fail at distinct links. Suffix counting
does not give independent repairs and may immediately hit residue
zero. A universal equal-count propagation rule fails for `27` at
every horizon. Allowing local odd-count changes gives only L888's
two neighbors, and retiming the fixed number of inverse odd steps
inside the run makes the nontrivial branch larger. A further attempt
combines disjoint local unit rewrites through the whole actual word:
its exact decrement is `sum_r epsilon_r 2^(a_r)/3^(j_r)`. The
preceding odd counts `j_r` are strictly increasing, so its reduced
denominator is exactly `3^(max j_r)`. These independent local
collisions cannot cancel the earlier debt. None of these failures
is repaired by increasing local depth or the finite search domain alone.

A possible reopening must change the operation through **earlier
separators**, or use additional inverse odd steps, and prove together
their required divisibility and their height bound below the fixed
origin. No such forcing mechanism is presently constructed. Merely
enumerating arbitrary ancestors restates coalescence and is not a
replacement argument. Div, H2 and NT enter the conditional
minimality consumer; they have not been made to force an accepted
repair. The original event/rough-core joint and the all-depth SAT
exclusion therefore remain separate open links of the combined sketch.
