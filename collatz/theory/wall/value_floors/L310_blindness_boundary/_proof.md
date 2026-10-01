---
name: theory/wall/value_floors/L310_blindness_boundary/_proof
title: L310 -- proof
desc: |
  Proof of L310 (blindness boundary): the depth-decrement lemma,
  the cone-data collapse (coast cones congruent, quantum exactly
  twice the lag), window localization with the minimal window
  w(M) = ceil(3M/2) - 1 and its value-exact cap-2 form, the
  structural constancy of column reads along halving runs, and
  the assembly of the boundary with the cited kills.
tags: []
sources: []
created: 2026-07-23T23:19:05Z
updated: 2026-07-23T23:19:05Z
---

# L310 -- proof

***

Throughout, T is the shortcut map T(x) = (3x+1)/2 (x odd), x/2
(x even); v(x) = v_2(x + 1); D3(x) = max_{k >= 0}
(3 v(T^k x) - 2k); a coast is an index with D3 = 0; a pd time is
an index with D3 = 3v.

## Lemma V (depth decrement)

*If x is odd with v(x) = m >= 1, then v(T x) = m - 1.
Consequently an odd x heads a maximal run of exactly v(x)
consecutive odd iterates, and along a maximal halving run
(consecutive even iterates) the odd part x / 2^{v_2(x)} is
constant.*

**Proof.** For odd x, T(x) = (3x+1)/2 and
T(x) + 1 = (3x + 3)/2 = 3(x+1)/2, so
v(T x) = v_2(3(x+1)/2) = v_2(x+1) - 1 = m - 1. Iterating: the
depths along the run are m, m-1, ..., 1, then 0 -- and depth 0
means the value is even (v(y) = 0 iff y + 1 odd iff y even). So
the run of odd iterates headed by x has length exactly m. Along
even iterates T halves, which fixes the odd part. QED

Two immediate consequences used everywhere below: (a) D3(x) = 0
forces v(x) = 0 (the k = 0 term), i.e. every coast value is
even; (b) D3(x) = 0 forces, at k = 1, 3 v(T x) <= 2, i.e.
v(T x) = 0: the index after a coast is also even.

## Lemma CL (cone-data collapse)

*Let s_i < s_j be coast times of an orbit, g = s_j - s_i. The
cone issued at s_j tightens the cone issued at s_i by exactly 2g
at every future offset. Consequently every functional of
coast-cone geometry -- nesting depths, tightening sups,
cross-anchor cone comparisons -- factors through the lag sequence
(l_j) = (s_j - s_{j-1}) of the coast anchors.*

**Proof.** The coast at s means exactly the constraint family
"3 v(x_{s+k}) <= 2k for every k >= 0", a cone with apex value
3 v(x_s) = 0. At an absolute orbit index t >= s_j the s_j-cone
demands 3 v(x_t) <= 2(t - s_j) and the s_i-cone demands
3 v(x_t) <= 2(t - s_i) = 2(t - s_j) + 2g: the newer bound is
lower by exactly

    Q = 2g - 3 (v(x_{s_j}) - v(x_{s_i})) = 2g,

both depths being zero. The tightening amount depends on the
anchor positions alone, so the coast-cone family -- as a
geometric/order object -- is determined by, and determines
nothing beyond, the anchor-position sequence; relabeling by
consecutive differences, the lag sequence. QED

**The discriminating contrast.** Across general pd anchors the
quantum Q = 2g - 3 Delta-v carries the depth increment: pd times
of positive depth have 3v = D3 > 0, and realized orbit data
(evidence, block B) shows Delta-v != 0 at most consecutive
non-coast pd pairs -- the general pd-cone family reads depth; the
coast subfamily provably cannot. This is what makes the collapse
a boundary fact rather than a formality: one step off the coast
stratum, cone geometry sees more than lags.

## Lemma WL (window localization)

