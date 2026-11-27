---
name: theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/autonomous_auxiliaries
desc: "Two autonomous max counters and an exact clipped scalar recurrence have finite-state rates."
tags: []
sources: []
created: 2026-10-27T11:50:49Z
updated: 2026-10-27T11:50:49Z
---

# theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/autonomous_auxiliaries

***

Standing: author proof, not independently examined. The word-rate part is
self-contained except for the elementary finite-state fairness lemma in
[[theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/_proof|finite-state fairness lemma]]. The Collatz exclusion consumes the author endpoint
support result L5348, not the excluded sections of L5342.

## Statement and conventions

Let p=(A,B,C)>=0 be updated by constant-free floored min/max digit maps with
finite real weights and nonempty supports. The zero readout is a max row
containing its self argument A+z. The one readout is a genuine min row, so
it has at least two distinct arguments among A,B,C. All four auxiliary rows
are max rows and contain arguments only from B,C. The initial state is any
fixed finite nonnegative vector. Composition reads the canonical bits below
the leading 1 from left to right.

**Theorem.** Such a readout has a fixed finite-state uniform rate on uniformly
fair words. More precisely its rate is either constant or depends only on
the final digit. Therefore W(n)=floor(log2 n)+A(b(n)) cannot be weak on every
actual positive-integer shortcut Collatz edge above the bounded tail.

The theorem assumes no bound on weights or initialization. It is not an
infeasibility verdict for the remaining support patterns, nor a claim about
the existence of bounded Collatz orbits. Its autonomous-auxiliary hypothesis
is essential to this proof.

## 1. Every two-counter max system has constant coordinate rates

For the auxiliary system erase weights and floors, and let F_b act on
subsets of {B,C} by union of the enabled predecessor sets (the Boolean max
map). These maps preserve unions and fix the empty and full sets. Consider
the least image cardinality of their products.

If it is two, a fixed word sends every zero-weight vector to equal output
coordinates. With |weights|<=M, that word of length r resets the unfloored
spread to at most 2Mr, independent of the input. Afterwards spread increases
by at most 2M per digit. On independent fair words the expected age of the
last reset word is bounded, uniformly in total length. Thus the global
unfloored min and max envelopes have an O(1) expected gap. They are scalar
super/subadditive envelopes, so sliding-block transfer gives one common rate
lambda on uniformly fair words, uniformly for every macroscopic prefix and
substring. The floored system has rate max(lambda,0) in both coordinates:
the unfloored trajectory h_k plus (max(-lambda,0)*k+c_N) times the all-ones
vector is a nonnegative supersolution when c_N=o(N) dominates the uniform
prefix error and the fixed initial state. The floored trajectory also
dominates h_k and zero. This is the explicit floor comparison already proved
in [[theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/_proof|low-rank argument]] Section 1.

If the minimum image size is three, take a word u with image {empty,T,D}.
The singleton T has a proper nonempty image under every further word, since
otherwise rank two would be possible. Moreover F_u maps each such image back
to T. If the orbit of T included both singletons, union preservation would
force F_u(D)=T, a contradiction. Thus T is invariant under both digits.
The coordinate outside T is an autonomous scalar row, and the coordinate in
T contains its self argument and may read the other coordinate. At least one
such cross argument exists, since otherwise the minimum rank is four.

The lower coordinate has unfloored mean drift ell and floored rate max(ell,0).
Let h be the mean of the two self weights of the upper coordinate. Its
unfloored rate is max(h,ell): a max-plus path can switch from the lower
coordinate to the upper coordinate at most once, so unrolling bounds every
path by max(h,ell)*k+o(N), uniformly over prefixes. The self path gives h;
a recent occurrence of a digit with a cross argument gives ell, with an
o(N) loss because such occurrences have sublinear gaps. Floors add a zero
starting option and give upper rate max(h,ell,0). All these estimates use
uniform prefix and substring digit frequencies, and finite weights affect
only fixed errors or the stated o(N) terms.

If the minimum image size is four, each digit map is a union-preserving
bijection on the four-element Boolean lattice. It permutes its two atoms;
equivalently each auxiliary row has exactly one argument and the two rows
select different arguments. If both permutations are identities, the two
coordinates are independent scalar walks with their own mean drifts.
Otherwise their permutation phase is an irreducible two-state automaton.
Its stationary distribution is uniform, including when both digits swap
and the chain has period two. The finite-state fairness lemma makes the
additive drift along either labelled coordinate trajectory the same:

    lambda = (w_0B+w_0C+w_1B+w_1C)/4.

Here w_bi is the weight on the unique argument in output row i. Uniform
substring estimates give the floored scalar trajectory rate max(lambda,0).
Since the rates of both trajectories coincide, permutation back into the
physical coordinates does not alter the conclusion.

We have proved in every case that there are fixed beta,gamma>=0 with

    B_k=beta*k+o(N), C_k=gamma*k+o(N),     uniformly 0<=k<=N,     (AUX)

on any uniformly fair family of length N. The finite initial state changes
these estimates by at most a fixed constant by nonexpansiveness.

## 2. Reduce the readout to a scalar clipped walk

