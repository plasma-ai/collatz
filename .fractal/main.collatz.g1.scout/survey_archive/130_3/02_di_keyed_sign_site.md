# Survey 02 — the d_i-keyed sign-site (escape (b) of the fixed-look-ahead ceiling wall)

Deep survey agent 2/4 (G1 scout fan-out). Angle: invent the ceiling wall's escape (b) —
a congruence on `H_i` whose modulus grows with `d_i` rather than `d_{i+1}`. Everything
below is a LEAD (tier-0 law; no rung above lead language is asserted anywhere). All
corpus citations are PRIMARY-READ from live disk at
`/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.scout` (the L604 card, the L605
card, the `break_ledger_rate` door page including the fixed-look-ahead ceiling record and
the saturation-demand record, the `tracking_dictionary_excess_census` route with the
toll-corrected deficit criterion, the `deficit_correlation_closure` horizon section, the
`digit_forcing_alignment_bridge` lead, `wiki/approach_vetting.md`, and the `w*` builder in
`.../doors/break_ledger_rate/evidence/multiblock_toll_probe.py`). No web retrieval was
needed; every external support is my own executed exact-integer computation
(`/tmp/backward_toll_probe.py`, transcript quoted inline below — COMPUTATIONAL EVIDENCE,
mine, this session, re-runnable).

Executive verdict up front: **lane (i) produced the instrument.** Reading the hit
recurrence backward and reducing modulo powers of THREE gives a congruence on `H_i` with
modulus `3^{D}`, `D = Σ` (previous run depths) — on `w*`'s staircase `D ≈ 0.96·d_i` at
fixed look-back `m = 2`, i.e. genuinely `d_i`-keyed — and the archimedean pinch against
the deficit CLEARS on `w*` at `m = 2` with linearly growing margin (probe-verified at
every anchor through depth 2048). The instrument's open input is a consistency/digit
demand exponentially THINNER than the forward saturation demand (one avoided
`O(log d_i)`-bit pattern per anchor instead of a `Θ(d)`-bit saturation), and the measured
data shows the kill condition firing at every checked block of `w*`, `w_R`, and the
`(9/8, 1/10)` frontier — the last being a schedule the forward criterion provably cannot
reach at ANY saturation. Lane (iv) returns a clean structured NO on escape (a): the
accounting closes (required/budget ≈ 0.082), but the deliverable is family-counting and
the census fence leaves THE SCHEDULED SINGLETON — escape (a) cannot finish alone, so (b)
is the only self-sufficient escape, and lane (i) realizes it.

