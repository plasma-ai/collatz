---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch
desc: |
  Two candidate compositions on the band-locked corner subface.
  (I) A gap-one depth-{1,2} word band-locked at target 1 < c < c_*
  (exact c_* enclosure) tails no divergent positive orbit:
  escape-time factor floor 2^{N/c-O(1)} vs the balance-forced
  binomial cap at rate H2(gamma)/(2+gamma). (II) The greedy member
  has polynomial complexity at EVERY c (Matveev), so the greedy
  family dies at every target (c <= 1 via FLOOR). Repaired per the
  cycle verdict (evidence/verify/); not a closure of L528.
tags: []
sources: []
status: open
created: 2026-07-30T15:10:00Z
updated: 2026-10-07T22:47:23Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/evidence/_index|evidence/]]: Legs for the band pinch route: the band probe (greedy c=2
certification to 60,000 anchors, window balance law (planted
mutation), Theorem-A injectivity (firing tau+1 mutation), x0=27
control, T-word complexities), the h_0/c_* rational enclosure,
and the block parser (exhaustive, firing 3-letter mutation) —
exact arithmetic; and the greedy floor normal form and
rotation-language stabilization, a finite high-precision
diagnostic (firing wrong-slope mutation). main.py runs all four
(~15 s) and requires exit 0, which it does not reach while the band
probe's recomputed anchor counts at 32/64/128 differ from the record.

***

**Route, tier 0 (author-recorded).** The two compositions below are
**candidate proofs carrying a completed independent fresh-context
verification cycle** —
the verdict of record (`evidence/verify/`) is REFUTED-AS-STATED at the
frozen pin on three sentences (the c-uniform `O_c(N)` ramp count, the
rotation-language equality, the exact-arithmetic evidence descriptor),
with the repaired per-word pinch and the greedy all-target exclusion
surviving the same pass; the compositions below carry the repaired
forms, and the retained verdict stands as recorded (see Present standing
below). Consumed rows are read at their live tiers and never
strengthened: [[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1)
(tier 0), [[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i)
(tier 1), and two tier-0 leads on this shelf —
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]]
(the mantissa telescope, the growth band, the FLOOR summability
obstruction, and the greedy band family itself) and
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]]
(the escape-time factor floor in its constant-free form). Nothing here
closes L528.

## The subface and the repaired statement

Conventions: `T(x) = (3x+1)/2` at odd `x`, `x/2` at even (the shared tools
package fixes the definitions); `λ = log₂3`, `γ = (2−λ)/(λ−1) ∈ (0,1)`,
`H₂(u) = −u log₂u − (1−u)log₂(1−u)`, `h₀ = H₂(γ)/(2+γ)`. An infinite
gap-one anchor word has `(d_j, g_j) ∈ {(1,1),(2,1)}` and ledger exponent
`ρ_j = (λ−1)D_j − E_j` with `D_j = Σ_{i<j} d_i`, `E_j = j`. The word is
**band-locked at target `c`** when `|ρ_j − c·log₂(j+2)| < 1` for all
`j ≥ J` (the family
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]]
files, whose convergent-ledger corner survives at exactly `c > 1` and
whose near-critical member is witnessed at `c = 2`).

> **(I) Band pinch (candidate).** If a band-locked gap-one depth-{1,2}
> word with `1 < c < c_* := (2+γ)/H₂(γ)` is the tail word of a positive
> divergent shortcut orbit, then its parity-word factor complexity
> satisfies both `limsup log₂p(N)/N ≥ 1/c` and
> `limsup log₂p(N)/N ≤ h₀` — contradictory exactly when `c < c_*`.
> Exact rational enclosure (evidence): `0.3208518 < h₀ < 0.3208520`,
> `3.11670 < c_* < 3.11671`; the canonical `c = 2` word lies strictly
> inside the excluded range.

