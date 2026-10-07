---
name: research/spine_potential/g1_tower_kill_l527/routes/backward_toll_window
desc: |
  The backward toll: the hit recurrence composed backward and reduced
  mod powers of three gives a seed-free congruence H_i ≡ ε_i (mod 3^D)
  keyed to the PAST depths — escape (b) of the fixed-look-ahead
  ceiling wall. The growing-window keying debt is resolved: depth-keyed
  window laws are schedule-refuted (four witnesses), and the re-keyings
  (depth-mass, deficit-self-keyed) make the pinch a candidate theorem
  on divergent orbits, concentrating the open input on the digit
  lane. Lead language.
tags: []
sources: []
status: open
created: 2026-08-01T02:05:00Z
updated: 2026-10-07T21:17:57Z
---

# research/spine_potential/g1_tower_kill_l527/routes/backward_toll_window

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/backward_toll_window/evidence/_index|evidence/]]: Exact-integer leg for the backward-toll lead: the seed-free backward
congruence verified on 58,008 raw-orbit windows (zero failures,
56,523 exact-face hits), pinch-margin tables on the rebuilt tower
prefix gated against the published anchor deficits, coverage scans
on the rent schedule and the (9/8, 1/10) frontier, and per-block
kill-condition measurements; stdlib only, exit 0 = green.

***