Notation throughout (L604's, read live): blocks `1^{d_j} 0^{g_j} 1^{d_{j+1}}`; hit
recurrence `2^{A_j} H_{j+1} = 3^{d_j} H_j + e_j` with `e_j = 2^{g_j} − 1`,
`A_j = g_j + d_{j+1}`; `α = log₂3`; at a run start `t_i` with exact depth `d_i`:
`2^{t_i+d_i} H_i = 3^{O_i} M + C_{t_i} + 2^{t_i}`, `Λ_i = 3^{O_i} + C_{t_i}`,
`δ_i = ⌊log₂Λ_i⌋ − t_i − d_i`, `δ̂_i = ⌊O_i·α⌋ − t_i − d_i`.

---

## FINDING 1 (lane i, the instrument): the backward toll — a 3-adic congruence on H_i with d_i-keyed modulus

**Statement (BW-1, exact algebra; lemma-shaped lead, mintable as candidate).** Let `M ≥ 1`
realize a parity prefix whose runs `j = i−m, …, i` are maximal (each `1^{d_j}` followed by
`0^{g_j}`, so every `H_j` is odd and every depth exact). Composing the hit recurrence
across blocks `j = i−m..i−1` (the same composition as the door's ceiling record, run the
other way):

    2^{K} H_i = 3^{D} H_{i−m} + E ,
    K = Σ_{j=i−m}^{i−1} A_j ,   D = Σ_{j=i−m}^{i−1} d_j ,
    E = Σ_{j=i−m}^{i−1} 3^{(Σ_{j<l<i} d_l)} · 2^{(Σ_{i−m≤l<j} A_l)} · e_j .

Reducing modulo `3^D` (the coefficient of the unknown `H_{i−m}` dies):

    H_i ≡ ε_i^{(m)} := [ E · 2^{−K} ]  (mod 3^{D})   — word-computable, seed-free.

This is the mirror of L604's forward window `H ≡ 3^{−d}(1−2^g) (mod 2^{g+d'})`: the
forward window prices the +1 carry's 2-ADIC SIZE against the modulus `2^{g+d'}` keyed to
the FUTURE depth; the backward window prices the carries' 3-ADIC POSITION against a
modulus keyed to the PAST depths. On `w*` the past of the anchor is the ascending
staircase (`d_{i−1} ≈ (3/5)d_i`, `d_{i−2} ≈ (9/25)d_i`, from THEOREM T's rule
`u ↦ (u−3)//5` — read from the door's own evidence builder), so at FIXED look-back:

    D^{(m)} ≈ (3/2)(1 − (3/5)^m)·d_i   — Θ(d_i) at every fixed m ≥ 1.

**The same geometry that starves the forward window feeds the backward one.** `w*`
defeats every fixed look-AHEAD because its future re-enters at depth
`d_next ≈ 5(i+2) = O(log d_i)`; its past, by the identical staircase fact, is a geometric
series summing to `1.5·d_i`. This is escape (b) verbatim: a congruence on `H_i` whose
modulus grows with `d_i` and does not care that `w*` pays `g_i = 1`.

**Sign-site (mandatory answer).** The modulus sees the +1 through `E`: every monomial of
`E` carries one `e_j = 2^{g_j} − 1` — the even-step carry the map's +1 creates (L604 step
(3)). Delete the +1 and `E = 0`, so the congruence degenerates to `3^D | 2^K H_i`, i.e.
`3^D | H_i` — absurd for the (broken) map `x ↦ 3x/2`, and the whole dichotomy below
collapses: the mutation fires structurally, the exact analogue of L604's
`drop_sign_site`. The decisive new point: on `w*` all `e_j = 1` — 2-adically the minimal
possible toll, which is WHY the forward instrument starves — but 3-adically `e_j = 1` is
a unit, as good as any carry. The backward window consumes the +1's additive PRESENCE,
not its size. (The forward-exactness demand in Finding 3 additionally carries
`e_i = 2^{g_i} − 1` at the current gap — the same site L604 names.)

**Machine verification (COMPUTATIONAL EVIDENCE, mine, this session).**
`/tmp/backward_toll_probe.py`: on every odd seed `3..401`, every interior maximal run of
a 220-step orbit prefix, look-backs `m = 1..3`: **58,008 congruence checks, zero
failures**; 56,523 of them are exact-face hits (`H_i = ε_i^{(m)}` as integers) — real
(small-seed) orbits sit on the exact face, exactly as the pinch below predicts for small
`M`. The same script rebuilds `w*` bit-identically from THEOREM T's window rule and
reproduces the published nine-anchor deficit series `−17, 1, 57, 192, 491, 1125, 2435`
exactly at the seven computed anchors — the (O, C, Λ) pipeline is gated against corpus
numbers.

**Pre-kill audit.** The congruence alone is an identity in the seed (satisfied by every
realizer — the door's cylinder-coordinate PRE-KILL box applies; my probe's zero-failure
count IS that statement). The instrument's exclusion content never rests on membership:
it rests on the size dichotomy + cross-segment mismatch below, entering the PRE-KILL box
by escape (i) (an archimedean-vs-3-adic inequality — the same escape L604 and the deficit
criterion use). This also answers the door's "walling brick, sharpened" (the
self-reference critique): the class of `H_i` is computed from the BACKWARD segment, while
the demand it must satisfy (Finding 3) is read from the FORWARD letters — data not
determined by the segment that defines the class.

## FINDING 2 (lane i, the pinch): the backward deficit dichotomy clears on w* at fixed look-back m = 2

**Statement (BW-2; four lines riding the toll-corrected deficit criterion's bracket, read
live from `tracking_dictionary_excess_census`).** Let `M ≥ 0` realize the prefix through
run `i`, let `δ̂_i ≥ 0`, and let `ε_i^{(m)}` be as above. Since `H_i > 0` and
`H_i ≡ ε_i^{(m)} (mod 3^D)` with `0 ≤ ε_i^{(m)} < 3^D`, EITHER `H_i = ε_i^{(m)}` exactly,
OR `H_i ≥ 3^D`, and in the latter case the criterion's bracket
(`2^{t_i+d_i} H_i ≤ (M+1)·2Λ_i` under `δ̂_i ≥ 0`) gives

    log₂(M+1) ≥ ⌊D_i^{(m)}·α⌋ − δ_i − 2 .

