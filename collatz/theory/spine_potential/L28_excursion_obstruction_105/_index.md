---
name: theory/spine_potential/L28_excursion_obstruction_105
desc: |
  L28 (excursion obstruction at 105): on the class 105 mod 128 the
  first-return-to-t=1 window strictly increases EVERY potential
  n^alpha * g(t(n)) -- run-based amortization is dead for all
  trailing-ones gauges -- while a straddling window passes, so the
  potential family itself survives. Proved; map: Syr.
tags: []
sources: []
id: L28
statement: |
  Every positive odd n = 105 (mod 128) satisfies: (a) its determined block
  window at depth 7 has valuations (2, 1, 1, 1), with affine form
  Syr^4(n) = (81 n + 103)/32; (b) t(n) = 1, the three intermediate
  iterates have t >= 2, and t(Syr^4(n)) = 1 -- the first-return
  window is exactly these four blocks, uniformly on the class;
  (c) Syr^4(n) > 2n. Consequently for every alpha > 0 and every
  positive gauge g : Z_{>=1} -> Q_{>0}, the potential
  Phi(n) = n^alpha * g(t(n)) strictly increases over the
  first-return window on the entire class -- no threshold, no
  exceptional lifts: run-based amortization is dead for all
  trailing-ones gauges. NOT proved (the straddle caveat): the
  five-block window from 105 has valuations (2, 1, 1, 1, 3) and
  lands at 101 < 105, so windows straddling the excursion pass and
  the family n^alpha * g(t(n)) is not killed outright. [map: Syr]
status: proved
tier: 0
depends_on: [L26, L27]
created: 2026-07-23T13:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L28_excursion_obstruction_105

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L28_excursion_obstruction_105/_proof|_proof]]: Proof of L28 (excursion obstruction at 105): the depth-7 window
algebra on 105 mod 128, the first-return uniformity, the growth
bound, the every-gauge increase, the minimality of depth 7, and
the straddle caveat that confines the kill.

[[theory/spine_potential/L28_excursion_obstruction_105/evidence/_index|evidence/]]: Machine evidence for L28: the depth-7 window algebra and exact
t-profile on 10^5 lifts, the early-return scan with a mutation
control, the growth bound, gauge cancellation at rational alphas
with bribed gauges, the straddle window and its per-point
variability, depth minimality, and the deep-partition escape
probe.

***

**Significance.** This is the witness-class kill of run-based
amortization: one explicit residue class, 105 mod 128, on which the
window "from n to the first return of t = 1" -- the natural
amortization unit for every trailing-ones gauge -- strictly increases
every potential of the form Phi(n) = n^alpha * g(t(n)), for every
exponent and every positive gauge at once. The mechanism is endpoint
cancellation: both window endpoints have t = 1, so the gauge factors
cancel identically and the ratio is the pure size ratio
(81 n + 103)/(32 n) > 2. Certificate designs whose windows are forced
to stop at returns to t = 1 (including the theta-gauge design
Phi = n * theta^{t(n)}) fail on this class with no threshold and no
exceptional lifts.

**The caveat is load-bearing.** The theorem does NOT kill the potential family:
from the point 105 the five-block window -- one block past the first return --
has valuations (2, 1, 1, 1, 3) and lands at Syr^5(105) = 101 < 105. Windows that
straddle the excursion pass for every gauge, and nothing forces a certificate's
window boundaries to align with excursion endpoints. What dies is every
FIRST-RETURN stopping rule; what survives is the joint design problem of gauge
together with stopping rule, tracked behind
[[research/spine_potential/excursion_obstruction_105_l28/doors/joint_stopping_rule/_index|the
open door]].

