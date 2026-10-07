---
name: theory/wall/wallb/d1/L194_ra1_admission_bar
desc: |
  L194 (the R_A1 candidate through the admission bar): D3(x) =
  max_{k>=0} (3 v_2(T^k(x)+1) - 2k), R_A1 = log2 x + (5/24) D3 —
  the door-1 mixed-scale candidate. Bar-PASS at exhibit grade:
  exact window laws W0/W1, certified recession, prepaid jump
  responses, class exit from the fixed-template kill by a
  same-(K, t) witness pair, mechanical gate on a 420-window
  battery. NOT delta-valid: the tail-loud face is the open
  validity door. Map: T, q = 3.
tags: []
sources: []
id: L194
statement: |
  q = 3 throughout; T is the 2-branch map T(x) = (3x+1)/2 for odd
  x, x/2 for even x; L3 = log2 3; every committed sign decision is
  an integer power comparison (the shared tools package fixes the
  map definitions). THE CANDIDATE (this row owns the definition):
  for positive integers x,
  D3(x) := max_{k >= 0} (3 v_2(T^k(x) + 1) - 2k),
  R_A1(x) := log2(x) + (5/24) D3(x)
  = log2(x) + (5/8) max_{k >= 0} (v_2(T^k(x)+1) - (2/3) k).
  D3 is total: the discount rate 2/3 per T-step strictly dominates
  T's maximal log-growth rate (integer certificate 3^3 < 2^5, i.e.
  L3 - 1 < 2/3), so the max is attained at
  k <= 3 log2(x+1)/(5 - 3 L3) and evaluators run a certified
  stopping rule that fails loud at its cap, never returning a cap
  artifact. The 2/3 discount is justified by that in-row
  certificate alone. Companion certificates: 3^8 < 2^13
  (beta = 5/8 > L3 - 1: the ledger drop pays the climb gain) and
  3^19 < 2^31 (5 - 3 L3 > 2/19, the tail-quiet threshold slope).
  CLAIM: R_A1 passes the door-1 admission bar at EXHIBIT GRADE,
  with the validity face OPEN. The exhibit:
  (W0) ALL-EVEN WINDOWS: for any window of K even steps,
  Delta D3 = min(D3(x_K), 2K), in [0, 2K]; in particular D3 >= 0
  everywhere.
  (W1) IN-CLIMB ANCHOR WINDOWS: for x_0 = 2^t(2w+1) - 1 with
  t >= K + 6 (parity word 1^K, v_2(x_i + 1) = t - i exactly), with
  S3 := max_{k >= t} (3 v_2(x_k + 1) - 2k) the post-climb tail sup:
  D3(x_0) = max(3t, S3), D3(x_K) = max(3(t - K), S3 + 2K), so
  Delta D3 = max(3(t-K), S3 + 2K) - max(3t, S3) — max-affine
  (tropical) in (t, S3), never affine. TAIL-QUIET case
  (S3 <= 3t - 5K): Delta D3 = -3K exactly and the window response
  24 Delta log2 x + 5 Delta D3 is negative for members above an
  explicit size (K(L3 - 13/8) + eta with eta the vanishing
  finite-size correction; certificate 3^8 < 2^13) — the +K(L3 - 1)
  climb gain is ABSORBED by the depth-ledger drop. TAIL-LOUD case
  (S3 >= 3t): Delta D3 = +2K and the response is POSITIVE — the
  OPEN VALIDITY FACE, stated loud. RECESSION THEOREM (certified):
  S3 <= t(3 L3 - 2) + 3 log2(2w + 1), so every member with
  2t >= 19 (3 bitlen(2w+1) + 5K) is tail-quiet (slope certificate
  3^19 < 2^31): for every fixed w the recession direction
  t -> infinity is eventually tail-quiet with Delta D3 = -3K
  exactly.
  (JUMPS) JUMP_X1 (x_0 = 2^K x_K into the climb) and
  F5 = JUMP_2K (x_0 = 2^{2K}(2^s v - 1), the scale-tuned deep-entry
  family): Delta D3 = +2K at every member and the response is
  -K + (5/24)(2K) = -(7/12)K < 0, CONSTANT in (t, w), while the
  v_2(x + 1) increment of the same window jumps by +t, unbounded —
  the entry is PREPAID at the predecessor; this is the escape
  coordinate. JUMP_X: bounded Delta D3 <= 2K with negative response
  on the grids; one engineered deep-tail member at K = 2
  (w~ == -1 mod 2^40) responds positively — the short-window
  approach face, recorded with the tail-loud face. DESC: W0 applies,
  response < 0 always.
  (CLASS EXIT) Witness pair at (K, t) = (4, 60): two anchor
  members, both == -1 mod 2^t, with every probed nu2-coordinate
  increment IDENTICAL across the two windows (including the
  scale-tuned x +- 2^K forms) and the same parity class, yet
  Delta D3 = -3K on one and +2K on the other. A fixed-template
  window response with equal inputs gives equal outputs up to a
  vanishing log-part gap, so no template at ANY fixed (K, m, U)
  reproduces R_A1's responses: R_A1 exits the killed class exactly
  through the JUMP_X1/JUMP_X increment-vector-constancy hypothesis
  — its response reads climb depth at unboundedly many 2-adic
  scales through the discounted forward orbit, not through any
  fixed finite observable set.
  (BAR CLAUSES) (i) responses on the anchor family AND both jump
  directions (plus DESC and F5), symbolic in (t, w) via W0/W1 and
  the recession theorem, and on grids with members to ~2^608 (the
  ~2^180 convention met and exceeded; caps loud); (ii) the climb
  response absorbs the +K(L3 - 1) gain non-affinely (max-affine in
  (t, S3), recession branch negative), so the fail criterion
  (anchor response affine with kill-cone coefficients) is
  definitively not met; (iii) the candidate emits no fixed-template
  certificates (it exits the class); the mechanical gate is a
  420-window verdict-for-verdict cross-check of the exact window
  trichotomy on the sub-functional R_M = log2 x + (5/8) v_2(x+1)
  at delta = 1/8 by two independently derived exact verdict routes,
  restating by content the original cross-check against the
  canonical checker of the kill program's certificate calculus
  (L167).
  WHAT IS NOT CLAIMED: (1) R_A1 is NOT delta-valid as-is — on
  tail-loud anchor windows (members committed at x_0 ~ 2^181) and
  on short-window approach segments the response is positive;
  approaching a dominant future deep entry raises D3 at rate 2 per
  step (its depth at rate 2/3); bar-PASS is an exhibit-grade
  pre-test only. (2) The
  amortization of that face — bounding how much tail-loud approach
  an orbit can sustain — is the prepayment-ledger theory (L241's
  terrain), not claimed here. (3) The candidate's data are
  (3, +1)-side; the 3n-1 twin has its own mirror functional and no
  sign-consuming content is claimed at this row. (4) q = 3
  everywhere. Every quantitative leg above is machine-checked in
  exact integer arithmetic by this claim's evidence [map: T, q = 3]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T01:20:00Z
