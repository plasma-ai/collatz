---
name: spine_potential/L527_g1_tower_kill/routes/backward_toll_window
desc: |
  The backward toll: the hit recurrence composed backward and reduced
  modulo powers of three gives a seed-free congruence
  H_i ≡ ε_i (mod 3^D) whose modulus is keyed to the PAST depths —
  Θ(d_i) on the staircase geometry at fixed look-back — realizing
  escape (b) of the fixed-look-ahead ceiling wall; the deficit bracket
  pins realizers to the exact face, where realizability forces a
  per-block valuation identity measured failing on every checked
  designed word. Lead language throughout.
tags: []
sources: []
status: open
created: 2026-08-01T02:05:00Z
updated: 2026-08-01T02:07:47Z
---

# spine_potential/L527_g1_tower_kill/routes/backward_toll_window

[[spine_potential/L527_g1_tower_kill/routes/_index|..]]

[[spine_potential/L527_g1_tower_kill/routes/backward_toll_window/evidence/_index|evidence/]]: Exact-integer leg for the backward-toll lead: the seed-free backward
congruence verified on 58,008 raw-orbit windows (zero failures,
56,523 exact-face hits), pinch-margin tables on the rebuilt tower
prefix gated against the published anchor deficits, coverage scans
on the rent schedule and the (9/8, 1/10) frontier, and per-block
kill-condition measurements; stdlib only, exit 0 = green.

***

**Status: open. Tier 0 — a graded scout lead (worth a node), not a
claim of record. Consumes at live tiers:
[[g1_tower/L604_toll_transfer_seed_lift/_index|L604]] (tier 0,
candidate proof — the hit recurrence and cylinder transfer; everything
here is composition of its algebra, no new analytic input) and the
toll-corrected deficit criterion's bracket on
[[spine_potential/L527_g1_tower_kill/routes/tracking_dictionary_excess_census/_index|tracking_dictionary_excess_census]].
Map placement: designed-word/enemy-word territory (TIF* currency via
[[g1_tower/L601_tape_infinitude_form/_index|L601]], tier 0 proved);
the clearance-rate map's rate-law gap (g1) demands realized orbits and
does not move on this entry alone.**

## The instrument (BW-1: the backward congruence)

Composing L604's hit recurrence `2^{A_j}H_{j+1} = 3^{d_j}H_j + e_j`
(`e_j = 2^{g_j} − 1`, `A_j = g_j + d_{j+1}`) across the `m` blocks
BEFORE run `i` gives `2^K H_i = 3^D H_{i−m} + E` with
`D = Σ_{j=i−m}^{i−1} d_j` and `E` an explicit word sum; reducing
modulo `3^D` kills the unknown `H_{i−m}`:

    H_i ≡ ε_i^{(m)} := [E·2^{−K}]  (mod 3^D)  — word-computable, seed-free.

This mirrors L604's forward window with the two roles exchanged: the
forward window prices the carry's 2-adic size against a modulus keyed
to the FUTURE depth; the backward window prices the carries' 3-adic
position against a modulus keyed to the PAST depths. On the tower
prefix `w*` — the standing enemy of every fixed look-AHEAD, because
its future re-enters at depth `O(log d_i)` — the past is the ascending
staircase, and `D^{(m)} ≈ (3/2)(1 − (3/5)^m)·d_i` is `Θ(d_i)` at every
fixed `m ≥ 1`: the same geometry that starves the forward window feeds
the backward one. This is escape (b) of the
[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index|break_ledger_rate]]
door's fixed-look-ahead ceiling wall, constructed: a congruence on
`H_i` whose modulus grows with `d_i`, indifferent to `g_i = 1`.

## The pinch (BW-2) and coverage (BW-3)

Since `H_i > 0` and `0 ≤ ε_i^{(m)} < 3^D`, either `H_i = ε_i^{(m)}`
exactly or `H_i ≥ 3^D`; in the latter case the deficit criterion's
bracket (under `δ̂_i ≥ 0`) gives
`log₂(M+1) ≥ ⌊D·α⌋ − δ_i − 2`. Wherever `⌊D^{(m)}α⌋ − δ_i → ∞`, every
fixed realizer is eventually pinned to the exact face — the hit
quotient at the anchor is a word-computable integer. Measured margins
on `w*`'s anchors (exact integers; the builder reproduces the
published nine-anchor deficit series): `m = 1` fails at deep anchors;
`m = 2` clears at every anchor with margin growing linearly
(+62 at depth 32 to +677 at depth 2048; asymptote
`α·(24/25) − 4/3 ≈ +0.19` per unit depth). Coverage on geometric
schedules `(R, β)`: the pinch fires at look-back
`m ≥ m*(R, β) = ⌈log_R(α/(R+β))⌉`, FINITE on every sub-critical shape
with `R > 1`; `m* = 0` exactly on the parametric wedge (consistent:
the forward toll already fires there); the rent schedule `(6/5, 3/10)`
fires at `m = 1`, and the `(9/8, 1/10)` frontier — provably beyond the
forward toll at any saturation (needed `j/d = 2.78` against the
structural maximum `R = 1.125`) — fires at `m = 3`.