**How to verify.** [_proof.md](_proof.md) is one page of residue
arithmetic given the block algebra (B1)/(B2) on
[[theory/spine_potential/L26_schema_v1_reduction/_proof|L26's proof page]] and
the dichotomy (D1)/(D2) on
[[theory/spine_potential/L27_schema_v1_impossibility/_proof|L27's]].
`evidence/main.py` cross-checks the itinerary, the exact t-profile,
the absence of early returns (with a mutation control), the growth
bound, the gauge cancellation at several rational alphas, the straddle
window, the depth-7 minimality, and the deep-partition escape probe --
all in exact integer arithmetic.

**Dependency roles.**
[[theory/spine_potential/L26_schema_v1_reduction/_index|L26 supplies the
depth-7 block algebra (B1)/(B2) the window computation rides]], and
[[theory/spine_potential/L27_schema_v1_impossibility/_index|L27 supplies the
trailing-ones dichotomy (D1)/(D2) that pins the window's t-profile]].

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim in the certificate stratum: the witness-class kill
of first-return amortization, with the straddle caveat that keeps
the potential family alive]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), and author-recorded at tier 0. An independent
fresh-context refutation review -- a direct-iteration sweep of 2 x 10^5 lifts
confirming the block-4 first return, the (2, 1, 1, 1) valuations, the
exact affine form, the growth bound, and the (1, 4, 3, 2, 1) t-profile
with zero deviants; gauge bribes at five rational alphas crossed with
five extreme gauge values, cross-multiplied in exact arithmetic; a
partition of the class into all 126 subclasses at depths 8 through 13,
every one inheriting the window and endpoints (with a blindness control
confirming the partition machinery can see escapes where they exist);
per-point straddle variability across 10^4 lifts; and an independently
rebuilt symbolic census of the t-exactness pinning criterion over all 64
odd classes mod 128, agreeing with direct iteration everywhere -- is
described here as having failed to refute the claim; no report, grade or
verification record of that review is retained in this repository, so it
warrants no tier, and the claim stands as author-recorded until a record
is filed under `evidence/verify/`. The census described also shows the
pinning phenomenon is not unique to 105 (26 of the 64 classes pin),
consistent with this page claiming no uniqueness. The statement's
positivity qualifier is load-bearing: negative class members violate the
growth bound (n = -23 lands at -55 < -46), as the proof's domain remark
records. No Lean declaration for this claim exists in this tree, and no
tier is asserted on kernel grounds.

## Roadmap

- [x] Proved in [_proof.md](_proof.md): on the class 105 mod 128 the
  first-return window strictly increases every potential
  n^alpha * g(t(n)) -- no threshold, no exceptional lifts.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  revision and paths, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes left none.
- [x] The straddle caveat is carried in-statement: the potential family
  itself survives, since windows straddling the excursion pass for
  every gauge.
- [x] Walled doors:
  [[research/spine_potential/excursion_obstruction_105_l28/doors/deep_partition_escape/_index|deep_partition_escape]],
  [[research/spine_potential/excursion_obstruction_105_l28/doors/early_return_hunt/_index|early_return_hunt]],
  [[research/spine_potential/excursion_obstruction_105_l28/doors/endpoint_gauge_bribe/_index|endpoint_gauge_bribe]].
- [ ] The open front:
  [[research/spine_potential/excursion_obstruction_105_l28/doors/joint_stopping_rule/_index|joint_stopping_rule]]
  -- gauge together with stopping rule as a joint design problem: every
  first-return rule is dead, no joint design is exhibited, and no theorem bars
  one.

**Next:**

1. Test the door's candidate rules against the 105-class give-back:
   stops at give-back points (t = 1 reached by a block with v >= 2) and
   at (v, t)-word boundaries -- a viable rule must genuinely straddle
   there.
2. Resolve per-point versus class-determined straddling: the fifth
   valuation from 105 mod 128 varies across lifts at depth 7, so a
   straddling rule must work per-point or find deeper classes on which
   the give-back block is determined (bookkeeping in
   [[theory/spine_potential/L37_vt_transition_structure/_index|L37]]).

## Research

Approaches and exploratory work concerning L28 are collected in
[[research/spine_potential/excursion_obstruction_105_l28/_index|its research collection]].