So wherever `⌊D^{(m)}α⌋ − δ_i → ∞` along a subsequence, every fixed realizer is
eventually pinned to the EXACT face `H_i = ε_i^{(m)}` — total local rigidity: the hit
quotient at the anchor is a word-computable integer.

**Measured margins `⌊Dα⌋ − δ_i` on `w*`'s anchors (probe output, exact integers):**

| anchor depth `d` | `δ` | `m=1` | `m=2` | `m=3` | `m=4` |
|---|---|---|---|---|---|
| 32   | −17  | +45  | +62  | —    | —    |
| 64   | 1    | +57  | +92  | +143 | +171 |
| 128  | 57   | +63  | +134 | +177 | +279 |
| 256  | 192  | +50  | +194 | +280 | +331 |
| 512  | 491  | −7   | +284 | +458 | +561 |
| 1024 | 1125 | −154 | +429 | +778 | +987 |
| 2048 | 2435 | −489 | +677 | +1376| +1796|

`m = 1` fails at deep anchors (asymptote `α·0.6 − 4/3 < 0`); **`m = 2` clears at every
anchor with margin growing linearly** (asymptote `α·0.96 − 4/3 ≈ +0.19` per unit `d_i`;
the measured margin/d ratio 1.94 → 0.33 descends toward 0.19). Compare the door's ceiling
record: the FORWARD instrument's margin at `d = 2048` is `−2367` at `m = 0` and still
`−327` at `m = 5`. On `w*`, `δ̂_i ≥ 0` holds from the second anchor on (probe: `δ̂ = 0,
56, 191, 490, 1124, 2433`), so the criterion's bracket applies on the whole tail.

**Coverage law (BW-3).** On a geometric schedule `(R, β)` (`d_{i+1} = ⌈Rd_i⌉`,
`g_i ≈ βd_i`), `D^{(m)}/d_i → (1/R)(1−R^{−m})/(1−1/R)` and
`δ̂_i/d_i → (α−1−β)/(R−1) − 1`, so the backward pinch fires at look-back `m` iff
`α·Σ_{k=1}^{m} R^{−k} > (α−1−β)/(R−1) − 1`, i.e. at every

    m ≥ m*(R, β) = ⌈ log_R( α / (R+β) ) ⌉  — FINITE on every sub-critical (R, β), R > 1;

`m* = 0` exactly on the wedge boundary `R(1+β) ≥ α`·(the `j = 0` region — consistent: the
forward toll already fires there), growing only logarithmically as `(R, β)` sinks into
the sub-critical interior. Probe checks: `w_R (6/5, 3/10)` fires at `m = 1` (margins +39
→ +257, growing); **the frontier `(9/8, 1/10)` — the schedule the saturation-demand
record proves needs `j/d = 2.78` against a structural forward maximum of `R = 1.125`,
i.e. FOREVER out of the forward toll's reach — fires at `m = 3`** (margins +113, +148,
+201, +278, growing; `m = 2` is flat ≈ +60–67, matching `m*(9/8, 1/10) = 2.19 → 3`).

So the backward window at fixed look-back covers, conditional on Finding 3's demand: the
whole geometric sub-critical family ledger (ATS, `w_R`, the frontier, every `(R, β)` with
`R > 1`) AND the staircase-tower geometry `w*` — the door's entire named enemy inventory
for this wall.

## FINDING 3 (lane i, the kill condition): rigidity + forward exactness = a per-anchor decidable demand, measured FAILING everywhere

**Statement (BW-4, the reduction; candidate-proof-shaped, four lines).** Suppose `M`
realizes the prefix through run `i+1`'s first letter block (i.e. the word continues
`0^{g_i} 1^{d_{i+1}} 0…` after run `i`, all runs maximal). Then
`v₂(3^{d_i} H_i + e_i) = A_i = g_i + d_{i+1}` EXACTLY (the recurrence with `H_{i+1}`
odd). If moreover `i` is large enough that Finding 2 pins `H_i = ε_i^{(m)}`, realizability
forces the word-only integer identity

    (KC_i)     v₂( 3^{d_i} · ε_i^{(m)} + 2^{g_i} − 1 ) = g_i + d_{i+1}  — EXACTLY.