At a zero digit let L_k be the maximum of zero and the enabled auxiliary
arguments in its readout row; an empty auxiliary list means L_k=0. At a one
digit let U_k be the maximum of zero and the minimum of the enabled auxiliary
arguments in that row. This latter list is nonempty by the genuine-min
assumption. Define

    l = max({0} union {beta or gamma for zero auxiliary arguments}),
    u = min({beta or gamma for one auxiliary arguments}).

Then L_k=l*k+o(N), U_k=u*k+o(N), uniformly at the applicable positions; using
k-1 instead of k for the auxiliary input changes only a fixed error.

If the odd row includes self with weight a, the exact scalar updates are

    digit 0: A_k=max(A_(k-1)+z,L_k),
    digit 1: A_k=min(max(0,A_(k-1)+a),U_k).                    (CLIP)

The second identity follows by distributing max(0,.) over the minimum. If
odd self is absent, replace the second update by A_k=U_k. Put alpha=(z+a)/2
when that self argument exists.

## 3. Ordered barriers l<=u

Suppose first that odd self exists. Ignoring the upper caps gives a scalar
max walk with injections L_k and zero floors. Unroll at its last injection
or last zero floor. Uniform substring digit sums bound it above by

    max(alpha,l)*k+o(N).

For a lower comparison remove zero injections and all floors, retaining the
odd caps U_k. Unroll at its last cap (or at the initial value); this gives

    A_k >= min(alpha,u)*k-o(N), and also A_k>=0.

If l<=alpha<=u these two estimates agree. If alpha<l, use the last zero:
it sets A at least L_j, and j=k-o(N) for macroscopic k. Subsequent odd caps
are at least u*k-o(N)>=l*k-o(N); the cumulative own-weight loss over that
final run is o(N). Hence A_k>=l*k-o(N), matching the upper bound. If alpha>u,
use the last one instead: it caps at U_j, subsequent zero injections are
at most l*k+o(N)<=u*k+o(N), and the final run has length o(N). This matches
the lower bound. In all cases,

    A_k = min(u,max(l,alpha))*k+o(N).                          (ORDERED)

If odd self is absent, every one resets to U_j. The last one is within o(N)
of any macroscopic endpoint, and subsequent zero steps preserve rate u
because their injection rate l is no greater. Thus A_k=u*k+o(N).

All assertions uniform over k follow by first handling k>=eta*N and then
using the bounded-weight Lipschitz growth bound O(eta*N)+O(1) at short prefixes.

## 4. Crossed barriers l>u

At a final zero the lower bound is L_k=l*k+o(N). The last one was within
o(N) steps; it capped or reset the value to at most u*k+o(N). The intervening
zero run has bounded per-step self weight and injections at most l*k+o(N),
so the matching upper bound follows. At a final one the upper bound is
U_k=u*k+o(N). A recent zero set the value to at least l*k-o(N); subsequent
one steps cannot take it below u*k-o(N), since every cap has that lower
bound and the total own-weight change during the run is o(N). Therefore

    A_k = l*k+o(N) when the final bit is 0,
    A_k = u*k+o(N) when the final bit is 1.                    (CROSSED)

This argument also covers absence of odd self. Crossed barriers can produce
linear oscillations between the two terminal states, so replacing this
conclusion by a single scalar rate would be false.

There is a finite version of all scalar estimates. Let E bound the absolute
errors of the applicable barriers from l*k and u*k. When odd self exists,
let E_delta bound the prefix errors of the self-increment sum from alpha*k;
otherwise put E_delta=0. Let g be the longest monochromatic run in the word,
B bound the absolute self increments, and R=max(l,u,|alpha|), omitting alpha
when absent. At every prefix the absolute difference from the predicted
constant or last-digit rate times its length is at most

    A_0 + E + 2*E_delta + (R+B)*(g+1).                       (FINITE)

For the unclipped envelope comparisons the errors are at most
A_0+E+2*E_delta. In the last-opposite-digit comparisons the last run costs
at most Bg in increments and Rg in moving its barrier time; its barrier
error costs E. Prefixes before the first opposite digit have length at most
g and are covered by the initial-state term and the same bounds. These are
exact finite inequalities, and give a direct interface to exhaustive tests.

## 5. From sequential rate estimates to the arithmetic obstruction

(ORDERED) and (CROSSED) give the finite-state rate condition used by L5348,
with either one state or the two last-digit states. The sequential uniformly
fair formulation implies the quantitative formulation there: if no finite
fairness parameters and length threshold gave a specified rate error, choose
successively stronger fixed block tests and tolerances to form a uniformly
fair counterexample family. This contradicts the estimates just proved.

For that finite automaton L5348 supplies a nonempty closed support of actual
fair expanding integer endpoint pairs x -> y. Select a source state of
smallest readout rate in the support. Since W has rates 1+r_s>0 and the
limiting endpoint length ratio is q0>1, its descendant y eventually has
larger W than x. This contradicts weakness. These are actual positive
integer segments with their leading digit and fixed initial counter vector;
distinct segments are not claimed to be one divergent orbit.

In the residual support census, exactly 78 of 649 profiles satisfy the
autonomous-auxiliary hypothesis. This argument alone leaves 571 profiles for the other cases
in the [combined proof](_proof.md).
The 78 count is a finite structural computation; the proof above applies to
all 1296 choices in this whole autonomous-auxiliary support class and all
finite real weights, with 1218 already removed by the low-rank result.