## The kill condition (BW-4) and the open input

If the word continues `0^{g_i}1^{d_{i+1}}` after run `i` (runs
maximal), the recurrence forces
`v₂(3^{d_i}H_i + e_i) = g_i + d_{i+1}` EXACTLY. On the exact face this
is a word-only integer identity:

    (KC_i)   v₂(3^{d_i}·ε_i^{(m)} + 2^{g_i} − 1) = g_i + d_{i+1}.

Contrapositive kill: if (KC) fails at infinitely many runs of a word
on which the backward pinch clears, no nonnegative integer realizes
the word. Measured: (KC) fails at EVERY checked block of `w*`, the
rent schedule, and the frontier (demanded valuations 23–385 against
observed values ≤ 7; parity alone kills at the fair-coin rate), while
holding automatically on all 56,523 exact-face raw-orbit windows —
the instrument separates realized from designed data at every scale
measured. The one open input, claim-sized: prove `ε_i^{(m)}` avoids
the single demanded `(g_i + d_{i+1} + 1)`-bit pattern infinitely
often — 2-adic digit-correlation class (the door's named proven
path) at its MINIMAL quantum: the weakest sufficient sub-demand is
`ε_i` EVEN infinitely often (one bit per anchor; heuristic probability
of the adverse event summable, `≈ d_i^{−7.2}` on `w*`). This replaces
the forward saturation demand's `Θ(d)`-bit quantum on staircase
ground.

## Sign-site

Every monomial of `E` carries one carry `e_j = 2^{g_j} − 1` — the
even-step carry the map's `+1` creates. Delete the `+1` and `E = 0`,
degenerating the congruence to `3^D | H_i` (absurd): the deletion
mutation fires structurally. On `w*` all `e_j = 1` — 2-adically the
minimal toll, which is why the forward instrument starves — but
3-adically a unit like any other: the backward window consumes the
`+1`'s additive PRESENCE, not its size. (KC) additionally carries the
current-gap carry `e_i` at L604's own site.

## Honest scope (audits run, walls kept)

- **Tautology audit.** The congruence alone is satisfied by every
  realizer (cylinder-coordinate identity; the pre-kill box applies);
  the exclusion content rides the size dichotomy and the
  cross-segment mismatch — the class is computed from the BACKWARD
  segment while (KC) reads the FORWARD letter, data not determined by
  the class. Full look-back is the re-buy ((KC)-consistency at every
  scale is equivalent to the conclusion); the look-back here is fixed
  or anchor-keyed, never unbounded.
- **Anchor-keyed form.** The window may be taken from the previous pd
  anchor (L577, tier 1): along the H1 horn the previous pd depth
  TENDS to infinity, keying the modulus to the horn's own quantity;
  filler padding before an anchor is capped by pd-legality
  (`≤ 1.5·L` letters) and maximal filler drives the word
  super-critical, where THEOREM R2 kills it.
