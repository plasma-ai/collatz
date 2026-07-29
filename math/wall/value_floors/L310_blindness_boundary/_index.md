---
name: wall/value_floors/L310_blindness_boundary
desc: |
  L310 (blindness boundary): for the shortcut map T with coast
  anchors (D3 = 0), the reader classes blind to quiet-cone
  re-certification are named exactly (windowed and column
  readers); the hunt space is the complement, anchor-stream
  readers. CONE-DATA COLLAPSE: coast cones are congruent
  translates with tightening exactly twice the lag, so coast-cone
  geometry IS the lag sequence. WINDOW LOCALIZATION: under cap M
  the coast test is w(M) = ceil(3M/2) - 1 windowed, minimally.
  Proved; map: T.
tags: []
sources: []
id: L310
statement: |
  Work with the shortcut map T(x) = (3x+1)/2 for x odd, x/2 for x
  even, on positive integers (collatz_t of the shared tools
  package). Write v(x) = v_2(x + 1) (the depth), D3(x) =
  max_{k >= 0} (3 v(T^k x) - 2k) (finite on convergent orbits and
  on orbits with cofinal even times), and call an orbit index s a
  COAST time if D3(x_s) = 0 -- equivalently x_s is even and the
  future depth profile obeys the cone 3 v(x_{s+k}) <= 2k for all
  k >= 0. A READER is a functional assigned to orbit or
  certificate data at coast anchors, intended to move when a
  hypothetical divergent orbit with cofinal coasts re-certifies
  its quiet cone. Then:
  (i) CLASSES NAMED EXACTLY. Class W_w (windowed, width w): the
  value at anchor s factors through the parity word and depth
  profile of the bounded window [s, s + w]. Class C (columned):
  the value factors through per-point classification data of
  single points -- functions of the INTO-1 chain class (r, E) of
  the odd part. Complement class A (the hunt space): anchor-stream
  readers of unbounded horizon -- functionals of the coast-anchor
  sequence s_0 < s_1 < ... and per-segment data whose stage-J
  value depends on all J anchors, admitting no bounded-window and
  no per-point-column factorization.
  (ii) CONE-DATA COLLAPSE. At coast anchors the re-issued cones
  are congruent translates: for coast anchors s_i < s_j at lag
  g = s_j - s_i, the s_j-cone tightens the s_i-cone's shadow by
  exactly 2g at every future offset (the cross-anchor quantum is
  Q = 2g - 3(v(x_{s_j}) - v(x_{s_i})) = 2g, both depths being
  zero). Consequently the coast-cone family, as a geometric and
  order-theoretic object, is the anchor-position sequence and
  nothing more: every reader of coast-cone geometry factors
  through the lag sequence (l_j) = (s_j - s_{j-1}). By contrast,
  across general pd anchors (indices with D3 = 3v) the quantum
  carries depth data; the coast subfamily provably cannot.
  (iii) WINDOW LOCALIZATION. Fix M >= 1 and suppose
  v(x_{s+k}) <= M for all k >= 0. Then with
  w(M) = ceil(3M/2) - 1, D3(x_s) = 0 if and only if
  3 v(x_{s+k}) <= 2k for all k <= w(M) -- a bounded-window event
  -- and w(M) is minimal: the capped depth word with v_k = 0 for
  k < w(M) and v_{w(M)} = M is quiet on the (w(M)-1)-window yet
  not coast. At M = 2 the coast test is a two-step window check,
  and the localization is value-exact: on depth profiles capped
  at 2, D3(t) = max(3 v_t, 3 v_{t+1} - 2, 3 v_{t+2} - 4).
  (iv) THE BOUNDARY. Class W_w readers see re-certification
  events (each single re-issue is a cheap w(M)-window event under
  the cap) but cannot aggregate them: what no bounded-horizon
  functional reads is (a) the cap M itself -- a tail hypothesis
  no window certifies -- and (b) the cumulative cross-anchor
  count, spacing, and accumulation of re-issues across unboundedly
  many anchors. Class C readers are structurally blind at coast
  anchors: a halving run shares one odd part, so every per-point
  column functional is constant across it (proved on the proof
  page); and the committed quantitative column verdicts -- that
  the concrete INTO-1 column tables price exactly zero of the
  climb debt -- are consumed as cited, their independent pricing
  being the open door on this page. The hunt space is A, and by
  (ii) its coast-cone sector reduces exactly to lag-sequence
  functionals and segment-interior refinements.
status: proved
tier: 0
depends_on: []
created: 2026-07-23T23:20:00Z
updated: 2026-07-29T03:33:00Z
---

# wall/value_floors/L310_blindness_boundary

[[wall/value_floors/_index|..]]

[[wall/value_floors/L310_blindness_boundary/_proof|_proof]]: Proof of L310
(blindness boundary): the depth-decrement lemma, the cone-data collapse (coast
cones congruent, quantum exactly twice the lag), window localization with the
minimal window w(M) = ceil(3M/2) - 1 and its value-exact cap-2 form, the
structural constancy of column reads along halving runs, and the assembly of the
boundary with the cited kills.

[[wall/value_floors/L310_blindness_boundary/doors/_index|doors/]]: Doors of
L310: the open pricing of the two consumed column-blindness verdicts scoping
the class-C kill, and the walled residual-hunt record above the boundary (the
gate sequence ran to completion -- L311, L312, L471 -- and everything above the
lag multiset collapsed, the surviving value question routed to L312's integral
upper wall).