*Fix M >= 1 and suppose v(x_{s+k}) <= M for all k >= 0. Set
w(M) = ceil(3M/2) - 1. Then D3(x_s) = 0 iff
3 v(x_{s+k}) <= 2k for all k <= w(M), and w(M) is minimal.*

**Proof.** For k > w(M) we have k >= ceil(3M/2), so
2k >= 3M >= 3 v(x_{s+k}) and the constraint holds for free: the
defining sup restricts to k <= w(M). Minimality: the capped word
with v_k = 0 for k < w(M) and v_{w(M)} = M satisfies every
constraint on the (w(M)-1)-window, yet its w(M) term is
3M - 2 w(M) = 3M - 2(ceil(3M/2) - 1) in {1, 2}, positive -- so
no shorter window decides the event. (The witness is a
certificate-level depth word; no realization claim.) QED

**Value-exact form at M = 2.** On depth profiles capped at 2
(equivalently, parity words with all odd-runs of length <= 2, by
Lemma V), every k >= 3 term obeys 3v - 2k <= 6 - 2k <= 0 <= 3v_t,
so the whole function localizes, not just its zero set:

    D3(t) = max(3 v_t, 3 v_{t+1} - 2, 3 v_{t+2} - 4),

and D3(t) = 0 iff (v_t, v_{t+1}, v_{t+2}) is (0,0,0) or (0,0,1).
The run cap is load-bearing: on the uncapped profile
0,0,0,0,5,... the three-window form undershoots D3 by exactly 7
(the k = 4 term). This form is the workhorse evaluator for
word-level certificate streams on
[[theory/wall/value_floors/L312_mean_lag_floor/_index|L312]].

## Class C constancy (the structural leg)

*Every class-C functional is constant along each maximal halving
run; in particular it cannot distinguish the coast anchors inside
a run from their neighbors, and assigns the whole run the single
value of its shared odd part.*

**Proof.** A class-C value at a point factors through
classification data of the point's odd part. By Lemma V the odd
part is constant along a maximal halving run. QED

Coast anchors always sit inside halving runs (consequences (a)
and (b) of Lemma V: a coast and its successor are both even), so
the currency a coast reader must price -- the arrival and spacing
of re-certification events -- is invisible to any per-point
column read: the column sees one odd part where the anchor
structure sees a run of events.

## The boundary (assembly)

Class W_w: under the cap, each single re-certification is a
w(M)-window event (Lemma WL) -- cheap, local, visible. What is
NOT windowed is (a) the cap M itself, a tail hypothesis
quantified over all future offsets, which no bounded window
certifies, and (b) the aggregation: the count, spacing, and
accumulation of re-issues across unboundedly many anchors. The
committed walls of the flat-return lane (the wall statement and
corridor strata, L294/L295/L296) read windowed or per-anchor
data, and bounded-alphabet high-density words satisfy all such
demands at every cap level -- so no W_w wall confronts cofinal
re-certification. Lemma WL sharpens, and does not contradict,
that wall statement: the wall statement is cap-free, and WL shows
the residual obstruction under a cap is exactly the cap plus the
aggregation.

Class C: constant along halving runs (structural leg, above), so no column read
prices the coast currency; and the committed quantitative verdicts -- the
concrete INTO-1 column tables buy exactly zero of the climb debt, sign-blind --
are consumed as cited. Those two citations are stated in full and their
independent pricing is recorded as the open
[[research/wall/value_floors/blindness_boundary_l310/doors/column_verdict_pricing/_index|column_verdict_pricing]]
door; the claim is scoped modulo them.

Complement: what remains is class A -- anchor-stream readers of
unbounded horizon -- and by Lemma CL its coast-cone sector
factors through the lag sequence. The hunt for a functional that
sees flat returns is therefore exactly the hunt through
lag-sequence functionals and segment-interior refinements: the
gate sequence taken up by
[[theory/wall/value_floors/L311_cone_nesting_death/_index|L311]] and
[[theory/wall/value_floors/L312_mean_lag_floor/_index|L312]]. QED
