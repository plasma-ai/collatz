---
name: theory/spine_potential/L28_excursion_obstruction_105/_proof
desc: |
  Proof of L28 (excursion obstruction at 105): the depth-7 window
  algebra on 105 mod 128, the first-return uniformity, the growth
  bound, the every-gauge increase, the minimality of depth 7, and
  the straddle caveat that confines the kill.
tags: []
sources: []
created: 2026-07-23T13:00:00Z
updated: 2026-10-07T19:36:07Z
---

# theory/spine_potential/L28_excursion_obstruction_105/_proof

[[theory/spine_potential/L28_excursion_obstruction_105/_index|..]]

***

Conventions as in
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] and
[[theory/spine_potential/L27_schema_v1_impossibility/_proof|L27]] (Syr, block
valuation v, trailing-ones count t); the block algebra (B1)/(B2) is on
[[theory/spine_potential/L26_schema_v1_reduction/_proof|L26's proof page]] and
the trailing-ones dichotomy (D1)/(D2) on L27's.

**Definition (first-return window).** For odd n, the **first-return
window** is the block window from n to the first iterate Syr^j(n),
j >= 1, with t(Syr^j(n)) = 1. It is the natural amortization unit for
trailing-ones gauges: by (D1)/(D2), a t = 1 point is exactly where the
next block valuation can exceed 1.

## Theorem

Every positive odd n = 105 (mod 128) satisfies:

- (a) its determined block window (B1) at depth 7 has valuations
  (2, 1, 1, 1), with affine form (B2) Syr^4(n) = (81 n + 103)/32;
- (b) t(n) = 1, the three intermediate iterates have t >= 2, and
  t(Syr^4(n)) = 1 -- so the first-return window is exactly these four
  blocks, uniformly on the class;
- (c) Syr^4(n) > 2n.

Consequently, for every alpha > 0 and every positive gauge
g : Z_{>=1} -> Q_{>0} (bounded or unbounded), the potential
Phi(n) = n^alpha * g(t(n)) satisfies
Phi(Syr^4(n)) / Phi(n) = (Syr^4(n)/n)^alpha > 2^alpha > 1 on the
entire class -- no threshold, no exceptional lifts. The first-return
window strictly INCREASES Phi: every certificate design whose windows
are forced to end at returns to t = 1 (the natural design for
trailing-ones gauges, including Phi = n * theta^{t(n)}) is refuted for
the whole family at once.

## Proof

**(a)** Iterate (B1) from the class (105, 7): v2(3*105 + 1) =
v2(316) = 2 < 7, next class (79 mod 32) = (15, 5); v2(46) = 1 < 5,
next (23 mod 16) = (7, 4); v2(22) = 1 < 4, next (11 mod 8) = (3, 3);
v2(10) = 1 < 3, next (5 mod 4) = (1, 2). The valuations are
(2, 1, 1, 1), total s = 5; (B2) gives
rho = 27*1 + 9*4 + 3*8 + 1*16 = 103 and 3^4 = 81, so
Syr^4(n) = (81 n + 103)/32 on the class (and 32 divides 81 n + 103
there).

**(b)** The start class 105 mod 128 has n = 1 (mod 4), so t(n) = 1 by
(D1); the intermediate classes 15 mod 32, 7 mod 16, 3 mod 8 are all
= 3 (mod 4), so t >= 2 at each; the endpoint class 1 mod 4 gives
t(Syr^4(n)) = 1. Hence the first return of t = 1 is at block 4 for
every lift.

**(c)** (81 n + 103)/32 > 2n iff 81 n + 103 > 64 n iff
17 n + 103 > 0, true for every n >= 1. (Negative class members such
as n = -23 violate it; the schema domain is the positive odds.)

The consequence is immediate: t = 1 at both endpoints makes the two
gauge factors equal, so the Phi-ratio is the size ratio to the alpha
power, and Syr^4(n)/n > 2 gives Phi(Syr^4(n))/Phi(n) > 2^alpha > 1.
QED.

## Remarks

- **Minimality of depth 7.** The depth is minimal for the theorem as
  stated: depth 6 (the class 105 mod 64) still forces the valuations
  (2, 1, 1, 1), but its window endpoint lives at depth 1, too shallow
  to pin the endpoint's trailing-ones count -- the first-return
  property needs bit 7. Concretely, on the sibling class 41 mod 128
  (equal to 105 mod 64 but not 105 mod 128) the first return is
  t(Syr(n))-dependent: block 5 for n = 41 (t-sequence 1, 5, 4, 3, 2,
  1) and block 7 for n = 169 (t(Syr(169)) = 7, then the (D2) spine
  descends one step per block). The first-return length is therefore
  not class-constant at any finite depth on that branch.
- **Exact intermediate profile.** The intermediates satisfy more than
  the t >= 2 the proof uses: the t-sequence along the window is
  exactly (1, 4, 3, 2, 1), class-constant -- one recharge to t = 4
  followed by the full (D2) spine. The exact form is what downstream
  bookkeeping over (v, t)-words consumes; the proof itself needs only
  the endpoints.

## What this does NOT prove (the straddle caveat)

The tempting stronger claim -- "therefore no potential n^alpha * g(t(n)) admits
ANY certificate" -- is FALSE, and the gap is instructive. A certificate's
descent chain need not stop at the first return to t = 1: from the point 105 the
FIVE-block window has valuations (2, 1, 1, 1, 3) and lands at
Syr^5(105) = 101 < 105. The orbit "gives back" through the v = 3 block
immediately after the excursion, and a window that straddles the excursion
passes for every gauge. Telescoping only binds decompositions OF a segment;
nothing forces a certificate's window boundaries to align with excursion
endpoints. The fifth valuation is not class-determined at depth 7 -- it varies
across lifts -- so the give-back is a per-point event, not a class phenomenon.
What L28 kills is every scheme whose windows are forced to end at t = 1 returns;
what survives is a JOINT design problem -- gauge together with stopping rule --
with the stopping rule now a first-class design variable (see
[[research/spine_potential/excursion_obstruction_105_l28/doors/joint_stopping_rule/_index|the
open door]]).

## Machine verification

`evidence/main.py` checks the window algebra symbolically and on 10^5
lifts (itinerary, affine form, exact t-profile, no early return with a
mutation control, growth), the gauge cancellation at rational alphas
with bribed gauges, the straddle window and the per-point variability
of the fifth valuation, the depth-6 shallowness and the sibling-branch
non-uniformity, and the deep-partition escape probe at depths 8
through 12.