Contrapositive kill: **if (KC_i) fails at infinitely many runs of a word on which the
backward pinch clears, no nonnegative integer realizes the word.** (For fixed `M` the
pinch holds for all `i ≥ i₀(M)`; a failure past `i₀(M)` refutes that `M`; failures i.o.
refute every `M`.) The weakest sub-demand already suffices at anchors where it bites:
`H_i` is odd, so `ε_i^{(m)}` EVEN at infinitely many pinched runs kills the word — a
single-bit demand.

**Measured (probe, exact integers).** At every checked block of all three schedules, at
every look-back `m = 1..4`, (KC) FAILS — and fails catastrophically: the demanded
valuation is `g + d_next ∈ {23, …, 57}` on `w*` (`{42..385}` on `w_R`, `{56..243}` on the
frontier) while the observed `v₂(3^d ε + e)` is `0, 1, 2, 3` — never above 7 in the whole
table; parity alone (`ε` even, `v = 0`) kills at roughly half the rows, exactly the fair-
coin rate. Meanwhile on REAL orbits (the 56,523 exact-face windows of the raw-orbit leg)
the same condition holds by construction at every window — the instrument separates
realized from designed data at every scale the probe reaches.

**What remains open (the honest gap, stated in the door's own class).** Proving (KC)
fails i.o. on `w*` is a 2-adic digit statement about the explicit integers `ε_i^{(m)}`
(remainders of 2–3-power sums modulo `3^D`) — the "digit-correlation for `3^{−d}`" class
the ESCAPE-(ii) PRICING WALL names as the ONLY proven path (I propose no linear-forms
instrument; Lang-quality bounds are the named conditional counterpoint only, per the
fence). What this instrument changes is the QUANTUM demanded within that class, on three
axes at once:

1. **Thickness.** The forward saturation demand needs `ρ_i ≥ g_i + c·d_{i+1}` — a
   `Θ(d)`-bit event (no zero-run of length `≈ (1−c)d_{i+1}` at height `≈ g + cd_{i+1}`).
   (KC)-failure needs ONE avoided pattern of width `g_i + d_{i+1} + O(1)` bits — on `w*`
   that is `O(log d_i)` bits, and the single-parity-bit sub-demand is width 1.
2. **Direction of the bet.** The forward demand must PROVE a largeness that holds with
   probability `1 − 2^{−Θ(d)}` per window but must hold at infinitely many windows
   SIMULTANEOUSLY with the schedule's other constraints; (KC)-failure is the complement
   bet: the demanded event (KC_i) has heuristic probability `2^{−(1+d_next)} ≈ d_i^{−7.2}`
   (summable over `w*`'s anchors — Borel–Cantelli heuristics say KC holds at only finitely
   many anchors), so the instrument bets WITH the measure, not against it.
3. **Decidability per anchor.** Each (KC_i) is a finite integer computation. The corpus
   can measure the ε-stream arbitrarily deep TODAY (the probe already reaches depth 2048
   in seconds), so the lead's evidence leg is immediate, and any counterexample regime
   would be visible early.

**Tautology audit (fence 4).** Full look-back (`m = i`, the window reaching the seed) is
the re-buy: there `ε_i^{(i)}` is the true hit quotient of the least representative,
(KC)-consistency at every scale is EQUIVALENT to `ν(w) ∈ Z_{≥0}`, and the instrument
dissolves into the tracking dictionary (the route's "tracked continuation" — read live;
my ε is a mod-`3^D` coarsening of that forecast). The instrument is honest exactly
because the look-back is FIXED (or anchor-keyed, below): `ε_i^{(m)}` is a genuinely local
word function, `H_{i−m}` stays free, and (KC) is a cross-segment demand — backward window
against forward letter — not a nested refinement of one cylinder. The unbounded-look-ahead
tautology has no backward analogue at fixed `m`; what replaces it is the honest scope
limit of Finding 5.

## FINDING 4 (lane i, anchor-keyed form): the horn-keyed variant — modulus from the previous pd depth

The look-back need not be a block count. Taking the window = the inter-pd-anchor segment
(from L577-anchor `i−1` to anchor `i`; L577 tier 1, read live) gives
`D ≥ d_{prev pd anchor}` — **and along the H1 horn the previous pd depth TENDS to
infinity: the modulus is keyed to the horn's own quantity**, the exact wish of escape (b)
("the CURRENT depth, which at pd times tends to infinity along the horn we are
killing" — here realized one anchor back, which is the same tending stream). On `w*` the
inter-anchor window sweeps the whole staircase plus the previous anchor
(`D ≈ 2d_i`, `αD ≈ 3.17 d_i ≫ δ_i ≈ 1.33 d_i`); on filler-padded enemies (long `(10)^f`
stretches before an anchor — the fixed-BLOCK look-back's natural defeater, since `f`
depth-1 blocks dilute any fixed `m`) the anchor-keyed window jumps the filler entirely.
pd-legality also caps the dilution independently: a depth-1 filler run at distance `x`
before a depth-`L` anchor is non-pd only if `x ≤ (3/2)(L−1)`, so filler is at most
`1.5·L` letters per anchor; and at MAXIMAL filler the surplus bookkeeping
(`+0.585` per one, `−1` per zero) drives `δ̂` DOWN at rate `−0.0375·L` per super-block —
maximal filler pushes the word super-critical, where THEOREM R2 (bridge lead, read live)
kills it outright. So filler cannot rescue the enemy from the anchor-keyed form; what
does is Finding 5's slow edge.

Do-not-weaken check (fence 1): the instrument consumes the TENDING horn (depths at pd
times → ∞ feed the modulus); nothing here is quantified against merely-unbounded depths.

## FINDING 5 (lane i, the honest residual): the arithmetic-staircase edge R → 1 — exactly L614's family — survives fixed look-back

The coverage law's `m*(R, β) = ⌈log_R(α/(R+β))⌉` blows up as `R → 1`. At the edge itself
— `d_{i+1} = d_i + 1`, `g_i = 1`, which is PRECISELY L614's saturation family (the door's
lane-pricing block, read live at the `break_ledger_rate` page: "L614's family (`g_i = 1`,
`d_{i+1} = d_i + 1`)") — the accumulated deficit is quadratic (`δ̂_i ≈ 0.293·d_i²`) while
every fixed-look-back window (either direction) supplies only `Θ(m·d_i)`: the pinch needs
look-back `m ≳ 0.185·d_i`, growing linearly. The backward instrument therefore does NOT
cover the arithmetic staircase at fixed look-back — the enemy inventory it leaves is
exactly the slow-schedule residual the door already carries as its hardest measured
object (L614's word: lift-bit density 0.5037, longest zero run 9 in 3000 bits). Three
remarks that make this a sharpened wall rather than a loss:

1. The forward composed windows fail on L614's family the same way (`K^{(m)}/d ≈ m(1+β)`
   linear vs quadratic deficit) — the R → 1 edge resists BOTH orientations at fixed look;
   its resistance is orientation-free, so it is the true core, and the door's choice of
   it as the residual-cell witness is corroborated by an independent instrument.
2. Growing look-back `m(i) ≈ 0.2·d_i` is NOT formally barred (the congruence never
   involves the seed at any partial look-back; the tautology arrives only at full
   look-back where (KC)-consistency ⟺ the conclusion) — but the epistemic value of
   (KC)-failure decays as the window swallows a constant fraction of the past. I flag
   this extension as possible and unpriced, not as coverage.
3. A successor wall should be drawn: "no fixed-look-back window instrument (any prime, any
   orientation) reaches schedules with `δ̂_i / max(d_{i−1}, d_{i+1}) → ∞`" — the clean
   invariant separating the geometric ground (covered) from the L614 edge (not). Owner:
   the front, as a companion obstruction record to the ceiling wall.