> **(II) Greedy all-target corollary (candidate).** The greedy member of
> every band (the threshold word of the family's own greedy rule) has
> factor complexity `O_c(N^{κ+2})` — entropy zero — at **every** target
> `c > 0`. Hence no greedy band word is realized by a divergent positive
> orbit at any target: `c > 1` by (I)'s floor against entropy zero,
> `0 < c ≤ 1` by the FLOOR summability obstruction carried on
> `floor_forced_word_law` ((BAND) makes `Σ_j 2^{−ρ_j}` divergent while a
> divergent positive realization forces it to converge).

The full candidate derivation, with the adversarial checks run against it,
is inlined below; the executable legs live in `evidence/` and run from
this directory (the band-probe failure recorded on 2026-10-02 is below).

## Chain (I): the band pinch, link by link

1. HELD — `floor_forced_word_law`'s exact mantissa telescope (tier 0,
   author-recorded; conditional on its own filed growth band). At anchor
   `j` write `x_{r_j}+1 = 2^{d_j}m_j` with `m_j` odd; `g_j = 1` gives
   `2^{1+d_{j+1}}m_{j+1} = 3^{d_j}m_j + 1` exactly, and induction gives
   `m_n = (3^{D_n}/2^{H_n})(m_0 + S_n)` with
   `S_n = Σ_{k<n} 2^{H_k}/3^{D_{k+1}}` and `3^{D_n}/2^{H_n} =
   2^{ρ_n+d_0−d_n}`. Under (BAND) with `c > 1` the summand of `S_n` is
   `O((k+2)^{−c})`, so `S_n < S_∞ < ∞`, and the anchor value obeys
   `x_{r_n}+1 = 2^{ρ_n+d_0}(m_0+S_n) ≤ 2^{d_0+1}(m_0+S_∞)(n+2)^c`. Block
   interiors multiply `x+1` by at most `9/4` and `r_n − r_0 ∈ [2n, 3n]`,
   so absorbing the finite prefix: **`x_t + 1 ≤ C(t+2)^c` for all `t`**
   — the polynomial height cap. The link supplies the escape-time floor's
   exponent.