updated: 2026-10-07T22:49:45Z
---

# theory/wall/wallb/d1/L194_ra1_admission_bar

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L194_ra1_admission_bar/_proof|_proof]]: Proof of L194: totality of D3 from the rate certificate; Lemma W0
by the even-point vanishing of the germ term; Lemma W1 by the
exact in-climb depth sequence and tropical re-indexing; the
recession theorem from the (x+1)-clock growth identity; the jump
responses by W0 plus prepayment; the class exit by the witness
pair against the fixed-template response shape; the bar clauses
assembled.

[[theory/wall/wallb/d1/L194_ra1_admission_bar/evidence/_index|evidence/]]: Machine evidence for L194: the certificate trio, W0 sweep, the
W1 anchor grid with certified recession, the engineered
tail-loud face at ~2^181, all four jump families, the ~2^608
grid-reach pin, the non-(r, E)-factoring witness, the two-route
420-window R_M gate, and the (4, 60) class-exit pair. Exact
integer arithmetic; quick and full both < 1 s; exit 0 = green.

***

**Significance.** The definitional row of the door-1 engine chain: every
mixed-scale result of the lane — the prepayment ledger
[[theory/wall/wallb/d1/L241_prepayment_ledger/_index|L241]], the
cascade-or-descend dichotomy
[[theory/wall/wallb/d1/L242_cascade_or_descend/_index|L242]], the corridor bar,
the blocked-corner structure read, and the end-to-end amortization map —
reads R_A1 from this page, so definitional fidelity here is load-bearing
for the whole stratum. The candidate assembles three proved inputs (the
quarter-bit wedge of L142, the linear entry-depth budget of L65(ii), the
germ-ledger coordinate of L112 — all cited as sources, none consumed as
an exemption): D3 reads the germ(-1) depth v_2(. + 1) along the entire
discounted forward orbit, which makes R_A1 a functional of unboundedly
many 2-adic digits. That is exactly the data signature the door-1 kill
theorems cannot reach: the fixed-template kills price every functional
whose window response is affine in a fixed finite family of coordinate
increments, and the exhibit's witness pair shows R_A1's response is not
a function of any such family. The admission bar this row passes is the
door program's kill-first pre-test — survive the recorded kill families,
absorb the climb gain non-affinely, and cross-check the shared
certificate calculus mechanically — nothing more: the candidate's
validity theory is deliberately left to its own rows.

