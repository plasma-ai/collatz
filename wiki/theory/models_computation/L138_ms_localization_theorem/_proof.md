---
name: theory/models_computation/L138_ms_localization_theorem/_proof
title: Proof of L138 (MS localization theorem)
desc: |
  Proof of L138 (MS localization): the segment inventory (one
  strict row per segment, always last, target S1(T(n), 0)), the
  (1)=>(2) walk down a segment, the (2)=>(1) nextpure construction
  into W x {0, 1} lexicographic with its three-case row analysis,
  the shape-localization and margin/Q corollaries, and the D'
  corollary (MS(D') empty via the E(5) -> E(7) -> E(10) -> E(5)
  cycle), with the sign duty of the T4/T6 increment swap made
  explicit.
tags: []
sources: []
created: 2026-07-23T17:14:51Z
updated: 2026-10-07T20:13:35Z
---

# Proof of L138 (MS localization theorem)

***

Notation as in the statement: D, R, the parses S1/S2/S3, the sub-rows
T1-T7 with weak rows {T1, T2, T3, T4, T6} and strict rows {T5, T7},
the shortcut map T, and the MS certificate conditions. Throughout,
"pure" means a pure-a state S1(k, 0) = a^k with k >= 1.

## The segment inventory

From the encoding a^n with n >= 2, the run of D to the next pure-a
state is, reading the sub-row guards directly off the parses:

- n even: T1^((n-2)/2) to S1(2, (n-2)/2), then T2 to
  S2((n-2)/2 + 1, 0) = S2(n/2, 0), then T4^(n/2 - 1) to
  S2(1, n/2 - 1), then T5 to S1(n/2, 0). Total n steps; exactly one
  strict row (T5), applied last.
- n odd (n >= 3): T1^((n-1)/2) to S1(1, (n-1)/2), then T3 to
  S3((n-1)/2, 0), then T6^((n-1)/2) to S3(0, 3(n-1)/2), then T7 to
  S1(3(n-1)/2 + 2, 0) = S1((3n+1)/2, 0). Total n+1 steps; exactly
  one strict row (T7), applied last.

In both cases the segment ends at S1(T(n), 0), visits no
intermediate pure-a state, and applies exactly one strict row, as
its final step. Every intermediate word lies in R (the invariance
of [[theory/models_computation/L18_regular_over_approximation/_index|L18]])
and has length at least 2, so the MS row conditions apply at every
step of the segment. (Evidence leg 1 checks target, step count,
one-strict-row-last, and the word/state agreement for every
n <= 4000.)

## (1) implies (2)

Let Phi: R -> (W', <') be an MS certificate with Phi(S1(n, 0)) =
iota(phi(n)). Fix n >= 2 and walk the segment from a^n: the chain
of values is non-increasing at every step and strictly decreasing
at the final step, so by transitivity of <' (x >= y > z gives
x > z), iota(phi(n)) = Phi(S1(n, 0)) > Phi(S1(T(n), 0)) =
iota(phi(T(n))). Since iota is an order-embedding,
phi(n) > phi(T(n)).

## (2) implies (1): the nextpure construction

Assume phi(n) > phi(T(n)) for all n >= 2.

**The target order.** Set W' = W x {0, 1} with (w, b) <' (w', b')
iff w < w', or w = w' and b < b'. W' is well-founded: an infinite
<'-descending chain has weakly <-descending first coordinates with
at most one consecutive tie at a time (the second coordinate
strictly descends inside {0, 1} across a tie), so it contains
infinitely many strict first-coordinate drops, which would form an
infinite <-descending chain in W. The map iota(w) = (w, 0) is an
order-embedding.

