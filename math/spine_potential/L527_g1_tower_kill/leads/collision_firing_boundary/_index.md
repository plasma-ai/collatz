---
name: spine_potential/L527_g1_tower_kill/leads/collision_firing_boundary
desc: |
  The collision instrument measured exactly on the G1 class, both sides,
  every height row (candidate proofs; tier 0). KILL SIDE (THEOREM M+): for
  EVERY nondecreasing depth schedule with D_0 >= 22, D_i -> infinity,
  increments <= D_i/2, the rigid greedy word prod_i 1^{D_i} 0 (100)^{m_i}
  lies in DIV* and H1's TENDING horn and satisfies p_w(K) <= r_{i_K} + 2K+3
  (i_K = first block of depth >= K), so the envelope at the complexity
  address never exceeds ~ (3/2)*lambda*K < K bits: the filed collision
  fires at all large K and NO POSITIVE INTEGER realizes the word -- at
  every height row theta in (0, 1], exponential included, with no
  complexity-constant condition. W-star's singleton extends to an
  uncountable all-rows family. WALL SIDE (THEOREM N, tail closed): free
  {100,010}-filler variants with positive entropy defeat universal
  exclusion at every row (sup_K Theta_w <= 2^64 + 1 on the sqrt witness,
  no argued remainder). CARRIER, two levels: the fence's THEOREM 1/(F)
  is THE carrier of the family kill -- Corollary 3 covers only the Pi
  subfamily and fails on M+'s geometric members; M+'s own position and
  peak estimates prove (F) directly ((3/2)lambda < 0.87745 < 1). STRATA
  OF RECORD: the only exact partition of DIV*-and-H1 is C_fire vs C_res
  by liminf H*(p(K))/2^K; Corollaries 3/4/5 are overlapping sufficient
  killed cells, the exponential-height/positive-entropy cell has the
  mechanism defeated memberwise with reach bounded numerically and NO
  categorical fence (the every-K CAP consequence is withdrawn), the
  critical faces stay open; C_res holds L614's computable saturation
  word, C_fire the greedy strip witness by THEOREM Q. The residual is
  ENTROPY-INDEXED: height decides nothing in either direction; the door
  bar for break_ledger_rate is an entropy-side integrality law. L614's
  saturation word and the post-tape pivot are untouched; L527 stays
  exactly as open.
tags: []
sources: []
status: open
created: 2026-07-30T22:30:52Z
updated: 2026-07-31T02:49:32Z
---

# spine_potential/L527_g1_tower_kill/leads/collision_firing_boundary

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/collision_firing_boundary/evidence/_index|evidence/]]: Five exact-integer drivers, stdlib only, no arguments needed, exit 0
= green: main.py (52 checks) membership and firing on the sub-half
rows; family_kill.py (118 checks) THEOREM M+'s position bound and
firing at K up to 200 on four schedules through theta = 1;
entropy_wall.py (15 checks) the free-filler wall with K_0 = 65 on
the sqrt witness; n_tail.py (25 checks) LEMMAS T1/T2 closing the
K > 90 tail; carrier_weld_check.py (26 checks) the two-level
carrier weld with a live re-run of family_kill.py as its source
audit.

***