2. HELD — [[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1)
   (tier 0) + [[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i)
   (tier 1): the escape-time factor floor, in the constant-free form
   carried on
   [[research/spine_potential/g2_prime_top_density_kill_l528/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]]
   (tier 0). On a divergent positive orbit all states are distinct
   (L29(i) via the orbit inclusion); two equal length-`N` factors at
   `s < t < τ(N) := min{t : x_t+1 > 2^N}` would give `x_s ≡ x_t
   (mod 2^N)` (L260(T1)) and `2^N ≤ |x_t − x_s| < 2^N` — impossible. So
   `p(N) ≥ τ(N)`, and with link 1's cap, `τ(N) ≥ (2^N/C)^{1/c} − 2`:
   **`limsup log₂p(N)/N ≥ liminf log₂τ(N)/N ≥ 1/c`**. (More generally
   the pinch reads `h·c_orb ≥ 1` for the polynomial upper exponent
   `c_orb` of any realizing orbit.)
3. HELD — the band's exact window balance (tier 0, this entry's
   candidate Lemma 3; evidence leg with planted mutation). For an anchor
   window `[j, j+ℓ)` with `K` depth-two letters,
   `ρ_{j+ℓ} − ρ_j = (λ−1)(K − γℓ)` exactly; for `j ≥ max(J, ℓ)` the band
   gives `|K − γℓ| < B_c := (2+c)/(λ−1)`. The start condition
   `j ≥ max(J, ℓ)` is load-bearing (the probe found and repaired its
   omission — earlier windows meet the finite ramp and are counted
   separately in link 4, never fed into the balance law).
4. HELD — the binomial counting cap (tier 0, this entry's candidate
   Lemma 4; parser leg exhaustive at its bounds with firing three-letter
   mutation). A length-`N` parity factor decomposes into two boundary
   fragments of length ≤ 2 each plus a run of complete code blocks over
   an anchor word of length `ℓ` with `K` depth-two letters,
   `N − 4 ≤ 2ℓ + K ≤ N`. Ramp-window factors contribute `O_{c,J}(N)` —
   onset-dependent, per-word `O_w(N)`; the c-uniform `O_c(N)` count is
   REFUTED by an exact de Bruijn counterexample family
   (`evidence/verify/`) — and every remaining factor has
   `|K − γℓ| < B_c` and `ℓ = N/(2+γ) + O_c(1)`, so
   `p(N) ≤ O_{c,J}(N) + O_c(1)·max binom(ℓ, K) ≤
   2^{H₂(γ)N/(2+γ) + O_{c,J}(log N)}`: **`limsup log₂p(N)/N ≤ h₀`**,
   per word. The boundary-code constant is an unspecified absolute
   constant — no brittle prefactor is claimed.
5. HELD — the exact constant enclosure (evidence leg, 120-term rational
   atanh series with certified remainder, `Fraction` comparisons):
   `1/c > h₀ ⟺ c < c_*`, with `3.11670 < c_* < 3.11671` and `1/2 > h₀`
   for the canonical `c = 2` word. Links 1–5 compose to (I).
6. VERIFICATION STANDING — the completed independent fresh-context
   audit of links 1–5 **as one statement** is recorded at
   `evidence/verify/`. The two named seams were attacked there: link 1's
   imported
   telescope against the T-clock (each hop has length `d_j + 1 ∈
   {2,3}`; the exact block code, not a mean length, performs the
   transfer) is re-derived surviving, and link 4's quantifiers are
   REFUTED at the c-uniform ramp count (exact de Bruijn counterexample
   family) with the repaired per-word form, carried in link 4,
   surviving the same pass. The retained verdict stands as recorded;
   (I) keeps its candidate standing. This is a verification qualification,
   not an additional mathematical link.

## Chain (II): the greedy all-target corollary, link by link

1. HELD — the greedy floor-difference normal form (tier 0, this entry's
   candidate; evidence leg, 59,925 exact identities, minimum 100-digit
   diagnostic margin `3.71·10⁻⁶`). Past the first band crossing, with
   `α = 2λ−3`, `L = λ−1`, `s = α/L`, the greedy depth-one indicator is
   exactly `a_n = ⌊F_n⌋ − ⌊F_{n−1}⌋` for
   `F_n = η + sn − (c/L)log₂(J+n+2)` — a logarithmically perturbed
   irrational rotation with slope `s`.
2. HELD — Matveev's explicit lower bound for rational linear forms in
   `log 2, log 3` (published import, consumed only through its
   fixed-(2,3) corollary: there are `C₀, κ > 0` with
   `|A log 2 + B log 3| ≥ C₀ max(|A|,|B|)^{−κ}` for integers `A, B` not
   both zero; nonvanishing by unique factorization). Source: E. M.
   Matveev, Izv. Math. 64 (2000), 1217–1269, Corollary 2.3. Applied to
   `ms − p`: **the rotation slope `s` has finite Diophantine type**,
   `‖ms‖ ≥ C₁m^{−κ}`.
3. HELD — the labeled-boundary order lemma (tier 0, this entry's
   candidate; evidence leg checks the predicted late rotation languages
   at `ℓ ∈ {4,…,24}` with a firing wrong-slope mutation). A
   length-`ℓ` greedy factor starting at `n` is determined by floors of
   the rotation perturbed by `δ_{n,r} ≤ C₂ℓ/n`; the unperturbed
   labeled circle points have pairwise spacing `≥ C₁ℓ^{−κ}`, so for
   `n ≥ C₃ℓ^{κ+1}` no boundary crosses another and the factor set
   is contained in the `(ℓ+1)`-word rotation language (containment
   suffices for the count that follows). Early starts contribute
   one factor apiece: `p_a(ℓ) = O_c(ℓ^{κ+1})`, and the non-erasing code
   `1 ↦ 10, 2 ↦ 110` preserves this: **`p_y(N) = O_c(N^{κ+2})`, entropy
   zero, at every target `c > 0`**.
4. HELD — composition with chain (I) links 1–2 for `c > 1` (entropy
   zero contradicts the `1/c` floor), and with the FLOOR summability
   obstruction carried on `floor_forced_word_law` for `0 < c ≤ 1`
   ((BAND) at `c ≤ 1` makes `Σ 2^{−ρ_j}` diverge; a divergent positive
   realization forces convergence). **The greedy family dies at every
   target.**
5. VERIFICATION STANDING — the completed fresh-context audit of link 3
   (the boundary-order argument) and of the Matveev specialization in
   link 2 is recorded at `evidence/verify/`: the printed "equals" is
   REFUTED — the
   boundary-order argument delivers containment, the repaired form
   carried in link 3 — and the Matveev quotation is checked faithful
   against the primary source in the same non-author pass. The retained
   verdict stands as recorded; the composition keeps its candidate standing.

## The audit contacts (stated for the auditor)

- **The height/Liouville zero-margin fence**
  ([[research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law/_index|dual_completion_demand_law]]):
  any instrument bounding the SIZE of `I_N = m_0P_N + C_N = Q_Nm_N` has
  zero margin — `I_N/2^{H_N} = m_N ≥ 1` is the integrality of `m_N`
  itself, and that fence explicitly runs for every member of the `c > 1`
  band family. **Why this route evades it:** neither composition bounds
  `I_N` or any height. Chain (I) counts distinct residues — it consumes
  the state-distinctness datum L29(i) through the cylinder bijection
  L260(T1) and constrains the WORD's factor count; chain (II) constrains
  the greedy word's factor count with no orbit quantity at all. This is
  exactly the instrument shape the fence's own closing line demands ("must
  constrain which positive odd integers occur, never the size of I_N"),
  read at word granularity.
- **The exponential-upper-bound fence**
  ([[research/spine_potential/g2_prime_top_density_kill_l528/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]],
  "what is not claimed"): that page records that its floor becomes a
  contradiction only against an upper bound `p_w(N) < N/G`, and that all
  available factor-complexity upper bounds are exponential and do not
  bite. **This route's two caps are precisely the missing-ingredient
  shape** — the binomial cap at rate `h₀ < 1/c` on the band subface, and
  the polynomial greedy cap at every `c` — so this contact is the
  subject for focused review: if either cap's derivation (chain (I) link 4;
  chain (II) links 2–3) has a quantifier hole, the route collapses back
  onto the fence.