**nextpure is total.** Claim: the forward run of every steppable
non-pure word of R reaches a pure-a state S1(m, 0) with m >= 1
before halting. By the sub-row table: an S2(j, i) word with j >= 1
applies T4 until j = 1, then T5 into S1(i + j, 0) with
i + j >= 1; an S3(j, i) word applies T6 until j = 0, and since its
a-count is then i + 3j >= 1 whenever (j, i) != (0, 0), T7 applies
into S1(i + 3j + 2, 0); a non-pure S1(i, j) word (j >= 1) applies
T1 until i is 1 or 2, then T2 into an S2(j', 0)-form word (handled
above, j' >= 1) or T3 into S3(j, 0) with j >= 1 (handled above).
The halted words of R are "a" = S1(1, 0) (pure), "c" = S3(0, 0),
and the empty word; no sub-row produces S3(0, 0) (T3 emits
S3(j >= 1, 0); T6 emits S3(j-1, i+3), whose a-count is at least 3)
and none produces the empty word (T5/T7 emit pure-a words with
a-count >= 1; every other row's output visibly contains letters),
so "c" and the empty word occur only as initial words, never inside
a run from elsewhere. (Evidence leg 2.) For s non-pure and
steppable, define nextpure(s) as the a-count m >= 1 of the first
pure-a state on the forward run of s.

**The certificate.** Define Phi: R -> W' by: Phi(S1(k, 0)) =
(phi(k), 0) for k >= 1; Phi(s) = (phi(nextpure(s)), 1) for s
non-pure and steppable; Phi("c") = Phi(empty word) = (phi(1), 1).
The two halted assignments are arbitrary — MS constrains a value
only where a step applies to or produces it, and neither word is
produced by any step from R nor steps anywhere.

**Row conditions.** Let s -> s' be any tag step inside R.

- s pure, s = S1(k, 0) with k >= 2. The applicable rows are T1
  (k >= 3) and T2 (k = 2), both weak, and both outputs are
  non-pure. The forward run of s' continues the segment of s, whose
  first pure-a state is S1(T(k), 0) by the segment inventory, so
  nextpure(s') = T(k), and Phi(s) = (phi(k), 0) >'
  (phi(T(k)), 1) = Phi(s') by the hypothesis phi(k) > phi(T(k)) —
  strictly more than the required non-increase.
- s and s' both non-pure. This happens only at weak rows: T5/T7
  output pure-a words, and conversely every weak row outputs a
  non-pure word (T1: pair count j+1 >= 1; T2: an S2(j+1, 0)-form
  word, i.e. (bc)^(j+1); T3 and T6: S3 words; T4: pair count
  j-1 >= 1). Then nextpure(s') = nextpure(s) (the first pure-a
  state of the shared forward run), so Phi(s) = Phi(s'):
  non-increase with equality.
- s non-pure, s' pure. These are exactly the strict rows T5/T7 (by
  the same table inspection). Then s' = S1(m, 0) is the first
  pure-a state of s's run, so m = nextpure(s) and Phi(s) =
  (phi(m), 1) >' (phi(m), 0) = Phi(s'): strict decrease, as
  required.

(Evidence leg 3 checks precisely this case analysis, with the
nextpure bookkeeping cross-checked at every pure-a arrival, along
every run from a state grid and from all encodings n <= 1500.) So
Phi is an MS certificate with boundary trajectory
Phi(S1(n, 0)) = (phi(n), 0) = iota(phi(n)).

## The shape-localization corollary

Immediate from the equivalence: the phi realized as boundary
trajectories (up to iota) are exactly the maps with
phi(n) > phi(T(n)) for n >= 2, so a certificate whose boundary has
property P exists iff a strict T-monovariant with property P does.

## The margin/Q corollary

For phi: Z_{>=1} -> Q_{>=0} with phi(n) >= phi(T(n)) + 1, replace
the pair (w, b) of the construction by the number 2w + b in
Q_{>=0}: the three cases become 2 phi(k) >= 2 phi(T(k)) + 2 >
2 phi(T(k)) + 1 at pure sources, equality on the interior, and
2 phi(m) + 1 > 2 phi(m) at strict rows — an MS certificate with
values in Q_{>=0} and boundary trajectory 2 phi. Its image lies in
(1/N) Z_{>=0} whenever phi's does, which is well-founded. For an
arbitrary phi the image is still well-founded: if phi(n) <= L, the
iterates n, T(n), ... can stay >= 2 for at most L steps (phi drops
by at least 1 at each and stays >= 0), so the T-orbit of n reaches 1
within floor(L) steps; at most 2^(floor(L) + 1) integers do (each
value has at most two T-preimages), so only finitely many image
values lie below any bound, and no infinite descending chain exists.
Conversely, an MS certificate with values in Q_{>=0} whose boundary
trajectory phi has image with common denominator N rescales by N to
an integer-valued map, and the strict inequality
phi(n) > phi(T(n)) from (1)-implies-(2) becomes a margin of at
least 1 after the scaling. If the boundary image admits no common
denominator, the implication (1) => (2) still gives strictness but
no uniform margin; the affine cone classes of
[[theory/models_computation/L137_macro_step_cone/_index|L137]]
always carry
one, which is where the margin normalization there lives.

## The D' corollary

D' is the 2-tag system with productions a -> cb, b -> a, c -> aaa
and encodings E(n) = a^(n-1); its parses are S1(i, j) = a^i (cb)^j,
S2(j, i) = (cb)^j a^i, S3(j, i) = b (cb)^j a^i, and its sub-row
table has the same guard structure with T4': S2(j >= 2, i) ->
S2(j-1, i+3), T5': S2(1, i) -> S1(i+3, 0), T6': S3(j >= 1, i) ->
S3(j-1, i+1), T7': S3(0, i >= 1) -> S1(i, 0) — the T4/T6 increment
swap (1 and 3 exchanged) and the shifted re-entry constants are the
only differences from D, and they redirect the boundary return map
to T'(n) = n/2 for even n, (3n - 1)/2 for odd n. The word-level
20-step cycle a^4 -> ... -> a^6 -> ... -> a^9 -> ... -> a^4 (that
is, E(5) -> E(7) -> E(10) -> E(5)) decomposes into three segments,
each ending in its unique strict-row application (evidence leg 4,
word/state cross-checked). If Phi' were an MS(D') certificate, the
(1)-implies-(2) argument verbatim — its only inputs are
non-increase at weak rows, strict drop at T5'/T7', and
transitivity — would give psi(4) > psi(6) > psi(9) > psi(4) for
psi(k) = Phi'(S1(k, 0)), impossible in a strict order. So MS(D')
is empty.

**Where the sign enters.** The segment inventories of D and D'
differ exactly in the T4/T6 increments and re-entry constants, and
at the boundary level the sign shows up as the EXISTENCE of the
E(5) cycle. A sign-blind rederivation of this page would prove
"MS(D') nonempty iff T' strictly descends on encodings" just the
same, and then fail at this corollary — the cycle is the
sign-seeing datum. The evidence enforces this with a mutation
probe: running D's segment inventory with the D'-incremented
stepper is caught immediately.

## Remarks

- The proof consumes
  [[theory/models_computation/L17_tag_system_equivalence/_index|L17]]'s
  segment facts and
  [[theory/models_computation/L18_regular_over_approximation/_index|L18]]'s
  invariance/parse facts; both are re-derived above at the level of
  detail the argument needs and re-validated by the evidence on the
  ranges it exercises.
- The machine legs exercise finite instances of the structural
  facts (segment inventory, nextpure totality, the construction's
  case analysis, the D' cycle segments); the proof itself is prose
  over all n and quantifies nothing by computation.