## FINDING 6 (lane ii, worked and closed): the pd/record condition transcribes to AVOIDANCE data only — no d_i-keyed floor exists in it

Attempted transcription. pd at anchor `r` is the suffix-record `B_r ≥ B_ρ ∀ρ > r`
(L577(A), tier 1, read live). Through the recurrence, each future score is a valuation of
a forward image: the record condition is the conjunction over future boundaries of
`v₂(3^{(…)}H_i + K₀(…)) ≤ (explicit bound from the score gap)` — one-sided valuation
CEILINGS, i.e. `H_i` must AVOID one residue class mod `2^{c_ρ}` per future window, with
`c_ρ = ` the depth that would break the record. Two exact observations kill the hoped-for
floor:

1. **Codimension budget.** The avoided classes have total 2-adic mass
   `Σ_ρ 2^{−c_ρ} < Σ_{k≥1} 2^{−(B_r−B_ρ)/3 −…} < 1` (geometric in the score gaps), so at
   every scale a positive-measure set — including classes adjacent to 0 — survives every
   record transcript: avoidance data cannot force `H_i` large. Rent needs FORCING
   (equalities/thin classes); the record supplies only FORBIDDING (co-thin classes). The
   one equality the horn supplies — depth EXACTLY `d` at the pd time — is a codim-`d`
   congruence on the VALUE `x_{t_i}`, which is the depth event itself, already the basis
   of the standing instruments (L604 forward; Findings 1–3 backward). There is no second,
   hidden congruence in the record structure.