**Conventions.** T is the 2-branch map; step counts are T-steps and are
never comparable across maps (the shared tools package fixes the
definitions). "Response" of a window [x_0, x_K] always means the sign of
24 Delta log2 x + 5 Delta D3, decided by the exact integer comparison
x_K^24 2^(5 Delta D3) vs x_0^24 — no floating point anywhere. D3
evaluation is by forward scan under the certified stopping rule (the
majorant decays by at least 5 - 3 L3 > 2/19 per step, certificate
3^19 < 2^31); an evaluator that reaches its cap fails loud. The jump
family names JUMP_X1, JUMP_X, F5 = JUMP_2K, DESC are the kill program's
window families, named by their construction (deep-entry doubling
chains, all-even descents); the increment-vector-constancy hypothesis
they exit is the kill class's defining hypothesis (its home is the
certificate-calculus row L167, cited as a bare id).

**Scope.** q = 3, positive integers, committed domain of the door-1
program. Bar-PASS is exhibit grade: the grids and the battery are the
committed exhibit, with symbolic coverage exactly where W0/W1 and the
recession theorem prove laws in (t, w) — no delta-validity, no
amortization, and no twin-sign content is asserted. The historical
statement of this row carried two figures repaired here without change
of content: the grid-reach figure — the committed grids top
out at ~2^608 (the JUMP_X1 tuple t = 600, K = 8), not the ~2^950 an
earlier surface printed; the load-bearing ~2^180 convention is true and
exceeded — and the discount-rate attribution — the 2/3 rate was once
narrated as transported from L65(ii)'s budget, but that budget counts
charter-map C steps and transports to rate 1 on the T clock, so the
attribution was an echo: the rate is justified in-row by 3^3 < 2^5, as
the statement records.

**Area frame.** [[theory/wall/_index|The wall chapter's kill-first discipline
run as an admission bar: the door-1 candidate is registered only after
surviving the recorded kill families, its two dead approach routes are
walled with their defects named (an unsound validity-consequence exit,
the whole bounded-scale class), and the face a resolving theory must
still pay — tail-loud validity — is left as the honest open door]].