**Status: open; tier 0 throughout — author-recorded, this front. Rungs:
candidate proofs awaiting adversarial audit; every exclusion statement is
CONDITIONAL on the filed exclusion law's own tier-0 rung
([[spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision/_index|height_complexity_collision]]
— the carrier of the exclusion law is that page, NOT the
band_to_digit_transfer lead, whose transfer identity is a different
instrument).** [[g1_tower/L577_anchor_clearance_reduction/_index|L577]]
(tier 1) and [[wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1)
(tier 2) are cited at their live rows and not re-proved.

> **Carrier.** The fence's THEOREM 1/(F) is THE carrier for this family's
> kill. Corollary 3 is the Π-subfamily specialization, not the family's
> carrier: the subsumption recorded on
> [[spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/_index|positional_height_complexity_fence]]
> covers `W★` and the schedule family `𝒲` (`D ∈ Π`) — polynomial global
> positional height plus quadratic complexity — and those hypotheses fail on
> `M⁺`'s geometric members. For `D_0 = 22`, `D_{i+1} = D_i + ⌊D_i/2⌋` the
> schedule is `M⁺`-admissible (`0 ≤ D_{i+1} − D_i ≤ D_i/2`) yet breaks Π's
> eventual-unit-step clause at the first transition, and its block peaks
> satisfy `H*_w(n_i) ≥ P_{r_i}(3/2)^{D_i} ≥ (3/2)^{D_i}` with `n_i = O(D_i)`
> (filler bound `m_i < 5D_i/12 + 1` gives block length `L_i < (9/4)D_i + 4`,
> and `D_{i+1} ≥ (3/2)D_i − 1` makes the geometric sum `O(D_i)`), so no
> polynomial global height bound exists. THEOREM M⁺'s own position and peak
> estimates prove (F) directly at the complexity address —
> `log₂Φ_{w,M}(p_w(K)) ≤ (3/2)λ(K−1) + log₂M + 2log₂K + log₂log₂K + O(1)`
> with `(3/2)λ < 0.87745 < 1` — which is the valid kill for the whole family.
> The construction, DIV*/H1 membership, the uniform complexity bound and the
> position/peak estimate remain this page's content; the kill's common form
> of record is (complexity degree)·θ < 1 through (F).
>
> *Asymptotic warrant note:* `n_i = O(D_i)` consumes the filed greedy filler
> bound; cite that bound, never the finite degree table, which is a shadow
> (26 checks, zero failures, exact peak witnesses beating `n^A` for
> `A = 1..20`).

## Setting

Shortcut map `T(x) = (3x+1)/2` at odd `x`, `x/2` at even; parity word `w`
read before each step; `P_n = 3^{O_n}/2^n`,
`S_n = (1/3)Σ_{k<n, ω_k=1}P_k^{-1}`, so a positive integer realizer `M` has
`x_n = P_n(M + S_n)` and `Φ_{w,M}(N) = 1 + max_{n≤N}x_n` is the minimal
nondecreasing envelope with `x_n + 1 ≤ Φ(n)`. `λ = log₂(3/2)`,
`γ = log₂(8/3) = 2 − λ`. Anchors, depths, scores, pd and clearance are
L577's, verbatim. DIV* is
[[g1_tower/L601_tape_infinitude_form/_index|L601]]'s positional gauge
`Γ_N = P_N(1 + S_N) → ∞`; H1 is the TENDING horn, equivalently (L577(E))
`Q_r → ∞` along pd anchors.

**The family.** Call an integer schedule `(D_i)` **admissible** when it is
nondecreasing with `D_0 ≥ 22`, `D_i → ∞`, `0 ≤ D_{i+1} − D_i ≤ D_i/2`. Let
`m_i` be maximal with `3^{O+D_i+m} ≥ 2^{N+D_i+1+3m}` at the block boundary
`(N, O)` and put `w[(D_i)] = ∏_i 1^{D_i} 0 (100)^{m_i}`, block start `r_i`,
block length `L_i = D_i + 1 + 3m_i`, height profile
`D(N) = max{D_i : r_i ≤ N}`.

## THEOREM M (candidate proof) — membership, uniform complexity, envelope

> **(a)** `w[(D_i)] ∈ DIV* ∧ H1` (TENDING), with boundary values in
> `[1, 8/3)`, `P_n ≥ 1` everywhere, main anchors exactly the pd anchors,
> and `Q_i = 3D_{i+1} − 2(1+3m_i) > (3/7)D_i − 8 → ∞`; the minimum pd depth
> in block `i` is `⌈Q_i/5⌉`.
> **(b)** `p_w(K) = O(K² log K)` for `K ≥ 22`, with an absolute constant,
> uniformly over every admissible schedule.
> **(c)** `log₂Φ_{w,M}(N) ≤ λ·D(N) + log₂(M + N/3) + 2`.

## THEOREM M⁺ (candidate proof) — the whole-family kill

> Let `(D_i)` be ANY admissible schedule, `w` its rigid greedy word. Then
> **(P)** `p_w(K) ≤ r_{i_K} + 2K + 3` for `K ≥ 22`,
> `i_K = min{i : D_i ≥ K}`; the deep-only factor count is `≤ 2K + 3`;
> **(H)** `max_{n ≤ p_w(K)} P_n ≤ (8/3)(3/2)^{D_{i_K}}`, with
> `D_{i_K} ≤ max(D_0, ⌊3(K−1)/2⌋)`;
> **(F)** with `Θ_w(K) = min_{n ≤ p_w(K)}((2^K+1)/P_n − S_n)`:
> `log₂Θ_w(K) ≥ (1 − (3/2)λ)K − 2log₂K − O(log log K) − O(1) → ∞`, so
> `sup_K Θ_w(K) = +∞` — the collision fires at all large K for every seed;
> **(T)** no positive integer realizes `w`: TIF* at `w` — `(R_N)`
> unbounded, `ν(w)` not a positive integer — at EVERY height row
> `θ ∈ (0, 1]`.

**Proof of (P)/(H).** Factors with an occurrence starting before `r_{i_K}`
are at most `r_{i_K}` (one per position). A factor occurring only in deep
blocks (`D_i ≥ K`): for `K ≥ 22` and `D_i ≥ K` the run exceeds the window
and `3m_i > K` (`(3λ/γ − 1)K > 3/γ + 3` for `K ≥ 22`), and `D_{i+1} ≥ K`
blocks any crossing of block `i+1`, so the window shape is one of: `1^K`;
`1^j 0` + filler-prefix (`j = 1..K−1`); `0` + filler-prefix; a pure filler
window (3 phases); a filler suffix of length `r` + `1^{K−r}`
(`r = 1..K−1`) — each determined by `j`, phase, or `r`, never by `i`:
`≤ 2K + 3` in total. For (H): `L_{i_K} ≥ 2K + 2` (integrality of
`3m > K`), so at most one position of block `i_K + 1` lies by `p_w(K)` and
none of any later block; peaks by source — blocks `j < i_K`:
`≤ (8/3)(3/2)^{K−1}`; block `i_K`: `< (8/3)(3/2)^{D_{i_K}}`; block
`i_K + 1` at offset `≤ 1`: `≤ (8/3)(3/2)`, dominated. And
`D_{i_K} ≤ (3/2)D_{i_K−1} ≤ (3/2)(K−1)` when `i_K ≥ 1`, else `D_0`. (A
route through `L_{i_K} > 2K + 3` is unavailable — the length facts give
only `L_{i_K} ≥ 2K + 2`; the one-position spillover is absorbed as
displayed.)

**Proof of (F).** `p_w(K) ≤ min(r_{i_K} + 2K + 3, CK² log₂K)` — the arms
are (P) and (b); the second bounds the log term for arbitrarily slow
schedules. Substituting (H) into (c):
`log₂Φ_{w,M}(p_w(K)) ≤ (3/2)λ(K−1) + log₂M + 2log₂K + log₂log₂K + O(1)`
for `K ≥ max(D_0, 22)`, and `(3/2)λ < 0.87745 < 1` by the certified
bracket (minimal certificate `3³ < 2⁵`). The exact threshold identity
`2^K + 2 > Φ_{w,M}(p_w(K)) ⟺ M < Θ_w(K)` finishes.

**Proof of (T).** DIV* forces pairwise-distinct orbit values (a repeat
makes the parity word eventually periodic, hence the orbit eventually a
cycle by L260(T1), contradicting `Γ_N → ∞`); `Φ_{w,M}` is an admissible
envelope; the filed exclusion law fires; TIF* at `w` is the same statement
in L601's coordinates by the monotone nested-cylinder law
(`R_{N+1} = R_N + η_N 2^N` monotone, so unbounded ⟺ infinitely many lift
bits). ∎

**Geometry, one sentence.** The greedy filler is proportionally long
(`3m ≈ 1.24D`), so all deep blocks are locally indistinguishable at scale
`K`: the complexity address sits physically before the first depth-`K` run
ends, where the envelope has only reached `≈ λK < K` bits — height can
NEVER compound past the address, no matter how fast the schedule grows.

**Consequences.** (i) The critical face `θ = 1/2` needs no
complexity-constant sharpening. (ii) Rows `θ > 1/2` fire too — the reading
that places an exact threshold at `θ = 1/2` with escapes above is refuted:
its `Ω(K²)` complexity sketch fails for fast schedules (only `K^{1/a}`
distinct depth values `< K` when `D_i = Θ(i^a)`, `a > 1`; the true rate is
`Θ(K^{1+1/a})`). (iii) The geometric members are LINEAR-complexity
(`p_w(K)/K` measured 2.50–4.46 at `K = 40–200`), exponential-height,
DIV*∧H1 — and killed.

## THEOREM N (candidate proof) — the entropy wall, tail closed

Replace the rigid filler by any concatenation of `m_i` groups from
`{100, 010}` — membership, `Q_i`, pd structure, height row all unchanged
(interior `P ≥ 1/4` suffices). For the √ schedule with rich choices
(`p_w(K) ≥ 2^{⌊(K−2)/3⌋}`), LEMMAS T1/T2 close the `K > 90` range:

> **T1**: `n*(K) = min{n : P_n ≥ 2^K} ≤ F(K) = (2/3)Λ(u+1)³ +
> (23Λ+2)u² + u + 24`, `u = qK − 22` (`q`, `Λ` certified upper brackets on
> `1/λ`, `1 + 3λ/γ`), for `K ≥ 40` — `n*` is choice-independent (filler
> interiors keep `P < 4`).
> **T2**: `F(K) < 2^{⌊(K−2)/3⌋}` for every `K ≥ 65` (exact to 210; ratio
> induction beyond, worst ratio³ = 1.047 < 2, decreasing).
> **Hence** every `K ≥ 65` is blocked
> (`Φ(p_w(K)) ≥ 1 + 2^K(1 + 1/8) ≥ 2^K + 2` for every `M ≥ 1`, `S ≥ 1/8`
> past block one), and with `Θ_w(K) ≤ 2^K + 1` for `K ≤ 64`:
> **`sup_K Θ_w(K) ≤ 2^{64} + 1 < ∞`** — universal exclusion defeated, at
> every height row (the schedule is a free parameter).

Canonical witness sharpening: make filler `i`'s choices the lex
concatenation of all binary words of length `ℓ_i` (largest `ℓ` with
`ℓ·2^ℓ ≤ m_i`) — the entropy bound becomes immediate per filler, removing
the rich-sequence occurrence bookkeeping; `n*(K)` unchanged.

## The boundary, stated exactly

On the block-family terrain the separator between "the collision proves
TIF*" and "the collision can never exclude all seeds" is the threshold
functional `sup_K Θ_w(K)` — and it is ENTROPY-INDEXED, not height-indexed:
rigid (two-variants-per-depth) words die at every row; positive-entropy
words survive at every row; height decides nothing in either direction.
The class-uniform kill L527 needs (via L601 ⟺ TIF*) therefore requires an
instrument that spends on ENTROPY, and the
[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index|break_ledger_rate]]
door's missing object inherits that bar.