- **The residual.** The arithmetic-staircase edge `R → 1`
  (`d_{i+1} = d_i + 1`, `g ≡ 1` — L614's family) has quadratic
  accumulated deficit against linear fixed-look-back supply in BOTH
  orientations: it resists the forward ceiling and the backward pinch
  alike. Successor wall to draw (owner: the front): no
  fixed-look-back window instrument, any prime, any orientation,
  reaches schedules with `δ̂_i / max(d_{i−1}, d_{i+1}) → ∞`.

## The growing-window extension (BW′), priced

Growing look-back `m(i) = ⌈c·d_i⌉ ∧ i` — the flag the first filing left
unpriced — is now priced exactly (scout survey, lead language, tier 0
by inheritance from L604 and the deficit criterion's bracket):

- **Coverage law replacing `m*(R, β)`.** With shapes parametrized by
  `θ` (`d_{i+1} = d_i + ⌈d_i^θ⌉`, `g ≡ 1`; `θ → 1` the geometric
  boundary, `θ = 0` the staircase) and `c` the fraction of history
  consumed, the backward pinch fires iff the withheld-history factor
  beats `1/α` (`α = log₂3`): `(1−c)^{(2−θ)/(1−θ)} < 1/α`. Thresholds:
  `c*(geom) = 0` (any positive fraction; the `m → ∞` limit recovers
  `m*(R, β)` exactly), `c*(θ) = 1 − α^{−(1−θ)/(2−θ)}`,
  `c*(staircase) = 1 − α^{−1/2} = 0.2056891329…`.
- **The staircase constant fight, exact.** Deficit constant `(α−1)/2`
  per `d_i²` (derived from the criterion's definitions and the exact
  `O_i` identity — pinned nowhere else in the corpus); supply constant
  `c(1 − c/2)` per `d_i²`; pinch margin
  `((1 − α(1−c)²)/2)·d_i² + O(d_i)`. Any rational `c` is decided by one
  integer power comparison: `c = 1/5` FAILS (`3^{16} > 2^{25}`; margin
  `−0.0071880·d²`, measured sign flip at `d ≈ 334`) — the original
  flag's `0.2` figure is below threshold — while `c = 21/100` and
  `c = 1/4` fire (`3^{6241} < 2^{10000}`; `3^9 < 2^{16}`).
- **What survives unchanged.** The congruence family is a consistent
  nested tower (`ε_i^{(m)}` determines `ε_i^{(m′)}` mod `3^{D′}`,
  `m′ < m`); (KC) never touches the window parameter; the minimal open
  quantum stays one bit per anchor — but the growing-`m` parity bit is
  NOT the fixed-`m` parity bit (nested refinement moves the least
  representative by multiples of `3^{D′}` of free parity), so any
  digit-lane pose must be parametrized by the window law. Sign-site at
  growing `m`: the carry valuations `σ_k + v₃(e_{i−k})` are strictly
  separated on `g ≡ 1` ground (every `e_j = 1`, a 3-adic unit), so
  `v₃(E) = 0` at every window size — no cancellation; on general words
  the `a = b` collision face returns exactly as the census dictionary
  records it.
- **Tautology line.** Alive on all of `c ∈ (c*, 1)`; dead at `c = 1`
  (the recorded full-look-back re-buy — the margin identity
  degenerates and (KC)-consistency at every scale is the conclusion);
  the kill's quantifier shape is [pinch margin `→ ∞` eventually-always]
  ∧ [(KC) fails i.o.] — any all-`i` restatement re-buys at every `c`.
- **Cost and the one new debt.** Look-back stays budget-free (fixed
  letters; no horizon-clause invocation); window existence costs the
  onset `i₀(c, d₀) = ⌈c·d₀/(1−c)⌉ + O(1)`. Designed-word side needs no
  new legality argument. ORBIT side does, and it is absent (priced
  open): a floor on the trailing-window depth sum along H1 horns in the
  TENDING form — L577 floors pd depths, not window sums; any
  merely-unbounded-depth substitute overlaps H2. Until that keying
  lemma exists, BW′ is a designed-word/TIF*-lane instrument on exactly
  the residual family both fixed-window orientations provably cannot
  reach; it supplies the front's successor-wall boundary data and does
  not move the rate-law gap (g1 demands realized orbits).
- **Closed lanes recorded with mechanisms** (so nobody re-walks):
  the pd/record structure transcribes to avoidance-only data —
  one-sided valuation ceilings of total 2-adic mass < 1, so no rent
  floor exists in record data and the constant-itinerary ghost is
  admitted; the lift-dichotomy sieve on `w*` yields exactly one bit
  per block (with one free pointwise corollary: no realizer orbit
  occupies a pure-tower value `2^d − 1` at an interior run start of
  an all-gaps-1 stretch); escape (a)'s horizon accounting CLOSES
  (required/budget ≈ 0.082) but its deliverable is family counting
  whose deficit term is the scheduled singleton — a lawful
  uniformizer, structurally never the kill, leaving (b) as the only
  self-sufficient escape of the ceiling wall.

## Evidence

[evidence/backward_toll_probe.py](evidence/backward_toll_probe.py) —
exact integers, four legs: the raw-orbit identity leg (every interior
maximal run of every odd seed 3..401, 220-step prefixes, look-backs
`m = 1..3`: 58,008 congruence checks, zero failures; 56,523
exact-face hits); the `w*` leg (builder gated against the published
nine-anchor deficit series, pinch margins by `m`, per-block (KC)
checks); the rent-schedule and `(9/8, 1/10)` frontier scans (coverage
`m*` matches the law; (KC) failing per block). Run:
`python3 backward_toll_probe.py`; expect zero congruence failures and
exit 0.