2. **The ghost face (the anticipated failure, confirmed).** The L34 constant-itinerary
   ghost satisfies every record/word-combinatorial axiom while carrying no congruence —
   any instrument reading only record data admits it. The record's transcription IS
   word-positional data (the PRE-KILL box already lists anchor scores and free-zone
   lengths as cylinder coordinates); it adds no modulus. Lane closed with the mechanism
   named: record = one-sided = measure-light = no rent.

## FINDING 7 (lane iii, worked and closed): the lift-dichotomy sieve on w* yields exactly 1 bit per block, plus one clean corollary

On `w*` (`g_j = 1` everywhere): `r_j < 2^{g_j} = 2` would need `r_j = 1`, i.e.
`3^{d_j} ≡ −1 (mod 2^{1+d_{j+1}})` — impossible mod 8 for `d_{j+1} ≥ 2` (powers of 3 are
`{1, 3}` mod 8; L604 step (8)'s certificate). So EVERY window of `w*` is toll-active with
zero selector help — but the guaranteed floor is `H_j ≥ 2^{g_j} = 2`: one bit per block,
`Σ g_j = #blocks ≈ O(log d_i · i)` bits against a deficit `≈ (4/3)d_i` — hopeless, and
`m`-fold composition of the `k ≥ 1` faces prices in the forward currency
(`Σ A_j = K^{(m)}`, the very quantity the ceiling wall caps). Chasing `k_j ≥ 1`
cumulatively: the floors `H_j > 2^{A_j} = 2^{1+d_{j+1}}` are vacuous against
`log₂ H_j ≈ δ_j + log₂(M+1)` (mid-staircase `δ_j ≈ 0.45·d_i` already dwarfs every local
`d_{j+1}` until the top), so no telescoping floor materializes: the sieve carries no
`d_i`-keyed content. The +1 sits in `r_j = [−3^{−d_j}]_{2^{1+d_{j+1}}}` existing at all
(`e = 1 ≠ 0`). One keepable corollary (cute, exact): **on any all-gaps-1 stretch with
`d_{j+1} ≥ 2`, no realizer's orbit occupies a pure-tower value `2^d − 1` at any interior
run start** (`H = 1 < 2 = 2^g` would need `r = 1`, impossible) — a pointwise exclusion,
free, but 1-bit-deep. Lane closed: the dichotomy is the `c = 0` object; its sieve does
not reach `c > 0` in any currency, and the backward window (Finding 1) is what the same
algebra yields when read in the other completion.

## FINDING 8 (lane iv, the owed accounting): escape (a) closes its arithmetic and still cannot finish — deficit term THE SCHEDULED SINGLETON

Setup (all read live): the horizon clause (PRE-KILL box exception, door page) licenses an
`O(log₂ H)`-letter look-ahead — the pd decision horizon lemma
(`deficit_correlation_closure`, site-local candidate proof: pd-ness of `y + 1 = 2^L H`
decided within `12.24·log₂H` steps, kernel clock + `3³ < 2⁵`) — priced as cylinder events
over bounded seed families with uniform window length. Escape (a) on `w*` needs look-ahead
`m ≳ 1.36·log₂ d_i` BLOCKS; in LETTERS that window is `K_i^{(m)} ≈ δ_i ≈ (4/3)d_i`
(the clearing condition is literally `K − 1 > δ`). The budget comparison, exact in shape:
every realizer `M ≥ 1` has `H_i ≥ Λ_i/2^{t_i+d_i}`, so `log₂ H_i ≥ δ_i`, so the horizon's
budget at the anchor site is `≥ 12.24·δ_i` letters against a required `δ_i + O(1)`:

    required / budget  ≤  1/12.24  ≈  0.082  —  the accounting CLOSES, with 12× room.

So a log-depth-block look-ahead is affordable in the horizon's own archimedean currency —
escape (a) is not killed by its budget. What the horizon then delivers (its own fence,
verbatim): pd/depth events over a bounded seed family become explicit cylinder events —
a COUNTING instrument. The count at anchor `i`: seeds `M < 2^b` matching `w*` through
prefix + clearing window number at most `⌊2^b / 2^{t_i+d_i+K_i^{(m)}}⌋ + 1`. For
`b < t_i + d_i + K` the count is `0 + 1`: **the `+1` is the scheduled singleton — the one
per-scale candidate the census fence says no count can exclude — and that candidate
stream is exactly `R_N`**, whose divergence is the conclusion (`β(N) → ∞`). Attempting to
kill the singleton pointwise re-poses the saturation of the composed residue at growing
look-ahead, which at `sup_m` is the dead-by-tautology reading. VERDICT: escape (a) is a
lawful UNIFORMIZER (it upgrades the pointwise deficit-criterion floor to a
family-uniform exceptional-seed reduction: all but one seed per dyadic scale dies with an
explicit certificate) and structurally cannot be the kill: its deficit term is the
scheduled singleton = the lift-bit tail target the door already carries as irreducible.
Consequence for the front: (b) is the ONLY self-sufficient escape of the ceiling wall,
and Findings 1–3 are a concrete realization of (b). Both halves of the task's
"either verdict" are thus delivered: (a) NO-with-deficit-term-named; (b) constructed.

## FINDING 9 (lens accounting, required)

- **Completion pair.** Word-side: the designed/enemy schedule with its backward residues
  `ε_i^{(m)}` — the 3-adic digit data of the carry sum `E·2^{−K}` in the window
  `[0, 3^{D})`, `D = Θ(d_i)`. Realizer-side: a seed `M ∈ Z_{≥0}` entering through the
  same L604 transfer. The pinch is 3-adic residue bits against archimedean deficit bits:
  `log₂(M+1) ≥ ⌊Dα⌋ − δ_i − 2` off the exact face; ON the exact face the pinch converts
  to the cross-segment integrality (KC).
- **Sign-site.** Answered in Finding 1 (E's monomials are the `e_j = 2^{g_j}−1` carries;
  deletion fires) and Finding 3 (the current `e_i` in KC). The instrument prices the +1's
  additive presence 3-adically, immune to the `g = 1` size-starvation that defeats the
  forward toll.
- **Ghost/creature.** The instrument consumes exact depths, the carry `C_N`, and
  positivity of values (the bracket) — data the L34 ghost does not supply; the creature
  (a rational non-integer 2-adic center) fails the `M ∈ Z_{≥0}` antecedent that the exact
  face converts into (KC); no all-orbits-home or cycle conclusion is drawn, so twin
  transport threatens nothing (divergence-class word-kill, clause-(g) pattern).
- **Fences swept.** Tending form only (Finding 4). No linear-forms proposal (Finding 3;
  the wall cited, obeyed). No unbounded-look-ahead re-buy (Finding 3's audit; fixed or
  anchor-keyed look-back only). Walled lanes untouched. Quantifier discipline: everything
  here kills WORDS (via L601's TIF* bridge, tier 0 proved own-chain, read live) — no
  claim of movement on realized orbits; L605's fence is inherited verbatim.

---

## MAP-LEAD (numbered; held links carry live tiers read from math/lemmas.md this session)

1. **L315 (tier 2, proved)**: G1 = L527 is one of the three kills. [held]
2. **L601 (tier 0, proved, own chain)**: L527 ⟺ TIF* — the kill may run entirely through
   parity words; the enemy is the residual-cell word inventory. [held]
3. **L604 (tier 0, candidate)**: the hit recurrence, exact depths, transfer, and floor —
   the algebra Findings 1–3 compose; nothing new is consumed beyond composition. [held]
4. **BW-1/BW-2 (new, this survey)**: the backward toll congruence
   `H_i ≡ ε_i^{(m)} (mod 3^{D})` and the pinch dichotomy — mintable now as a candidate
   row (algebra + the deficit criterion's bracket); evidence leg exists in prototype
   (58,008/58,008 identity checks; margins table; `w*` deficit series reproduced). Owner:
   the L527 front (mint decision is the front's). GAP: none (algebra).
5. **BW-3 (new)**: coverage — `m*(R, β) = ⌈log_R(α/(R+β))⌉` finite on all geometric
   sub-critical schedules; `m* = 2` on `w*`; `m* = 3` on the `(9/8, 1/10)` frontier the
   forward toll can never reach. Owner: same mint. GAP: the `w*` asymptotic
   (`D^{(2)}/d_i → 24/25`, margin `→ 0.19·d_i`) needs the staircase-rule bookkeeping made
   effective — one page, THEOREM T's rule is exact.
6. **BW-4 (new, the open input)**: (KC)-failure i.o. on `w*` (or on any backward-covered
   schedule) ⟹ that word is unrealizable — with the measured leg showing (KC) failing at
   EVERY checked block today. GAP (the one real gap, claim-sized, named owner: this front
   or a spawned digit node): prove `ε_i^{(m)}` avoids the single demanded
   `(g_i + d_{i+1} + 1)`-bit pattern infinitely often — 2-adic digit-correlation class
   (the door's named proven path), at its minimal quantum (the parity sub-demand is ONE
   bit); heuristic probability of the adverse event summable (`≈ d_i^{−7.2}` on `w*`).
7. **Residual after 6**: the R → 1 arithmetic-staircase edge (L614's family) — resists
   fixed look-back in both orientations (Finding 5); needs either the growing-look-back
   extension (unpriced) or a different instrument; this is the successor wall to draw.
   Killing 6 alone already retires `w*` — the standing counterexample geometry to every
   fixed-look-ahead instrument — and hands the front a two-sided window calculus
   (forward toll for wedge-side ground, backward toll for staircase/frontier ground)
   whose union leaves only the L614 edge between the program and the residual cell.

## STRONGEST LEAD

**The backward toll (BW-1..4): read L604's hit recurrence backward and modulo `3^D`.**
At every run, `H_i ≡ ε_i^{(m)} (mod 3^{D_i^{(m)}})` with `D_i^{(m)} = Σ` of the previous
`m` depths — on `w*` a `Θ(d_i)` modulus at `m = 2` because the ascending staircase makes
the PAST geometric-rich exactly where it makes the future poor — and the deficit
criterion's own bracket then pins every fixed realizer to the exact face
`H_i = ε_i^{(m)}` (margins +62 → +677, growing, at all seven computed `w*` anchors),
where realizability demands the word-only identity
`v₂(3^{d_i}ε_i^{(m)} + 2^{g_i}−1) = g_i + d_{i+1}` — measured FAILING at every checked
block of `w*`, `w_R`, and the forward-unreachable `(9/8, 1/10)` frontier, while holding
automatically on 56,523 real-orbit windows. It is escape (b) constructed: `d_i`-keyed
modulus, indifferent to `g_i = 1`, sign-site answered (the `e_j = 2^{g_j}−1` carries ARE
the residue; the +1's position, not its size). **To test it:** (1) port
`/tmp/backward_toll_probe.py` into a claim-grade evidence leg (mutation controls:
drop-sign-site `E := 0`, inverse-direction, modulus±1) and mint BW-1/2/3 as one candidate
row — pure composition of standing tier-0 algebra, no new analytic input; (2) extend the
(KC) measurement to `w*` anchors through depth `2^{16}` and to a 2-parameter schedule
sweep, logging the avoided-pattern statistics (the fair-coin baseline is the door's
measured lift-bit density 1/2 — this is the same coin, localized); (3) pose the single
open input — `ε_i` even i.o. on `w*` — to the digit-correlation lane as its MINIMAL
quantum, replacing the forward saturation demand as the front's cheapest open digit
statement; a proof there kills `w*` outright, and the wall it would leave standing
(L614's arithmetic edge) is already the door's named hardest object.
