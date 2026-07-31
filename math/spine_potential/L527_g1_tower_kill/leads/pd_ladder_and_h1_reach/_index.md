---
name: spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach
desc: |
  Lead: the pd times are the suffix maxima of the score A_k = 3 v_k - 2k,
  and along consecutive pd times the depth increment is pinned to within
  5/3 of (2/3)(pd gap); under a polynomial height envelope the pd times
  have density >= 2/5, measured tight on the live H1 words. The
  near-critical greedy word FAILS H1, so the band-to-digit transfer's
  previous kill lay outside the G1 class -- but W-star, an explicit greedy
  word, is in DIV*+H1 with polynomial height AND quadratic subword
  complexity (p(K) <= 13K^2, proved via an exact rotation coding of its
  boundary band), so the transfer's exclusion law fires: W-star has no
  nonnegative-integer realizer, and nu(W-star) has infinitely many nonzero
  binary digits -- a proved TIF* instance on L527's own supply class,
  at candidate-proof rung. The construction is not special to one
  schedule: the same greedy rule on any nondecreasing, unbounded,
  eventually unit-step, logarithmically bounded depth schedule yields a
  DIV*+H1 word of polynomial height with the uniform bound
  p(K) <= 256(K+1)^2 and no nonnegative-integer realizer, so W-star is
  one member of a continuum-sized family; the residual (bounded depths,
  L614's linear schedule, the positive-entropy CAP LAW region) is stated
  exactly. Tier 0.
tags: []
sources: []
status: open
created: 2026-07-30T18:45:00Z
updated: 2026-07-31T04:31:42Z
---

# spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach/evidence/_index|evidence/]]: Two independent drivers for the pd ladder and the W-star package,
every verdict-determining comparison exact integer (float values
appear only in reading-only notes): the ladder's two inequalities as
integer comparisons at every consecutive pd pair on four words to
30,000 letters, W-star built from its greedy rule (boundary band,
P_k >= 1, peak envelope, S_N computed exactly at four marks by the
carry recursion — finite scope, unboundedness is the analytic B3
statement — exact per-block pd criterion, cylinder
representatives by running T); and an independent implementation
with exact q_d power tests, the peak envelope at every peak, the
in-stretch cylinder bound, factor counts to K = 512 on a
250,000-letter prefix, and the exclusion arithmetic at four seeds to
2^1000. Cross-pinned on the 30k factor table. family_certificate.py:
the schedule family -- five exact members (a = 1/2, 1, 3/2, 7/3, 3,
two offsets) built from the greedy rule, band and pd identities
walked, factor counts under 256(K+1)^2 on 60,000-letter prefixes,
formula-level unboundedness witnesses at explicit far indices per
member (the D_i -> infinity clause is exit-determining: a b+5-capped
bounded schedule is the always-run control that must and does fail
them), exact exclusion-law firing depths at three seed scales, W-star
head cross-pin letter-for-letter; 107 checks, 21 mutation controls,
exit 0. Exit 0 = green on every driver.

***

**Lead, tier 0 (author-recorded).** Rungs per clause: the pd ladder, the
density floor, and the **complexity lemma** are *Proved* (own chain,
elementary); W★'s class membership and height are a *candidate proof*; the
**exclusion of W★ is a candidate proof** (the chain composed and executed, no
independent pass yet); every table is *computational evidence* at exactly its
stated range.

Conventions: `T(x) = (3x+1)/2` at odd `x`, `x/2` at even. For a parity word `w`,
`v_k` is the number of consecutive `1`s starting at `k` — for an integer orbit
`x_k = T^k(M)` the run law makes `v_k = v_2(x_k+1)`. Score `A_k = 3v_k − 2k`.
`H1` is [[g1_tower/L601_tape_infinitude_form/_index|L601]]'s positional
predicate: pd depths tend to infinity. Constants: `λ = log₂(3/2)`,
`γ = 3 − log₂3`.

## The pd predicate is a suffix maximum

`D3(x_k) = max_{j≥0}(3v_2(T^jx_k+1) − 2j) = 2k + max_{l≥k}A_l`, so

> **pd(`k`) ⟺ `A_k ≥ A_l` for every `l > k`.**

**LEMMA 1 (bounded score; pd times recur).** `T(x)+1 ≤ (3/2)(x+1)` on both
branches, so `x_k+1 ≤ (M+1)(3/2)^k`; with `2^{v_k} ≤ x_k+1`,

```
A_k <= 3 log2(M+1) - (2 - 3 log2(3/2)) k = 3 log2(M+1) - 0.2451... k.
```

Hence `A_k → −∞`, every suffix maximum is attained, and pd times recur beyond
every index — an own-chain re-derivation of L527's kernel row
`exists_isPd_iterate_ge`, whose whole content is `3log_2(3/2) < 2`. (For a
word with bounded runs, `A_k ≤ 3·sup v − 2k → −∞` positionally, with no
realizer needed.)

## THE PD LADDER

> **LEMMA 2.** Let `k_1 < k_2 < ⋯` be the pd times, `v_i = v_{k_i}`,
> `g_i = k_{i+1}−k_i`. Then `3v_{i+1} ≤ 3v_i + 2g_i` always, and
> `3v_{i+1} > 3v_i + 2g_i − 5` whenever `v_i ≥ 2` and `g_i ≥ 2`.

*Proof.* The upper bound is `A_{k_{i+1}} ≤ A_{k_i}`. For the lower bound: for
every `l > k_i` one has `A_l ≤ A_{k_{i+1}}`, because the least maximiser `l*` of
`A` on `[l,∞)` is itself pd, hence `l* ≥ k_{i+1}`, and
`A_{k_{i+1}} = max_{≥k_{i+1}}A ≥ A_{l*} = max_{≥l}A`. Apply at `l = k_i+1`,
which carries `v_l = v_i−1` because `k_i` opens a run of `v_i ≥ 2` ones. ∎

So **the pd depth increment is pinned to within `5/3` of `(2/3)·(pd gap)`**. The
loss is optimal in this family: `l = k_i+j` gives `−(5/3)j`.

> **COROLLARY (pd-density floor).** Under `H1` (so `v_i ≥ 2` eventually), with
> `g_i = 1` forcing `v_{i+1} = v_i − 1` exactly, telescoping gives
> `v_{last} ≥ (2/3)N − (5/3)#pd(N) + O(1)`, hence for any nondecreasing envelope
> `Φ` with `x_j+1 ≤ Φ(j)`:
> `#pd(N) >= (2/5) N − (3/5) log2 Φ(N) + O(1)`.
> **Polynomial height ⟹ the pd times have density at least 2/5.**

Computational evidence (30,000-letter prefixes; pd from the score with a
900-letter suffix margin; both inequalities checked as integer comparisons at
every consecutive pd pair):

| word | pd times | pd density | min pd depth on the tail half |
|---|---:|---:|---:|
| L614 saturation `1^4 0 1^5 0 ⋯` | 11660 | 0.4020 | 103 |
| AP ramp `w_{1,2,1}` | 11594 | 0.3993 | 146 |
| near-critical greedy (`floor_forced_word_law`) | 18377 | 0.6316 | **1** |
| W★ (below) | 11914 | 0.4095 | 3 |

The two live `H1` words sit within 0.2% of the floor: it is not slack.

## The transfer's previous kill lies outside the G1 class

The near-critical greedy word of
[[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/_index|floor_forced_word_law]]
has depths `d_j ∈ {1,2}`, so every run has length ≤ 2, every pd time has depth
≤ 2, and pd times recur (Lemma 1's positional form):

> **`H1` fails for `floor_forced_word_law`'s near-critical greedy word.**

(Measured, consistent: pd density `0.6316 ≈ 1/log_2 3`, its exact ones-density
— every `1` is pd — with depth-1 pd times arbitrarily late.) The word the
band-to-digit transfer killed first is therefore not a `DIV* ∧ H1` word. That
is the structural reason no class-uniform firing data was found on `DIV*+H1`
(see
[[spine_potential/L527_g1_tower_kill/leads/tif_demand_law_reduction/_index|tif_demand_law_reduction]]):
the instrument's success case and L527's supply class had not been shown to
intersect — until W★.

## W★: they intersect

```
block i  =  1^{D_i} 0 (1 0 0)^{m_i},     D_i = ceil(log2(i+2)) + 20,
m_i      =  the LARGEST m >= 0 with 3^{O + D_i + m} >= 2^{N + D_i + 1 + 3m}
```

(`N, O` = length and one-count before block `i`; measured head
`(21,7),(22,9),(22,8),(23,9),(23,9),(23,9)`, tail of the 30k prefix `(29,11)`.
Two independent implementations of this rule agree letter-for-letter — factor
tables identical.)

- **`P_N ≥ 1` at every `N`.** The rule maintains `3^O ≥ 2^N` at boundaries;
  inside a block `log_2P` rises through the run and falls to the boundary
  through the gap, group minima at group ends. Executed at all 30,000 positions
  as `3^{O_k} ≥ 2^k`.
- **Boundary band.** Maximality of `m_i` gives `3^{O+1} < 2^{N+3}`, so
  `β := log_2P ∈ [0, γ)` at every boundary (executed, all boundaries of a
  3,681-block build).
- **Polynomial height.** The in-block peak is at the run's end, and
  `log₂P_peak = β_i + λD_i < γ + λ(log₂(i+2) + 21) < 13.71 + λ·log₂(k+2)`
  at peak position `k ≥ i`; through gaps `P` only falls below its block's
  peak. So at **every** position, `P_k ≤ 2^{14}(k+2)^{3/5}` (executed exactly
  at all 3,681 peaks as `3^{5O} ≤ 2^{70+5k}(k+2)^3`), and with
  `S_n = (1/3)Σ_{ω_k=1}P_k^{−1} ≤ n/3` (each term ≤ 1/3 by `P ≥ 1`), any
  hypothetical realizer `M ≥ 1` admits the nondecreasing envelope
  `Φ_M(n) = 2^{14}(n+2)^{3/5}(M + n/3) + 1 ≥ x_n + 1`.

- **Divergence.** `DIV*` holds: `S_N ≥ (1/3)Σ_{ω_k=1}2^{−14}(k+2)^{−3/5}`, a divergent sum
  (certified lower bound strictly increasing, `1.65 → 2.37` across the 30k
  prefix), so with `P_N ≥ 1`, `P_N(1+S_N) → ∞`. A polynomial upper bound on
  the height is exactly what forces `S_N → ∞`: the polynomial-height branch
  inhabits `DIV*` automatically.
- **`H1`.** Exact criterion: run point `j` of block `i` is pd iff
  `5j ≤ 5D_i − 3D_{i+1} + 6m_i + 2`. (Proof: within a run the score drops by 5
  per step, so a run's maximum is its anchor; anchor scores strictly decrease
  along blocks, `3ΔD ≤ 3 < 2L_i`; a gap `1` never beats the next anchor,
  deficit `6m_i + 5 − 3D_{i+1} < 0`; so the suffix maximum after any run point
  is the next anchor's score. Executed in all 473 fully-reported blocks; no
  gap `1` is ever pd.) Hence
  `min pd depth in block i = ⌈(3D_{i+1} − 6m_i − 2)/5⌉`, whose driver is
  `≥ 3D_i − 6(q_{D_i}+1) − 2 ≥ 0.5196·D_i − 8`, so the min pd depth is
  `≥ 0.104·D_i − 1.6 → ∞`: **`H1(W★)` holds** — at rate
  `≈ 0.104·log_2 i`, so no computable prefix
  exhibits the growth (measured min-pd-depth-by-tenth `[2,2,3,4,4,3,3,3,3,3]`,
  flat). The predicate rests on the criterion plus the `D_i → ∞` schedule,
  never on the prefix.

## The complexity lemma (the gap, closed)

> **LEMMA A (exact rotation model).** With `β_i` the boundary band, `d = D_i`,
> `c_d = λd − 1`, `q_d = ⌊c_d/γ⌋`, `ξ_d = (q_d+1)γ − c_d ∈ (0,γ)`:
> `m_i = ⌊(β_i + c_d)/γ⌋ = q_d + [β_i ≥ ξ_d]` and
> `β_{i+1} = (β_i + c_d) mod γ`. On each constant-`D` stretch
> `I_d = {i : 2^{d−21}−1 ≤ i ≤ 2^{d−20}−2}` the band evolves by the fixed
> rotation `R_d: β ↦ (β+c_d) mod γ`, and the `m`-sequence is its two-arc
> coding.

*Proof.* `log₂` of the greedy inequality is exact (`3^a = 2^b` only at
`a = b = 0`), giving `m_i` = the largest `m` with `β_i + c_d − γm ≥ 0`; the
floor and remainder follow, re-deriving the boundary band. `β_i ∈ [0,γ)` puts
`(β_i+c_d)/γ ∈ [c_d/γ, c_d/γ+1)`, so the floor is `q_d` or `q_d+1`, the latter
iff `β_i ≥ ξ_d`; `ξ_d` is interior since `c_d/γ ∈ Q` would force
`log₂3 = (d+1+3q)/(d+q) ∈ Q`. ∎ (Verified exactly at every block of a
3,681-block build, with `q_d` fixed by the power tests
`2^{3q+d+1} ≤ 3^{d+q}` and `3^{d+q+1} < 2^{d+3q+4}`; `m_i ∈ {q_d, q_d+1}`,
`m_i ≥ 7` throughout.)

> **LEMMA B (cylinder count).** Within one stretch, at most `2ℓ` distinct
> `m`-words of length `ℓ` occur.

*Proof.* The tuple `(m_i,…,m_{i+ℓ−1})` is `q_d + ([R_d^j β_i ≥ ξ_d])_{j<ℓ}`,
constant on each cell of the common refinement of `ℓ` rotated two-arc
left-closed partitions — a partition into left-closed arcs with left endpoints
among the `2ℓ` points `R_d^{−j}(0), R_d^{−j}(ξ_d)`: at most `2ℓ` cells. ∎
(Measured: `ℓ+1`-ish words per stretch — e.g. 9 of length 8 in stretch
`d = 31` — Sturmian-like, under the bound.)

> **LEMMA C (trichotomy).** View W★ as alternating segments `1^{D_i}` and
> `0(100)^{m_i}`. A window of length `K` meeting ≥ 3 segments contains a full
> segment, and the stretch containing that full segment has `d ≤ K + 5` (a
> full run gives `d = D_j ≤ K`; a full gap gives `q_{D_j} ≤ m_j ≤ K/3` hence
> `D_j < 0.81K + 5`). The multi-segment count then sums per-stretch starts
> over the fenced range `d ≤ K + 5`; the window's STARTING block's stretch is
> not bounded (a window can start one symbol before a transition, inside a
> stretch of arbitrarily large `d`) and no such bound is used. For `K ≤ 22`
> every window meets ≤ 2 segments.

> **LEMMA D (local windows).** Windows meeting ≤ 2 segments contribute at most
> `2K + 3` factors over the whole word: `1^K`; ≤ 4 gap-interior patterns (the
> `(100)`-rotations and the leading-`0` prefix, `m` invisible); run→gap
> `1^a·(prefix of 0(100)^∞)` determined by `a ≤ K−1`; gap→run
> `(suffix)·1^{K−ℓ}` determined by `ℓ ≤ K−1` (a length-`ℓ` suffix of
> `0(100)^m` is the length-`ℓ` suffix of `(100)^∞` when `ℓ ≤ 3m`, and the
> whole segment pins `m = (ℓ−1)/3` when `ℓ = 3m+1`).

*(Measured: `p(8) = 17 ≤ 19`, `p(16) = 33 ≤ 35` — near-attained.)*

> **LEMMA E (spanning windows).** (E1) Windows containing a stretch transition:
> ≤ `K` positions per transition; a transition `τ_e` is reachable only for
> `e ≤ K+5` (a window starting before stretch `e` and containing its end
> swallows its `≥ 43·2^{e−21}` letters), so ≤ `K(K−15)` factors. (E2) Windows
> with all covered blocks in one stretch `d ≤ K+5`: the factor is determined by
> the offset in the starting block (≤ `L_max(d)` values) and the `m`-word of
> length `s̄(d) = ⌈K/L_min(d)⌉+1` from it — ≤ `2s̄` values by Lemma B when the
> padded range stays in-stretch, and ≤ `s̄·L_max` further windows in the
> stretch-end boundary layer. With `L_max ≤ 2.2402d+4`, `L_min ≥ 2.2401d−4.13`:
> `#E2(d) ≤ 3s̄L_max ≤ 3.57K + 13.45d + 24`, summing to `≤ 10.30K² + 45K`.

> **THEOREM (complexity lemma).** `p_{W★}(K) ≤ 2K+3` for `K ≤ 22`;
> `p_{W★}(K) ≤ 11.3K² + 32K + 3` for `K ≥ 23`; in particular
> `p_{W★}(K) <= 13 K^2` for every `K ≥ 1`.

(Measured on a 250,000-letter prefix: `p(512) = 8005` against the bound's
`3,405,824` — an upper bound may be loose; the grid check is exact and green.)

## THE KILL: W★ has no nonnegative-integer realizer

> **THEOREM (candidate proof, tier 0, own chain).** No `M ∈ Z_{≥0}` realizes
> W★ under `T`. Equivalently (the cylinder equivalence on the demand-law
> page): W★'s least cylinder representatives are unbounded, and `ν(W★)` has
> infinitely many nonzero binary digits. Since `DIV*(W★) ∧ H1(W★)`, **W★ is a
> candidate-proof instance of TIF\*'s demand on L527's supply class** (the
> rung is this theorem's own: candidate proof, tier 0, own chain — "proved
> instance" is not claimed until the chain's verification cycles warrant it).

*Proof.* `M = 0` realizes only the all-even word. For `M ≥ 1`:
`x_n = P_n(M+S_n) ≥ P_n(1+S_n) → ∞` by `DIV*`, so the orbit's values are
pairwise distinct (a repeat forces eventual periodicity, hence boundedness).
`Φ_M` above is a nondecreasing envelope. `band_to_digit_transfer`'s firing
condition then forces `2^K + 2 ≤ Φ_M(p_{W★}(K))` for every `K ≥ 1`. But at
`K = 130 + 2⌈log₂(M+1)⌉` and `n = 13K² + 130K + 10 ≥ p_{W★}(K)`, the exact
integer comparison

```
2^70 (n+2)^3 (3M+n)^5  <  243 · 2^{5K}
```

holds (executed for `M ∈ {1, 2^{20}, 2^{100}, 2^{1000}}`; in general `2^{5K}`
carries `(M+1)^{10}` against degree ≤ 8 on the left), i.e.
`Φ_M(p_{W★}(K)) < 2^K + 2` — contradiction. ∎

Scope, exactly: this kills **one word**, and shows the transfer's firing class
meets `DIV* ∧ H1`. It does not touch
[[spine_potential/L527_g1_tower_kill/leads/tif_demand_law_reduction/_index|tif_demand_law_reduction]]'s
obstruction (L614's saturation word still defeats this instrument at every
`K`), and it makes no class-level claim. The structural lesson for instrument
design: the firing data here was bought by *structure* — the greedy band is an
exact rotation coding, giving quadratic complexity — not by entropy; this is
precisely the height/complexity composition that `H1` alone cannot furnish
class-uniformly.

## The schedule family: W★ is one member of a continuum

Nothing in the W★ package above is special to the schedule
`D_i = ⌈log₂(i+2)⌉ + 20`. Let `Π` be the class of integer schedules
`D = (D_i)_{i≥0}` with

1. `D_i ≥ 21`, `D_i` nondecreasing, `D_i → ∞`;
2. `D_{i+1} − D_i ∈ {0,1}` for all sufficiently large `i`;
3. `D_i ≤ A log₂(i+2) + B` for some finite `A, B > 0`.

Run the same greedy rule on any `D ∈ Π`: with `N_0 = O_0 = 0`, take
`m_i = max{m ≥ 0 : 3^{O_i+D_i+m} ≥ 2^{N_i+D_i+1+3m}}`, append
`1^{D_i}0(100)^{m_i}`, and update. Call the result `W(D)`.

`Π` contains the explicit two-parameter continuum
`D_i(a,b) = b + ⌈a log₂(i+2)⌉` for `(a,b) ∈ (0,∞)×Z_{≥20}`: at `i = 0`,
`b + ⌈a⌉ ≥ 21`; the schedules are nondecreasing and unbounded for `a > 0`;
`a log₂((i+3)/(i+2)) → 0` with `⌈x+δ⌉ ≤ ⌈x⌉+1` for `δ ≤ 1` gives eventual unit
steps; and `A = a`, `B = b+1` serves clause 3. **`W★ = W(D(1,20))`** — the head
`(21,7),(22,9),(22,8),(23,9),(23,9),(23,9)` above is reproduced letter-for-letter
by the family rule at `(a,b) = (1,20)`.

> **SCHEDULE-FAMILY THEOREM (candidate proof, tier 0, own chain).** For every
> `D ∈ Π`, `W(D)` satisfies `DIV* ∧ H1`, has polynomial height, and has
> ```
> p_{W(D)}(K) <= 256 (K+1)^2       (K >= 1),
> ```
> the constant uniform in `D`. No nonnegative integer realizes `W(D)` under
> `T`; equivalently its least cylinder representatives are unbounded and
> `ν(W(D))` has infinitely many nonzero binary digits.

The height degree `Aλ` and constant `C_B = 2^{γ+λB}`, and the eventual firing
depth, depend on the schedule witnesses `A, B` (and on a hypothetical realizer
`M`); the **argument** does not, and no parameter-uniform firing depth is
claimed — such a claim would be false on the unbounded parameter ray.

**Band and rotation coding.** LEMMA A goes through verbatim with `d = D_i`:
`log₂` of the greedy inequality gives `m_i = ⌊(β_i+c_{D_i})/γ⌋` and
`β_{i+1} = β_i + c_{D_i} − γm_i`, so `β_0 = 0` and `c_d > 0` for `d ≥ 2` give
`0 ≤ β_i < γ` by induction; on a constant-`D` stretch the band evolves by the
fixed rotation `β ↦ (β+c_d) mod γ` with the two-arc coding
`m_i = q_d + [β_i ≥ ξ_d]`, `ξ_d ∈ (0,γ)` interior because `c_d/γ ∈ Q` would
force `log₂3 ∈ Q`. **What changes from W★ is only the stretch geometry**: `Π`
allows arbitrary transition locations, so the stretches are no longer the
dyadic blocks `I_d` of LEMMA A. LEMMA B is unaffected — it bounds the length-`ℓ`
`m`-word count of *one* rotation orbit by `2ℓ`, independently of the stretch's
phase and length — and because `D` is nondecreasing there is exactly one
maximal stretch per depth value.

**Height, `DIV*`, and the pd criterion.** `P_n ≥ 1` at every position
(group ends are the in-block minima: within `100` the three log-heights are
`y+λ`, `y+λ−1`, `y−γ`, and `λ+γ = 2`), the block peak is `2^{β_i}(3/2)^{D_i}`,
and clause 3 with `N_i ≥ i` gives `P_n ≤ C_B(n+2)^{Aλ}` — polynomial height.
Each block start is a one with `P_{N_i} < 2^γ`, contributing `> 1/(3·2^γ)` to
`S_n`, so `S_n → ∞` and `P_n(1+S_n) → ∞`: `DIV*`. The exact power certificates
`3^7 > 2^{11}` and `3^{17} < 2^{27}` give `2d/5 − 2 < m_i < 5d/12 + 1`; with
`B_i = 3D_i − 2s_i` and `h_i = 3D_{i+1} − 6m_i − 2`, on the unit-step tail
`B_i − B_{i+1} = 5D_i − 3D_{i+1} + 6m_i + 2 ≥ 2D_i − 1 + 6m_i > 0`, and
`h_i > D_i/2 − 8 ≥ 2.5` (using `D_i ≥ 21`) exceeds the next anchor's margins
over the first gap-one (`h_i−1`) and the first gap-zero (`h_i`). Since
`A_k = 3v_k − 2k ≤ 3(A log₂(k+2)+B) − 2k → −∞`, every suffix maximum is
attained and the pd predicate is well defined on `W(D)` despite its unbounded
runs. Hence the exact eventual criterion

```
s_i + j  is pd   <=>   5j <= 5 D_i - 3 D_{i+1} + 6 m_i + 2       (0 <= j < D_i),
```

no gap position is pd on the tail, and the least pd depth in block `i` is
`⌈h_i/5⌉ → ∞`: **`H1(W(D))`**. At `m_i = 0` the driver `h_i` degenerates to
`3D_{i+1} − 2`, which is exactly L614's clearance `Q_i` and least pd depth
`⌈Q_i/5⌉` — the family formula generalizes the filed one. The sign-site is the
run identity `v_k = v_2(x_k+1)` (`T(x)+1 = 3(x+1)/2` on the odd branch); the
`3x−1` twin uses `x_k−1` and the two are not identified.

**Uniform quadratic complexity.** View `W(D)` as alternating `U_i = 1^{D_i}`,
`V_i = 0(100)^{m_i}`. Windows meeting `≤ 2` segments contribute `≤ 2K+3`
factors. A window meeting `≥ 3` segments contains a complete middle segment, so
some `D_j ≤ K+5` (a full run gives `D_j ≤ K`; a full gap gives `m_j ≤ (K−1)/3`
and then `D_j < (5/2)(m_j+2) ≤ (5/6)(K+5)`), and `D` nondecreasing puts the
starting block at depth `≤ K+5`. Split:

- *Crossing a transition.* Its pre-depth is `≤ K+5`: if the complete middle
  segment sits at index `≥ t` then `D_t ≤ K+5` by monotonicity; otherwise the
  window swallows all of block `t`, so `D_t ≤ K`. A nondecreasing schedule has
  at most one transition per pre-depth, and a fixed transition lies in `≤ K`
  windows: `≤ K(K+5)`.
- *All covered blocks at one depth `d ≤ K+5`.* `λ < γ` gives `m_i ≤ d`, so
  block lengths lie in `[d+1, 4d+1]` and a length-`K` window meets fewer than
  `ℓ = ⌈K/(d+1)⌉+2` blocks. Name the factor by its offset in its first block
  (`≤ 4d+1` values) together with the length-`ℓ` `m`-word there. **Where the
  stretch ends before `ℓ` symbols are available, extend the fixed-`d` rotation
  hypothetically.** The window lies wholly inside the stretch, so all its
  letters are actual and are determined by the offset and the *actual prefix* of
  the named tuple; the names live in the language of a single infinite `R_d`
  orbit, so LEMMA B still caps them at `2ℓ`. No post-transition letter is ever
  asserted to be the hypothetical continuation. Count
  `2(4d+1)(⌈K/(d+1)⌉+2) ≤ 32K+126`, and summing over `≤ K+5` depths gives
  `(K+5)(32K+126)`.

Hence `p_{W(D)}(K) ≤ 33K² + 293K + 633 ≤ 256(K+1)²`, the last step being
`223K² + 219K − 377 ≥ 65` for `K ≥ 1`. *(This uniform bound is deliberately
weaker at W★ itself than the `13K²` of the complexity lemma above: a
`D`-independent constant costs sharpness. It is not a sharpening of that
lemma.)*

**Exclusion.** `M = 0` realizes only the all-even word, and `W(D)` opens with a
one. For `M ≥ 1`, `x_n = P_n(M+S_n) ≥ P_n(1+S_n) → ∞` by `DIV*`, so the orbit's
values are pairwise distinct; `S_n ≤ n/3` by `P_n ≥ 1`, so
`Φ_M(n) = C_B(n+2)^{Aλ}(M+n/3)+1` is a nondecreasing envelope with
`x_n+1 ≤ Φ_M(n)`. The firing condition of
[[spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision/_index|height_complexity_collision]]
then forces `2^K + 2 ≤ Φ_M(p_{W(D)}(K))` for every `K ≥ 1`, whose right side is
polynomial in `K` against an exponential left side — contradiction at large `K`,
for every `D ∈ Π`, with only the firing depth depending on `A, B, M`. The
cylinder equivalence of
[[spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/_index|dual_completion_demand_law]]
converts this to the tape statement; **no converse "rational tape ⟹ eventually
periodic" is used.**

**Coverage, and the residual, exactly.** The subfamily `W_{a,b} = W(D(a,b))` is
injectively parameterized: if `a < a'` then for large `i`
`(a'−a)log₂(i+2) > 1 + |b−b'|`, so the schedules differ; if `a = a'` and
`b ≠ b'` they differ everywhere; and the schedule is read off the word as the
ordered list of maximal runs of at least two ones (the gap ones are isolated).
So the family has cardinality continuum, and for each fixed `b ≥ 20` the whole
positive `a`-ray is killed. **Cardinality is the weakest coverage measure
available here** — the full `DIV* ∧ H1` class is also of cardinality continuum —
so the load-bearing statement is the structural one: the theorem kills every
greedy rotation-coded tape whose long-run schedule lies in `Π`, at all phase
histories those schedules induce and all eventual unit-step transition
locations.

It does **not** cover all quadratic-complexity words or all of `DIV* ∧ H1`. At
`a = 0` run depths are bounded and `H1` fails. L614's saturation word has
linearly growing depths (violating clause 3), single-zero gaps (so it is not of
the greedy form at all), and exponential height; this theorem does not touch
it, and its reverse-firing behavior at every `K`, if retained, needs its own
direct proof — the corrected cap law does not supply it. Genuine memberwise
exponential lower bounds (height and complexity) localize possible firing to
finitely many `K` (`K < K_0`, the corrected cap law's eventual finite
localization); they do not place positive-entropy / exponential-height words
outside at every `K`. **No L527 map-gap
closure, no class-density statement, and no "reduction" label is claimed** — the
fourth-lane identification stays an equivalent formulation.

**Where the kill step actually comes from.** The exclusion paragraph above is
an instance of a general fence — any `DIV*` word of polynomial positional
height and subexponential complexity has no nonnegative-integer realizer —
filed as
[[spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/_index|positional_height_complexity_fence]].
What is proper to this section is §§ band → `DIV*` → `H1` → complexity: the
proof that `W(D)` *lies in* that fence's hypothesis.
