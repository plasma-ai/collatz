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
  no argued remainder). The residual is ENTROPY-INDEXED: height decides
  nothing in either direction; the door bar for break_ledger_rate is an
  entropy-side integrality law. L614's saturation word and the post-tape
  pivot are untouched; L527 stays exactly as open.
tags: []
sources: []
status: open
created: 2026-07-30T22:30:52Z
updated: 2026-07-30T22:38:26Z
---

# spine_potential/L527_g1_tower_kill/leads/collision_firing_boundary

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/collision_firing_boundary/evidence/_index|evidence/]]: Four exact-integer drivers, stdlib only, no arguments needed, exit 0
= green: main.py (52 checks) membership and firing on the sub-half
rows; family_kill.py (118 checks) THEOREM M+'s position bound and
firing at K up to 200 on four schedules through theta = 1;
entropy_wall.py (15 checks) the free-filler wall with K_0 = 65 on
the sqrt witness; n_tail.py (25 checks) LEMMAS T1/T2 closing the
K > 90 tail.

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