**Status: open. Tier 0 — an author-recorded exploratory lead, not a
claim of record. Consumes at live tiers:
[[theory/g1_tower/L604_toll_transfer_seed_lift/_index|L604]] (tier 0,
candidate proof — the hit recurrence and cylinder transfer; the
instrument BW-1 to BW-4 is composition of its algebra, no new analytic
input) and the toll-corrected deficit criterion's bracket on
[[research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census/_index|tracking_dictionary_excess_census]].
Map placement: designed-word/enemy-word territory (TIF* currency via
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]], tier 0 proved);
the clearance-rate map's rate-law gap (g1) demands realized orbits and
does not move on this entry alone. The keying resolution below further
consumes L577(D) (tier 1), L579(vi) (tier 1), L29(i) (tier 1) and
L683 (tier 0), and reads L305(b) (tier 0) and L591 (tier 0) for its
floors and caps.**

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
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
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
  the class. Full look-back is circular ((KC)-consistency at every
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
  alike. Successor wall to draw: no
  fixed-look-back window instrument, any prime, any orientation,
  reaches schedules with `δ̂_i / max(d_{i−1}, d_{i+1}) → ∞`. Boundary
  data extending the clause (see the keying resolution below): the
  plateau and padding families defeat every window law keyed to anchor
  count or elapsed time through any function of current-anchor data —
  clock dilution and slow growth are independent resisters beside the
  `R → 1` edge; only history-mass or deficit self-keying survives them.

## The growing-window extension (BW′), stated exactly

Growing look-back `m(i) = ⌈c·d_i⌉ ∧ i` — the flag the first filing left
unquantified — is now stated exactly (lead language, tier 0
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
  (the recorded full-look-back circularity — the margin identity
  degenerates and (KC)-consistency at every scale is the conclusion);
  the kill's quantifier shape is [pinch margin `→ ∞` eventually-always]
  ∧ [(KC) fails i.o.] — any all-`i` restatement is circular at every `c`.
- **Cost and the orbit-side debt.** Look-back stays budget-free (fixed
  letters; no horizon-clause invocation); window existence costs the
  onset `i₀(c, d₀) = ⌈c·d₀/(1−c)⌉ + O(1)`. Designed-word side needs no
  new legality argument. The ORBIT side's debt was first stated as "a
  floor on the trailing-window depth sum along H1 horns in the TENDING
  form" — that statement is REFUTED at the schedule level and re-keyed;
  see the resolution section below. Any merely-unbounded-depth
  substitute still overlaps H2.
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

## The keying debt, resolved: re-key the window, never floor the sums

Lead language, tier 0. Notation: `Φ(i) = Σ_{j<i} d_j` (the depth-mass
clock), `G(i) = Σ_{j<i} g_j`, `α = log₂3`; anchors, depths `d`, mantissas
(banks) `m`, gaps `g` in L577's coordinates (tier 1), the hop identity (U)
`m_{i+1}·2^{d_{i+1}+g_i} = 3^{d_i}m_i + (2^{g_i}−1)` as carried on
L577(D).

**The debt as first stated is FALSE at the schedule level, at every
`c ∈ (0,1]`, in both eventually-always and i.o. forms.** Four independent
`g ≡ 1` witness families, each satisfying the structural anchor-hop laws
with H1 in the TENDING form (pd criteria positional per L577(A)/(B)/(E),
clearances → ∞) and DIV*:

1. **The κ-repeated staircase** (each depth level held κ anchors): all
   anchors pd; for `κ ≥ 5` the `⌈c·d_i⌉` margin is eventually negative at
   EVERY `c ∈ (0,1]` at once — the deciding comparison at `c = 1` is
   `25 < 16α`, the single integer certificate `3^16 > 2^25` (the same
   certificate behind the `c = 1/5` failure above); the threshold is
   sharp (`κ = 4` survives at `c = 1`: `3^9 < 2^16`).
2. **The stuffed stride** (deep anchors with pd-legal depth-1 interior
   stuffing, designed clearance `Q_n = 3d_{n+1} − 2 − 4β_n → ∞`): window
   sums exactly `|W|` — LINEAR — at `c = 21/100` and `c = 1/4`, the exact
   rationals the staircase coverage law puts on the firing side.
3. **The plateau family** (constant-depth plateaus of free length): kills
   every window law keyed to ANY function of current-anchor data, for
   every realizer down to bank 1 — banks grow linearly in AGE at fixed
   depth (`3^d > 2^{d+1}` per hop), and H1 pins depths, never
   age-at-depth. The θ-shape coverage law was implicitly consuming the
   shape's age-depth coupling, not H1.
4. **The pd-saturated padding word** (spikes `D_k = D_0 + k` with depth-1
   padding saturating the pd-recency cap `4s_k = 3D_{k+1} − Q_k − 2`,
   clearances → ∞ arbitrarily slowly): kills anchor-count AND time-keyed
   windows at every fraction — the CLOCK-DILUTION ghost. Every future
   window-law candidate must name what it consumes that both the
   constant-stride ghost and this word lack.

**The wrong-currency ruling.** Pure window depth-sum floors — any window
law, any quantifier — key nothing: the κ-family satisfies healthy
quadratic depth-sum floors while its pinch fails, because the coverage
consumption is the MARGIN, in which the bank is irreducible (over the
structural laws the bank scale is a free parameter). The exact identity,
one line per hop from (U) summed (L579(vi)'s telescope, tier 1):

    margin(i, s) := α·(Φ(i) − Φ(s)) − log₂ m_i
                  = Φ(i) − α·Φ(s) + G(i) + d_i − d_0 − log₂ m_0 − Σ_{j<i} ε_j,

`ε_j = log₂(1 + (2^{g_j}−1)/(3^{d_j}m_j)) > 0`, with `Σ_{j<i} ε_j <
log₂(i+1)` on distinct-value orbits (L29(i), tier 1: divergent orbits
qualify) and `Σ_j ε_j = C_orbit < ∞` on divergent orbits (L683 through
L579(vi), ineffective constant). The pinch at window `(s, i]` fires
exactly when the margin is positive; the whole coverage-law table above
is this identity evaluated on shapes. Equivalent bank-side form: `margin
= K_W − log₂ m_s − Σ_W ε_j` — the pinch reads more low 2-adic digits of
the start bank than the start bank has. Hence the exact equivalence
(EQUIV): BW′ fires i.o. at pd anchors for some window law ⟺ i.o. pd
anchors admit starts `s(i) < i` with `K_{[s(i),i)} − log₂ m_{s(i)} → ∞`
— quantitative low-bank recurrence, the break_ledger_rate door's bank
column in window coordinates.

**The repair — two lawful re-keyings.**

**(a) The depth-mass window (the SPEC; candidate one-line theorem).**
Key the window to the mass clock: `s*(i) = max{s ≤ i : α·Φ(s) ≤ Φ(i)}`
(exact integer test `3^{Φ(s)} ≤ 2^{Φ(i)}`), `D* = Φ(i) − Φ(s*)`. Then on
every DIVERGENT positive T-orbit, past an effective onset of about the
seed mantissa's bit length in anchors:

    margin(i, s*(i)) ≥ G(i) + d_i − d_0 − log₂ m_0 − log₂(i+1)
                     ≥ i + d_i − d_0 − log₂ m_0 − log₂(i+1) → ∞,

by the identity with `α·Φ(s*) ≤ Φ(i)` and `G(i) ≥ i` — so the orbit is
EVENTUALLY ALWAYS on the exact face (`m_i = ε_i^{(W*)}`, seed-free,
window-computable), with margin growing linearly in the anchor index,
and THEOREM U's autonomy makes each next block the unique
(U)-continuation of `(d_i, ε_i^{(W*)})` — a density-1
forced-continuation law. Hypothesis honesty, loud: the SPEC consumes
DIVERGENCE ONLY — not H1, not merely-unbounded depths; it is a bridge
identity in the H1-free genre of L578(b)–(d) and L579 (hypothesis-free
or divergence-only), not a horn rate statement, and it bounds nothing about L527 by itself. Its consumption
set: L577(D), L579(vi), L29(i) (or L683's constant form); realizability
enters exactly through the distinct-values error control — which is why
no schedule witness contradicts it. The envelope check: the mass rule's
per-shape anchor-fraction shadow reproduces the ENTIRE coverage table —
`c*(θ) = 1 − α^{−(1−θ)/(2−θ)}` for every θ, including the staircase
value `1 − α^{−1/2}` and the bounded-window geometric limit `m*(R, β)` —
as one invariant: consume all but the `1/α` fraction of depth mass. The
`⌈c·d_i⌉` law was a staircase-shaped approximation of that rule.

**(b) The deficit-self-keyed window (BW″).** Key the window to the
word's own deficit: `m(i) = min{m ≤ i−1 : ⌊D^{(m)}·α⌋ ≥ δ_i + ω_i}`,
`ω_i → ∞` slow. Properness — `m(i)` exists with the margin `≥ ω_i` by
construction for all large `i` on EVERY parity word with infinitely
many runs, no DIV*, no H1 — is a half-page positional lemma (the
full-history margin `⌊O_i·α⌋ − δ_i = t_i + d_i − log₂(1 + S_{t_i}) +
O(1) → ∞`, split-sum bound on `S`). Universal coverage, ghosts
included; the coverage question is closed invariantly and the
instrument's entire open input consolidates onto the digit demand.

**What remains open (the concentration).** Both re-keyings leave ONE open
input each, on the digit lane at the PINNED window law (the nested-tower
caveat above binds: any digit statement names its window law): (KC^{W})
fails i.o. on every DIV* ∧ H1 word — weakest sufficient sub-demand,
`ε_i^{(W)}` even i.o. The residual in its cleanest form (statement-level
TIF* via L601, no L600–L603 card standing consumed; the cylinder identity
re-derives in two lines):

    L527  ⟺  every parity word with DIV* and H1 disagrees INFINITELY OFTEN
             with the T-orbit of its own window integer
             y_i = 2^{d_i}·ε_i^{(W*)} − 1.

This is the integrality address relocated from the 2-adic tail limit
`ν(w)` to a window-computable integer stream with a per-anchor
one-equation refutation handle. An address change, not a reduction — the
tautology audit stands: the mass window is genuinely partial look-back
(withheld mass fraction `1/α`, growing absolutely without bound), but the
equivalence is an equivalence; the value added is concentration and the
forced-continuation handle. All recorded (KC)-failure measurements (w*,
rent schedule, frontier) were fixed-`m`; the mass-window `ε^{(W*)}`
stream is a different object and must be re-measured before any
digit-lane pose.

**The true positional floors (all that schedule ground yields; for the
record, so nobody re-hunts).** The pd-recency cap `b − a ≤ (3/2)v(x_b) +
1` between consecutive pd times (L305(b)'s identity leg, tier 0, census
legs untouched) gives: for `c ≥ 3/4` the window contains the previous pd
time's block anchor, whose depth → ∞ along the TENDING horn with NO rate
(L577(E)/(F) + L578(a)); for `c < 3/4` the cap is saturable and the sharp
floor is the trivial `D_W ≥ |W|`. Both are ghost-admitting floors, never
kills. The stride identity between consecutive pd anchors `p < p'` —
`2·Σ_{j=p}^{p'−1}(d_j + g_j) = 3d_{p'} + 2d_p − Q_p`, exact whenever
`Q_p > 0` — makes the pd-anchor stream `(d_n, Q_n)` (with `Q_n ≤ 5d_n`)
the only free schedule data: a normal form reducing any future orbit-side
quantifier space, and the exact mechanism of the L305-as-second-bound
wall at window scale (the summed ledger identity telescopes to the score
record; its only window-scale content is the record structure every
instrument already consumes). Summed i.o./limsup/unbounded window-sum
forms are implied by merely-unbounded pd depths — H2-overlapping, never
to be filed as horn progress.

**Direction audit of the certified caps (L591 read as printed, squared
`log B` caveat carried).** The Bugeaud–Laurent face at `(2, 3, −1/m)`
caps the `g ≡ 1` demand: `d_{j+1} + 1 ≤ K̃·ln H_m·Λ² (K̃ = 228.45…)` on
the independent face, `v ≤ 2` on power-of-3 banks — so deep demands
CERTIFY source-bank height (depth cannot supply itself), and summed over
bounded-bank windows, depth mass ≤ polylog × gap mass. Both point the
WRONG WAY for coverage: the horn self-finances its toll. The certified
chain supplies toll-side fences, never the supply floor — recorded so the
lane is not re-walked.

**Transplant closure.** The fluctuation-theory shelf (Sparre
Andersen/Spitzer/Wiener–Hopf ladders, Takács/Kella–Whitt busy-period and
workload integrals, size-biased inspection, records of random walks,
Kesten–Spitzer scenery sums) cannot supply the keying: each consumes a
distributional regularity (exchangeability, stationarity, i.i.d.) whose
removal leaves exactly the linear floors above, and the padding word is
the constructive witness that nothing superlinear survives. One
nonstochastic survivor: Spitzer's cyclic lemma (a counting statement on
rotations of a fixed word, probability-free) — a lawful uniformizer for
family counting on the TIF* lane, never an orbit-side rate law.

**Sign-site and ghost audit of the resolution.** The margin identity
itself is sign-blind (delete the `+1` and the telescope survives with
`ε_j = 0`) — flagged plainly; the sign spend stays at the exclusion
layer, where this page already placed it: the carries `e_j = 2^{g_j} − 1
> 0` make `E > 0` with `v₃(E) = 0` on `g ≡ 1` ground, and deleting the
`+1` forces `E = 0`, `3^D | m_i` — the exact face empties and the
instrument dies structurally (the mandatory firing control in any minted
form). The SPEC is ghost-admitting AS A BRIDGE, necessarily and
harmlessly (true of all divergent orbits, hence of anything mimicking
one); the kill content is entirely in the digit lane, whose consumption —
the `ε^{(W)}` stream's joint 2-adic/3-adic arithmetic and carry
positivity — is exactly what both ghosts lack.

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

[evidence/keying_witness_probe.py](evidence/keying_witness_probe.py) —
exact integers, four legs: the real-orbit leg (odd seeds 3..2001: the
composed window identity, backward digit-pinning, value floor, and the
margin equivalence — 11,945 checks expected, zero failures; carry-sign
mutation fires); the plateau-word leg (least prefix-realizers by exact
2-adic lifting, orbit replay gates, margins failing at every tested `c`
down to bank 1 while the adaptive full-plateau window fires at bank 1);
the spike-word leg (drained words: the elementary bank-floor kill); and
the demand micro-facts. Run: `python3 keying_witness_probe.py`.

[evidence/padding_word_check.py](evidence/padding_word_check.py) — the
clock-dilution witness, exact integers, 16 checks, exit 0 = green: pd
anchors = spikes exactly, clearances → ∞ as designed, H1-tending +
DIV* legs, window sums linear with pinch margins falling at every
tested fraction, and a realized 451-bit-seed prefix leg (the pinch's
large branch inhabited). Run: `python3 padding_word_check.py`.

[evidence/mass_window_check.py](evidence/mass_window_check.py) — the
depth-mass keying law on real orbits (seeds 27, 703, 26623, 2^20−1, 9,
2^60−1): THEOREM U per hop, the exact mass-window test
`3^{Φ(s)} ≤ 2^{Φ(i)}`, the exact face holding from an onset tracking
the seed bit length onward, the seed-free residue `ε = E·2^{−K} mod
3^{D*}` equal to `m_i` as integers on every exact-face window, carry
positivity, and both κ-threshold certificates (`3^16 > 2^25`,
`3^9 < 2^16`). Run: `python3 mass_window_check.py`; expect ALL PASS.