[[wall/value_floors/L310_blindness_boundary/evidence/_index|evidence/]]: Machine
evidence for L310: coast anchors and the cone-data collapse in vivo on a
documented convergent battery, the window-localization formula exact and
exhaustive (66,297 capped depth words), the value-exact cap-2 evaluator on all
1,705 run-capped length-12 words, and the structural constancy of columns along
halving runs. Quick ~0.5 s, full ~1 s; exit 0 = green.

***

**Significance.** The boundary row of the reader hunt: which
functionals provably cannot see a divergent orbit re-certify its
quiet cone, and where a functional that could must live. The two
kills are of different kinds -- windowed readers fail on
aggregation (an unbounded-horizon obstruction), column readers fail
on constancy (halving runs share one odd part) -- and the collapse
lemma shows the surviving space is thinner than it looks: coast
cones carry no geometry beyond their anchor positions, so the whole
coast-cone sector of the hunt space is the lag sequence. Everything
downstream of this page
([[wall/value_floors/L311_cone_nesting_death/_index|L311]],
[[wall/value_floors/L312_mean_lag_floor/_index|L312]],
[[wall/value_floors/L471_segment_exchange_ledger_collapse/_index|L471]])
is an evaluation of candidate lag-sequence readers against this
boundary, and the evaluation closes it: L471's ledger collapse
sharpens the boundary to an exact forced inventory -- the
committed system forces the anchor count and R_J's growth, and
provably nothing else about the anchor stream.

**Conventions.** The map is the shortcut T; the depth is
v(x) = v_2(x + 1), so an odd x heads a run of exactly v(x)
consecutive odd iterates (Lemma V of [_proof.md](_proof.md)), and
D3 reads the future depth profile against the cone 3v <= 2k. A pd
time is an index attaining its own sup (D3 = 3v); coasts are the
pd times of depth zero, and consecutive coasts bound a SEGMENT.
"Re-certification" of the quiet cone at a coast s means the event
D3(x_s) = 0 itself: the orbit re-issues the promise that its
future depths stay under the cone anchored at s. The divergence
regime the readers target is the flat-return residual: divergent,
with cofinal coasts, under an eventual depth cap -- each
hypothesis a tail property no committed wall certifies. Chain
class data (r, E) of the odd part is as on
[[wall/value_floors/L316_entry_germ_margin_law/_index|L316]].

**Scope.** The claim classifies readers and proves two structure lemmas; it does
not exhibit a seeing functional, and class A is the residual space, not a
candidate. The window-localization minimality witness is a certificate-level
depth word; its integral realizability is not claimed and not needed. The
class-C kill has two legs of different strength: the structural constancy leg is
proved here, while the quantitative leg -- the committed column tables buy
exactly zero climb debt, sign-blind -- is a pair of consumed verdicts (stated in
full on the
[[wall/value_floors/L310_blindness_boundary/doors/column_verdict_pricing/_index|column_verdict_pricing]]
door) whose independent pricing is untried, not failed: the claim is scoped
modulo those two citations, and the door records the exact discharge condition.
The committed walls cited in the windowed kill are the flat-return wall
statement and corridor strata ([[wall/wallb/d1/L294_coast_pin/_index|L294]],
[[wall/wallb/d1/L295_flat_return_ledger/_index|L295]],
[[wall/wallb/d1/L296_recert_quantum/_index|L296]]), consumed as cited.

**Area frame.** [[wall/_index|The wall chapter's discipline that a
revived attempt must name what it consumes is run here over the
reader hunt itself: the boundary theorem names exactly which
functional classes are dead against quiet-cone re-certification
(windowed by aggregation, columned by constancy) and thins the
surviving hunt space to the lag sequence — the classification the
family's graded kills and its one surviving floor are measured
against]].

**Standing.** Proved (see [_proof.md](_proof.md)): the collapse and
localization lemmas are self-contained two-line arithmetic from
the coast definition, the class-C structural constancy is
immediate from Lemma V, and the boundary reading assembles them
with the cited kills. Machine evidence green in quick and full
modes: the collapse is verified at every realized coast pair of a
documented convergent battery (cones congruent, quantum exactly
twice the lag) with the discriminating contrast realized at
general pd pairs; the localization formula is exact for
M = 1..12, exhaustively both-boolean over all 66,297 capped depth
words at M <= 3, value-exact at M = 2, and holds in vivo at every
41-fenced battery point; the structural constancy of columns
across halving runs is checked on every realized run.

## Roadmap

- [x] Proved: the classes named exactly, the cone-data collapse,
  window localization with the minimal window
  w(M) = ceil(3M/2) - 1, and the boundary assembly, on
  [_proof.md](_proof.md); tier 0, author-recorded.
- [x] Machine evidence green in quick and full modes (the collapse
  in vivo, localization exhaustive over all 66,297 capped depth
  words, column constancy on every realized run).
- [x] The residual hunt above the boundary is closed -- the gate sequence ran to
  completion (L311, L312, L471) and the
  [[wall/value_floors/L310_blindness_boundary/doors/aggregation_residual/_index|aggregation_residual]]
  door is walled.
- [ ] Independent pricing of the two consumed column-blindness verdicts scoping
  the class-C kill:
  [[wall/value_floors/L310_blindness_boundary/doors/column_verdict_pricing/_index|column_verdict_pricing]].

**Next:**
1. Discharge the column_verdict_pricing opt-in: a fresh, independent
   re-derivation of the two consumed verdicts (column invisibility
   in the committed table shape; the small-r recession limit) --
   the door records the exact discharge and refutation conditions;
   the pricing is untried, not failed.
