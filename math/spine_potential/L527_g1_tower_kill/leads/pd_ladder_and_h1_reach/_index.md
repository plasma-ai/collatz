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
  at candidate-proof rung. Tier 0.
tags: []
sources: []
status: open
created: 2026-07-30T18:45:00Z
updated: 2026-07-30T18:45:59Z
---

# spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/pd_ladder_and_h1_reach/evidence/_index|evidence/]]: Two independent exact-integer drivers for the pd ladder and the
W-star package: the ladder's two inequalities as integer comparisons
at every consecutive pd pair on four words to 30,000 letters, W-star
built from its greedy rule (boundary band, P_k >= 1, peak envelope,
DIV* certified lower bound, exact per-block pd criterion, cylinder
representatives by running T); and an independent implementation
with exact q_d power tests, the peak envelope at every peak, the
in-stretch cylinder bound, factor counts to K = 512 on a
250,000-letter prefix, and the exclusion arithmetic at four seeds to
2^1000. Cross-pinned on the 30k factor table. Exit 0 = green.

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
A_k <= 3 log2(M+1) - (2 - 3 log2(3/2)) k = 3 log2(M+1) - 0.2450... k.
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
> segment, and then its starting block's stretch has `d ≤ K + 5` (`D` is
> nondecreasing; a full run gives `d ≤ D_j ≤ K`, a full gap gives
> `q_{D_j} ≤ m_j ≤ K/3` hence `D_j < 0.81K + 5`). For `K ≤ 22` every window
> meets ≤ 2 segments.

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
> proved instance of TIF\*'s demand on L527's supply class**.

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