- **The uniformity fence:** the constants in the ramp and parser
  bounds (chain (I) links 3–4: `B_c`, the `O_{c,J}(N)` ramp count, the
  `O_c(1)` pair count) are `c`-dependent, and the ramp count is
  onset-dependent besides. The route is pointwise in each fixed `c`,
  not a single uniform assertion over `1 < c < c_*`; no statement here
  is uniform in `c`.
- **The twin answer:** the conclusions are divergence-only — cycles are
  not divergent. Known plus- and minus-side periodic cores fail chain
  (I) link 2's distinctness hypothesis outright, so nothing here falsely
  excludes them; the [[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]]
  (tier 1) ghost does not inherit the cylinder bijection (it has no
  mantissa stream — L29(i)-distinctness at 2-adic granularity is exactly
  the input the ghost lacks); and the `+1` enters at the anchor
  completion `x+1 = 2^dm` and the positive carry `+1` in
  `2^{1+d_{j+1}}m_{j+1} = 3^{d_j}m_j + 1`, both of which the twin
  negates.

## What this gives, and what it does not

If the candidate arguments hold, the moved corner's entire named enemy
family below
`c_*` dies: the canonical `c = 2` witness, the near-critical family, and
every greedy band word at every target — the first aperiodic-word
exclusions in the corner, reducing the corner to high-entropy band words
only. What remains open — the successor face — is
**`{c ≥ c_*, h_w ≥ 1/c}`** (high-entropy band words), all non-band words,
and the shell's strictly weaker bounded-depth pd-subsequence hypothesis
(this route's depth-{1,2} gap-one grammar is the all-depths-bounded face,
not L528's). No closure of L528 is claimed by these family conclusions.

Scope repairs carried from the probe record (each is part of the
statement): the window balance law starts at `j ≥ max(J, ℓ)`; the factor
complexities certified in evidence are the T-word's
(`p(8..128) = 9, 26, 91, 309, 1136`), not the anchor word's — finite
measurements support nothing asymptotic here; the `c ≤ 1` range is NOT
reached by the pinch itself (the mantissa partial sum can raise the
height cap to essentially linear at `c ≤ 1`) and routes through FLOOR
summability instead; the boundary-code prefactor is an unspecified
absolute constant.

## Verification record and scope seams

The independent fresh-context audit covered chain (I) links 1–5 as one
statement (the telescope/T-clock seam and the counting quantifiers), and
chain (II)'s boundary-order lemma with its Matveev specialization. The
first independent verification cycle's verdict of record is at
`evidence/verify/`, and its probe FIRED — the de Bruijn family gives band words whose ramp-window
factors are NOT c-uniformly
`O(N)` — so the compositions above carry the repaired per-word forms;
the enclosure of `c_*` is independently reproduced in the same pass.
The evidence driver (`evidence/main.py`, exit 0 = green, ~15 s) is the
re-certification of every finite leg from this directory.

**2026-10-02.** The driver failed at the band probe: the survey fixture
that `band_probe.py` recomputes gave anchor counts 213, 654 and 1623 at
32, 64 and 128 against the recorded 215, 688 and 1832 (the counts at 8
and 16 agree). The leg fails until the route's owner resolves the
discrepancy, which is open; the program is unchanged.

## Present standing

This route sits on the ladder at the pincer's flank: candidate proofs
with runnable exact-arithmetic legs, consumed rows read at live tiers, no
closure claimed. **Flag carried on chain (I):** the chain carries an
independent fresh-context refutation-as-stated report; the chain's links
are consumed here at candidate rung with that flag carried. Explicit
provisional use retains these qualifications. The named review seams
remain available; reuse does not itself trigger an audit.

**Composition contact, refuted as a source of new kill content.**
The dictionary is exact: this page's `γ = (2−λ)/(λ−1)` IS the
per-hop depth-2 density floor `p*` of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]]
— the same formula, the same per-hop depth-two density coordinate
`p = K/n`, the same counting convention (machine-checked
symbolically and numerically, with a fired per-total-depth mutation
tooth). But the two instruments face the SAME way, and no two-sided
pinch exists: `h(q) = H₂(q)/(2+q)` is strictly decreasing on
`[γ, 1)` — closed form `h′(q) = log₂((1−q)³/q²)/(2+q)² < 0` for
`q ≥ 1/2`, with `γ > 1/2 ⟺ 2⁵ > 27 = 3³` (theorem-grade brick) —
and band locking already pins `q = γ` on the common scope, so chain
(I) alone already excludes every fixed `1 < c < c_*`; the budget
floor (M2) gives only `p ≥ γ − o(1)`, which is COMPATIBLE with that
balance, not opposed. No extension of the constant-2 kill and no
progress on the density target (H) follows from composing them. At
`c = c_*` the exponents tie (`h(γ) = 1/c_*`) and (M1)'s mean-one
carrier inventory does not imply pathwise strictness on an adaptive
path — that tie is its own successor question, out of scope here.
The composition verdict is candidate rung: its scope-intersection
and cap-direction legs still lack independent verification, and its
scope lemma consumes
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/_index|band_to_digit_transfer]](E)
whose pullback-sign qualifier is undischarged. Reopen only if an
all-odd-specific uniform-window complexity cap is proved, or the
critical-band prefactor statement `p_w(N) = o(2^{h₀N})` at
`c = c_*` lands.