## The strata of record

**The strata of record for `𝒞 = {w : DIV*(w) ∧ H1(w)}`, with
`F_w(K) = H*_w(p_w(K))/2^K` (the fence's firing functional). Labels: tier 0
throughout; every cell's warrant carries its conditionality inline.** The
exclusion-law carrier (`height_complexity_collision`, consuming L260(T1),
tier 2) and the fence's THEOREM 1/Corollaries INFORM — no cell asserts their
content at a tier.

> **(B1) The exact partition (unconditional, a dichotomy of the
> functional):** `𝒞 = 𝒞_fire ⊔ 𝒞_res`, where
> `𝒞_fire = {liminf_K F_w(K) = 0}` and `𝒞_res = {liminf_K F_w(K) > 0}`.
> This is the ONLY exact partition the fence supplies. The named cells below
> are overlapping SUFFICIENT subsets of `𝒞_fire` plus one fenced sub-part of
> `𝒞_res`; they do not partition `𝒞`, and no refinement of (B1) follows
> from them.

| # | cell (exact hypothesis) | status | warrant, at its rung |
|---|---|---|---|
| 1 | `H*_w(N) = O(N^D)`, `p_w(K) = 2^{o(K)}` | in `𝒞_fire`, killed | fence Corollary 3 (tier 0 — informs), conditional on the exclusion-law rung |
| 2 | `liminf_K p_w(K)/K < κ = 1/log₂(3/2) = 1.7095…` | in `𝒞_fire`, killed | fence Corollary 4 = the published Dubickas slope, positionally (same rung). Scope fact: H1 is UNUSED here |
| 3 | `H*_w(N) ≤ c·2^{N^θ}`, `θ ∈ (0,1)`, `p_w(K) = o(K^{1/θ})` | in `𝒞_fire`, killed | fence Corollary 5 (same rung) |
| 4 | exponential LOWER height (`Φ(N) ≥ 2^{γN}`) × positive entropy (`p(K) ≥ 2^{hK}`), `γ,h > 0` | mechanism DEFEATED memberwise; reach BOUNDED numerically; **no categorical fence** | the warrant of record below |
| 5 | critical and uncovered faces — equality-order cases of `F`, the slope band `[κ, κ_H1?)`, and all of `𝒞_res` beyond row 4's hypotheses | OPEN | nothing; (B1) alone gives no envelope-class refinement |

Row 5's slope band is the `κ_H1` boundary question, carried on
[[spine_potential/L527_g1_tower_kill/routes/tape_path_map/_index|tape_path_map]]'s
GAP t2.

**Row 4's warrant of record:** no categorical fence is claimed — the
every-`K` CAP consequence (`Φ(p_w(K)) ≥ 2^{γ2^{hK}} > 2^K + 2` at every `K`)
is withdrawn: finite localisation does not negate an existential firing
condition, and family cardinality does not give memberwise complexity. What
is proved: (a) the mechanism's universal exclusion is DEFEATED on an
explicit member — THEOREM N's `sup_K Θ_w(K) ≤ 2^{64}+1 < ∞` (this page),
whose entropy is constructed MEMBERWISE and whose `K`-range is closed at
every `K ≥ 65` by T1/T2 with the finite range carried by
`Θ_w(K) ≤ 2^K + 1`; and (b) the corrected eventual CAP law plus its reach
bounds — rate ceiling `γ·2^h ≤ log₂(9/4) < 2` so `K_0 ≥ 3` always; every
firing index in the window `(log₂(M·h_1 − 1), K_0(γ,h))`, `h_1 = H*_w(2)`,
hence nonempty only if `M·h_1 < 2^{K_0} + 1` — the mechanism reaches only
realizers of bounded scale (the summary form `M < 2^{K_0}+1` is the
`h_1 ≥ 1` relaxation of this; `H(0) = 1` gives `h_1 ≥ 1` always, so both
are true and the window form is the sharp one). Neither (a) nor (b) says
any cell word is realizable or unrealizable.

**Explicit inhabitants (the strata are not empty abstractions):**

- `𝒞_res` contains an explicitly COMPUTABLE word:
  [[g1_tower/L614_supply_side_positional_saturation/_index|L614]]'s
  saturation word
  ([[spine_potential/L527_g1_tower_kill/leads/descriptive_axis_wall/_index|descriptive_axis_wall]]
  (W3), with `log₂F(K) > K²/26.7 − K → +∞`) — the witness that walls every
  descriptive demand law on the residual.
- `𝒞_fire` contains the greedy strip witness (zero factor entropy,
  one-sided margin, superpolynomial height): its placement is PROVED by
  THEOREM Q on
  [[spine_potential/L527_g1_tower_kill/routes/strip_zero_entropy_closure/_index|strip_zero_entropy_closure]]
  (`p_w(K) = O(K²)`) — a proof, not a measurement.

**Sign-site line (the lens discipline):** the `+1` enters through the carry
`C_N` feeding `H_w = P_N(1 + S_N)` via `S_N = C_N/3^{O_N}` (L601), and the
exclusion comparison is made at `H*_w(p_w(K))` against `2^K`; H1 enters ONLY
in the TENDING form through L577(E). A strata row that survives `C_N = 0`
prices the ghost's data — rows 1–4 all consume the carry through `H_w`.

Verification: rows 1–3 are one-line specializations of (F); the carrier
weld and row 4's geometric witnesses are shadowed by
`evidence/carrier_weld_check.py` (26 checks, zero failures, including a
live re-run of `family_kill.py` as its source audit), all four
source-battery legs behind row 4 and the inhabitants run green
([[spine_potential/L527_g1_tower_kill/leads/transfer_gap_complement_atlas/_index|transfer_gap_complement_atlas]]'s
25, this page's wall 15 and tail 25, L614's `RESULT PASS`), and THEOREM Q's
own shadow lives on the strip route (`strip_complexity_quadratic.py`,
8 checks, zero failures).

## Evidence (computational evidence at exactly these scopes)

- `evidence/main.py` (52/52): membership at `θ = 1/3`, `2/5`, irregular;
  stabilized `p_w(K)`; firing at `K = 40..100`.
- `evidence/family_kill.py` (118/118): membership at `θ = 2/3` and `θ = 1`
  (SUPERLIN `22+i²`, GEO `×3/2`); position bound and deep-count at `K` up
  to 200 on four schedules (LIN `K=200`: `p = 15238 ≤ 44265`, deep-count
  `401 ≤ 403`); `D_{i_K}` cap; two-variants fact; carry identity
  self-test; firing by BOTH the peak certificate over all blocks starting
  `≤ p` AND the exact `Θ_w(K)` (carry form): LIN@200 → 130-bit seeds,
  SUPERLIN@200 → 116-bit, GEO@200 → 104-bit, matching (F)'s floor with
  room; GEO slope datum 2.50–4.46.
- `evidence/entropy_wall.py` (15/15): free-filler membership unchanged;
  entropy doubling to `K = 24`; `n*`/blocking table to `K = 90`; `K₀ = 65`
  on the witness.
- `evidence/n_tail.py` (25/25): T1 empirical (`n*` matches the free-word
  table at all eight `K` — choice-independence confirmed) and structural
  (`K = 40..210`); T2 exact to 210 + ratio lemma; the `1/3 ≥ 1/8`
  first-increment constant.
- `evidence/carrier_weld_check.py` (26/26): the two-level carrier weld —
  the logarithmic schedule in Π; the geometric schedule `M⁺`-admissible yet
  breaking Π's eventual-unit-step clause at the first transition; exact
  geometric peak witnesses beating `n^A` for `A = 1..20`; and a live re-run
  of `family_kill.py` confirming its 118/118 with the GEO firing rows
  (`K = 40, 100, 200`), against the stored `carrier_weld_results.json`.

## What this does NOT do (fences, load-bearing)

- **No kill of L527.**
  [[g1_tower/L614_supply_side_positional_saturation/_index|L614]]'s
  saturation word (`θ = 1`, filler-free, height compounding along the
  whole prefix) still defeats the mechanism at every `K` — it is NOT in
  this family (its `p(K) ≥ K²/72` against `log₂P_n > n/2 − 2√(2n)` for
  `K ≥ 193`, and `R_512 > 2^511` below that). The kill here is
  family-wide, not class-wide; the class-wide residual is exactly the
  entropy side.
- **Not a rate law, not a bank bound, not a post-tape link; does not
  discharge the pivot** (no terminating integer, no second post-tape
  compliant link).
- **Conditional.** Every exclusion inherits the filed exclusion law's
  tier-0 candidate rung; if that page falls, (T) falls with it — (P), (H),
  (a)–(c), T1/T2 survive, being statements about the words alone.
- **Novelty unresolved.** Elementary combinatorics on words + the fenced
  classical contact (parity-vector bijection; Morse–Hedlund/rotation-word
  complexity; Dubickas' slope on the cards). The assembled family
  statement's novelty question rides the scout's literature docket before
  any mint.