**Standing.** Proved as stated (see [_proof.md](_proof.md)): the window
laws and the recession theorem are short exact arguments, and every
grid, certificate, witness, and the 420-window gate is exercised by this
claim folder's evidence in exact integer arithmetic. The class-exit
argument was repaired before any external consumption: its first draft
argued the exit through consequences of the kill program's
delta-validity hypothesis — an unsound route, since R_A1 does not
satisfy that hypothesis (the open face below) — and the corrected
argument exits through the increment-vector-constancy hypothesis by the
witness pair alone; the unsound route is walled as a door. The
mechanical gate is restated by content at this evidence home: the
original exhibit cross-checked the trichotomy against the kill program's
frozen checker as a black box, and the rebuilt evidence re-derives the
same 420-window battery through two independently derived exact verdict
routes (the checker itself is L167's terrain). Verification channel: an
independent adversarial batch verification charged to refute this row
failed with no finding attached, and a later fresh-context
re-verification re-confirmed it, attaching the grid-reach correction
folded into the statement above. The open faces are doors: the
tail-loud validity face (the honest door of the whole candidate), and
the walled first-draft exit route. On 2026-10-07 the statement's bar
clause (iii) was corrected from a cross-check "against the canonical
checker of the kill program's certificate calculus" to a cross-check
"by two independently derived exact verdict routes", restating the
original by content, as the evidence's MG leg (`evidence/main.py`,
section 8) and [_proof.md](_proof.md) section 6 record; the canonical
checker is L167's terrain, not run by this claim's evidence. On the
same date [_proof.md](_proof.md) section 1's even-step clause was
corrected from "halves x + 1 minus 1/2" to "maps x + 1 to
(x + 1)/2 + 1/2 <= (3/2)(x + 1)"; the bound it supports is unchanged.
On 2026-10-07 the statement's not-claimed clause (1) was corrected from
"raises D3 at rate 2/3 per step" to "raises D3 at rate 2 per step (its
depth at rate 2/3)": a dominant future term 3 v_2(T^k(x) + 1) - 2k gains
+2 as k drops by one, as the W1 tail-loud case (Delta D3 = +2K over K
steps) and [_proof.md](_proof.md) section 3 record.

## Roadmap

- [x] Proved as stated at exhibit grade: window laws W0/W1, the
  certified recession theorem, all four jump families, and the
  (4, 60) class-exit witness pair, every quantitative leg
  machine-checked in exact integer arithmetic (quick and full
  both < 1 s, exit 0).
- [x] Tier 0 with the channel disclosed: an adversarial batch
  verification failed to refute with no finding, and a fresh-context
  re-verification re-confirmed, its grid-reach correction folded
  into the statement; both statement repairs (grid reach,
  discount-rate attribution) disclosed in Scope.
- [x] The unsound first-draft exit route is walled
  ([[research/wall/wallb/d1/ra1_admission_bar_l194/doors/exit_via_delta_validity/_index|exit_via_delta_validity]]),
  and the whole s1 bounded-scale class is bar-FAIL
  ([[research/wall/wallb/d1/ra1_admission_bar_l194/doors/s1_bounded_scale_closure/_index|s1_bounded_scale_closure]]).
- [ ] R_A1 is not delta-valid: the tail-loud face is open —
  [[research/wall/wallb/d1/ra1_admission_bar_l194/doors/validity_face/_index|validity_face]]
  — and its close is a budget on tail-loud approach, not a repair of the
  candidate.

**Next:**
1. Push the validity face through the prepayment-ledger theory
   ([[theory/wall/wallb/d1/L241_prepayment_ledger/_index|L241]]) and the
   cascade-or-descend dichotomy
   ([[theory/wall/wallb/d1/L242_cascade_or_descend/_index|L242]]): bound how
   much tail-loud approach an integral orbit can sustain.
2. Sharpen the recession theorem's boundary role — every fixed w is
   eventually tail-quiet, so quantify the transient the ledger must
   price on the anchor family.

## Research

Approaches and exploratory work concerning L194 are collected in
[[research/wall/wallb/d1/ra1_admission_bar_l194/_index|its research collection]].
