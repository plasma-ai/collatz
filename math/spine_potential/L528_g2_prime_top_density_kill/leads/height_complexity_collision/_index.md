---
name: spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision
desc: |
  Lead: one inequality -- 2^K + 2 <= Phi(p_w(K)) -- is the whole
  height/complexity collision on a distinct-value positive T-orbit,
  subsuming the escape-time floor, its 1.7095 slope corollary, and
  repetition rigidity. Conditional on the stated band/cylinder fragments,
  its exclusion law kills floor_forced_word_law's near-critical greedy
  witness and the theta-bracket middle row below
  theta* = (sqrt(13)-3)/2. The corrected cap law gives only eventual
  finite localization under memberwise exponential hypotheses; it does
  not fence off the post-FLOOR residual. Tier 0.
tags: []
sources: []
status: open
created: 2026-07-30T15:20:00Z
updated: 2026-07-30T23:23:46Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision

[[spine_potential/L528_g2_prime_top_density_kill/leads/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision/evidence/_index|evidence/]]: Exact-integer evidence for the height/complexity collision lead. main.py
(no arguments, exits 0 = green): the greedy word from its threshold
rule, formula (11) agreement, band/strip/carry, the cylinder tower
walked on T itself, factor counts against the O(q^4) bound, four
c = 2 collision certificates, three c-family certificates, the
firing condition on real orbit data, corrected CAP mutations, the
bounded-complexity periodic-member control, and one finite
high-complexity prefix. The firing leg includes the named false
equal-factor red input `(1,2,1)`. middle_row_checks.py (writes its report to the
output directory named by its first argument; run with a scratch
path) and mutation_controls.py: the theta = 1/4 bracket word
generated exactly, strip, corner membership, four collision
certificates, six mutation controls. Stdlib only; every verdict an
integer or Fraction comparison.

***

**Lead, tier 0 (author-recorded).** Rungs, per clause: the firing condition,
the exclusion law, the corrected cap law, the `O(q^4)` factor bound, and the
greedy kill
are **candidate proofs awaiting adversarial audit**; every certificate table
is **computational evidence** at exactly its stated range; the trichotomy
reading is **prose judgment**, labelled where it appears. No tier is
asserted; nothing here has been through an independent pass.

Conventions: `T(x) = (3x+1)/2` at odd `x`, `x/2` at even. `w` is the shortcut
parity word read before each step, `p_w(K)` its subword complexity. For a
gap-one anchor schedule, `d_j ∈ {1,2}`, `g_j = 1`, `D_j = Σ_{i<j}d_i`,
`H_j = Σ_{i<j}(1+d_{i+1})`, `P_j = 3^{D_j}`, `Q_j = 2^{H_j}`, anchor values
`x_{r_j} + 1 = 2^{d_j}m_j`, and `α = log₂3 − 1`, `κ = 1/α`,
`λ = log₂(3/2)`.

## The firing condition

> **Firing condition.** Let `x_0` be a positive integer whose `T`-orbit
> `(x_n)` has pairwise distinct values and parity word `w`, and let `Φ` be
> nondecreasing with `x_n + 1 ≤ Φ(n)` for every `n`. Then
> ```
> 2^K + 2 <= Phi(p_w(K))        for every K >= 1.
> ```

**Proof.** Fix `K` and put `P = p_w(K) ≤ 2^K`. Among the `P+1` positions
`0,…,P` two, `i < j`, carry the same length-`K` factor of `w`. Parity
words of length `K` correspond bijectively to residues mod `2^K`
([[wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1), tier 2), so
`2^K | x_j − x_i`. Distinctness gives `x_j ≠ x_i`, hence
`2^K ≤ |x_j − x_i| ≤ max(x_i,x_j) − 1 = max(x_i+1, x_j+1) − 2 ≤ Φ(j) − 2
≤ Φ(P) − 2`. ∎

> **Exclusion law.** If for *some* `K` a word `w` and a nondecreasing envelope
> `Φ` satisfy `2^K + 2 > Φ(p_w(K))`, then no positive integer with pairwise
> distinct `T`-orbit obeying `Φ` realizes `w`.

**What this is, and what it is not (cite, do not re-mint).** The mechanism is
already filed and is not new here. Setting `Φ(n) = 2^K` for `n < τ(K)`
recovers
[[spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]]'s
**Theorem A** (`p_w(K) ≥ τ(K)`); setting `Φ(n) = (x_0+1)2^{αn}` recovers its
**Corollary A1**, `p_w(K) > κ(K − log₂(x_0+1))`, the published `1.7095`
slope that page records from its source registry (Dubickas' lower bound for
the complexity of Collatz words encoding divergent trajectories); taking the
two equal factors to be consecutive block copies recovers
[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/_index|repetition_length_rigidity]]'s
law at `K = L(j−1)`. What this page adds is that **all three are one
inequality**, and the two consequences below. “Exact” here identifies this
particular collision test; it is not a maximality claim about every possible
height/complexity instrument.

## Conditional exclusion of the greedy witness word

The near-critical witness of
`floor_forced_word_law` is the gap-one depth word
with `d_j = 2` for `j < 74` and thereafter `d_j = 2` iff `ρ_j < τ_j`,
`ρ_j = λD_j − j`, `τ_j = 2log₂(j+2)`. The argument below consumes only the
explicit tier-0 fragments consisting of this greedy rule, the exact cylinder
tower, and the band
`|ρ_j − τ_j| < 1` for `j ≥ 74`, hence
`(j+2)²/2 < P_j/Q_j < 4(j+2)²`, and states its own remaining obligation:
realization is equivalent to boundedness of the least cylinder
representatives `(r_N)`, with "nothing here proves `(r_N)` unbounded".

> **Conditional greedy seed escape.** Assuming those explicit fragments,
> `sup_N r_N = sup_N r̄_N = ∞`. Equivalently the
> word's unique point `m_* ∈ Z_2` is not a positive integer, and the
> witness word has no positive-integer realization.

Three ingredients, in order.

**(a) The height envelope.** With `S_N = Σ_{k<N}2^{H_k}/3^{D_{k+1}}` one has
`m_N = (P_N/Q_N)(m_0 + S_N)` and `0 < S_∞ < 2` (pre-seam the geometric sum
`Σ_{k<74}2^{3k}/3^{2k+2} = 1 − (8/9)^{74} < 1`; post-seam the band's lower
half gives each term `< 2/[3(k+2)²]`, tail `< 2/225`). So a hypothetical
positive realizer `M` gives, for every anchor `j ≥ 74`,
`0 < x_{r_j} < 16(M+2)(j+2)²`, and in parity-position coordinates
(anchor `j` sits at position `≥ 2j`; in-block values are `≤ 3^{d_j}m_j`)
`Φ(n) = 40(M+2)(n+4)²`.

**(b) The factor-complexity upper bound — the one genuinely new ingredient.**
Write `β = log₂(4/3)`, `F(x) = (βx + 2log₂(x+2))/λ = θx + κ'log(x+2)` with
`θ = β/λ` and `κ' = 2/log(3/2) < 6`. Then, for `j ≥ 74`,

```
1{d_j = 2} = ceil F(j) - ceil F(j-1).
```

*Proof.* `D_j = j + a_j` with `a_j = #{i<j : d_i = 2}`, so the greedy rule
reads `d_j = 2 ⟺ a_j < F(j)`. The base certificates `2^219·75² > 3^146` and
`2^220·75² < 3^147` give `73 < F(73) < 74`, so `a_74 = 74 = ⌈F(73)⌉`; the
seam certificate `8·76² < 9·75²` with monotonicity of
`2log₂((j+2)/(j+1))` gives `0 < F(j) − F(j−1) < 1` for `j ≥ 74`; induction
on the two cases `⌈F(j−1)⌉ < F(j)` and `⌈F(j−1)⌉ ≥ F(j)` yields
`a_j = ⌈F(j−1)⌉`. ∎

> **Factor bound.** The number of distinct length-`q` depth factors at
> starts `n ≥ 74` is at most
> ```
> C_q = (q+2)(binom(q+1,2)(6q+2) + 1) = O(q^4).
> ```

*Proof.* Put `x = n−1 ≥ 73`, `G_i(x) = F(x+i) − F(x)`,
`ε(x) = ⌈F(x)⌉ − F(x) ∈ [0,1)`. Then
`⌈F(x+i)⌉ − ⌈F(x)⌉ = ⌈G_i(x) − ε(x)⌉ = ⌊G_i(x)⌋ + 1{{G_i(x)} > ε(x)}`, so
the factor at `x` is determined by the integer-part vector `(⌊G_i(x)⌋)_{i≤q}`
together with the rank of `ε(x)` among the fractional parts
`({G_i(x)})_{i≤q}` — at most `q+2` cuts. Both data change only where some
`G_j − G_i ∈ Z` for `0 ≤ i < j ≤ q` (the pairs with `i = 0` are exactly the
integer-part changes, since `G_0 ≡ 0`). Each such difference
`θ(j−i) + κ'log((x+j+2)/(x+i+2))` is strictly decreasing on `x ≥ 73` with
total variation `κ'log((75+j)/(75+i)) ≤ κ'log(1+q/75) < 6q`, so meets at most
`6q+2` integers. Hence at most `K_q = binom(q+1,2)(6q+2)` critical points,
so at most `K_q + 1` regions, so at most `(q+2)(K_q+1)` factors. ∎

A length-`N` **parity** factor is fixed by its offset in its opening block
(`≤ 3` values) and the depth factor of the `≤ ⌈N/2⌉+1` blocks it meets, so
`p_w(N) ≤ 3·C_{⌈N/2⌉+1} = O(N^4)` as well.

**(c) Firing.** The word is not eventually periodic: a period of length `p`
and depth sum `D` shifts `ρ` by the nonzero constant `log₂(3^D/2^{D+p})`
(nonzero by unique factorization), hence linearly, against
`ρ_j = τ_j + O(1) = O(log j)`. An orbit revisit would make it periodic, so a
positive realizer has pairwise distinct values. Now `Φ(p_w(K))` is polynomial
in `K` while `2^K` is exponential, so the firing condition fails for large
`K`: no realizer. Since realization is equivalent to boundedness of `(r_N)`
by the explicit cylinder equivalence and `(r_N)` is nondecreasing,
`sup_N r_N = ∞`; and `r̄_N = [m_*]_{Q_N}` bounded would make `m_*` a positive
odd integer, already excluded. ∎

**Why the band is load-bearing.** Corollary A1 alone does **not** kill this
word: its parity complexity grows at slope ≈ 3.3 (`p_w(39) = 129`, measured),
above `κ = 1.7095`, so the floor `2^{K − αp_w(K)}` is vacuous. The quadratic
envelope is what makes the mechanism fire, and with `Φ(n) = 40(M+2)(n+4)²`
the inequality at `K = 39` already forces `M > 7.8·10^5`, growing like
`2^K/K²`.

**Effective finite-depth form.** For `q ≥ 1`, take the first equal pair
`s < t` of length-`q` depth factors among starts `74,…,74+C_q`, put
`p = t−s`, `D = Σ_{i∈[s,t)}d_i`, `A = 3^D`, `B₀ = 2^{D+p}` (`A ≠ B₀`), and

```
k = min{k>=1 : A^k (s+2)^2 >= 4 B_0^k (s+kp+2)^2}   if A > B_0,
    min{k>=1 : B_0^k >= 4 A^k}                      if A < B_0.
```

Equal anchor values at `s,t` would force `p`-periodicity through `kp`
anchors, whence `|k log₂(A/B₀) − 2log₂((s+kp+2)/(s+2))| < 2` from the strip
`|ρ − τ| < 1` at the two endpoints — contradicted by the choice of `k`. So at
prefix depth `N_q = t + max(q,kp) + 1` the anchor values at `s,t` are
distinct and congruent modulo `2^ℓ`, `ℓ = Σ_{i∈[s,s+q)}(d_i+1) ≥ 2q`, giving
`r_{N_q} > 2^ℓ/(16(t+2)²) − 2`. For an input bound `R`,
`q_R = min{q : 2^{2q} > 16(R+2)(C_q+76)²}` and `N(R) = N_{q_R}` satisfy
`r_{N(R)} > R`. All comparisons are integer comparisons.

Certificates (computational evidence, at exactly these ranges):

| `q` | equal starts `(s,t)` | anchor period | `ℓ` | prefix depth | certified floor | least seed |
|---|---|---|---|---|---|---|
| 16 | (74, 91) | 17 | 44 | 117 | 27 bits | 338 bits |
| 64 | (236, 247) | 11 | 175 | 323 | 156 bits | 903 bits |
| 128 | (649, 730) | 81 | 348 | 870 | 325 bits | 2390 bits |
| 256 | (952, 1137) | 185 | 695 | 1450 | 671 bits | 3962 bits |

The explicit `q_R` search gives `q_{2^64} = 60`, `q_{2^1024} = 553`,
`q_{2^16297} = 8205` — evaluations of a deliberately loose construction, not
claims that its pigeonhole range was enumerated.

## The family, and where its constants are not uniform

Conditionally on the explicit tier-0 band lemma, the same proof covers the
whole fixed-target greedy family of `floor_forced_word_law`: for fixed `c > 1`
replace `τ_j` by `c log₂(j+2)`. The lemma gives, past a finite seam,
`(j+2)^c/2 < P_j/Q_j < 4(j+2)^c`; the carry series converges because
`2^{H_j}/3^{D_{j+1}} < 2/[3(j+2)^c]`; and the rounding function has the same
shape with `κ' = c/log(3/2)`, so only the constant in the total-variation
step changes. Certificates:

| `c` | seam `J` | strip failures | `q=64` pair | `ℓ` | certified floor |
|---|---|---|---|---|---|
| `3/2` | 51 | 0 / 849 | (156, 167) | 175 | 157 bits |
| `2` | 74 | 0 / 11925 | (236, 247) | 175 | 156 bits |
| `3` | 123 | 0 / 777 | (142, 146) | 176 | 158 bits |
| `11/10` | 34 | 0 / 866 | (119, 130) | 175 | 157 bits |

**Non-uniformity, stated.** The seam *shrinks* as `c ↓ 1` (34 at `c = 11/10`),
because a lower target is crossed sooner. The non-uniformity is in the
**carry**: `S_∞(c) → ∞` as `c ↓ 1` (the series diverges at `c = 1`;
`S_∞(11/10) ≈ 4.6` against `S_∞(2) < 2`). Harmless at each fixed `c` — the
contradiction is exponential against polynomial — but the transfer's `S`
constant is unbounded on the family, so no statement here is uniform in `c`.

## Corrected cap law: eventual finite localization

> **Cap law (corrected).** If `Φ(n) ≥ 2^{γn}` and
> `p_w(K) ≥ 2^{hK}` for fixed memberwise constants `γ,h > 0`, then there is
> `K_0 = K_0(γ,h)` such that
> ```
> Φ(p_w(K)) ≥ 2^{γ 2^{hK}} > 2^K + 2       for every K ≥ K_0.
> ```

*Proof.* Choose `K_0` with
`γ2^{hK_0} > K_0+1` and
`2^h ≥ (K_0+2)/(K_0+1)`. The latter ratio decreases, so induction gives
`γ2^{hK} > K+1` for all `K ≥ K_0`; exponentiation gives the displayed
inequality. ∎

This is **eventual**, not an every-`K` statement. For the discarded
quantifier take `h=1`, `γ=1/4`, `p_w(K)=2^K`, and
`Φ(n)=2^{1+n/4}`. At `K=1`, fourth powers give
`Φ(p_w(1))^4=64<256=(2^1+2)^4`, so the collision test fires. The simpler
boundary `Φ(n)=2^n`, `γ=h=K=1`, gives equality `4=4`, also refuting the old
strict inequality.

Thus genuine memberwise exponential hypotheses reduce possible firing indices
to the finite set `1 ≤ K < K_0`; they do not show that set empty. Nor can the
finite-word cardinality statement in
[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/_index|post_floor_counting_fence]]
be transported to each infinite member's subword complexity. Its period
`(10)(110)^3` has seven ones in length eleven and hence positive drift
`3^7>2^11`, but its memberwise complexity is at most eleven. The categorical
post-FLOOR residual fence and the claim that no refinement can reach it are
therefore withdrawn.

The evidence retains only a finite high-complexity prefix: it has positive
finite-prefix drift and no firing at the tested `K < 24`. That is
computational evidence, neither positive entropy nor an asymptotic boundary
theorem.

**Trichotomy (prose judgment).** `NT` forces `ρ_j → ∞`, so the corner grammar
splits by the *rate*:

| `ρ_j` growth | envelope `Φ` | complexity the mechanism reaches |
|---|---|---|
| `O(log j)` — the greedy family | polynomial | up to `2^{K/c}`: nearly all |
| `j^θ`, `0 < θ < 1` | `2^{Θ(j^θ)}` | up to `≈ (K/γ)^{1/θ}` |
| `Θ(j)` — the counting fence | `2^{Θ(j)}` | below slope `κ` only |

The low row is dead on the conditional fragments above; the high row receives
only the corrected finite-localization statement when memberwise hypotheses
are separately supplied; the middle row is
charted on both ends in the next section — inhabited at every rate, and dead
below the explicit boundary exponent `θ* = (√13−3)/2`.

## The middle row: inhabited at every rate, dead below θ* = (√13−3)/2

Rungs per clause: the construction, strip, corner-conjunction membership,
factor bound, and the kill below `θ*` are **candidate proofs awaiting
adversarial audit** (tier 0); the `θ = 1/4` certificate tables are
**computational evidence** at exactly their stated ranges; the two closing
readings are **prose judgment**, labelled. Extra conventions here:
`μ = log₂3`, `β = log₂(4/3) = 2 − μ`, `θ₀ = β/λ = 0.7095…`.

### The θ-bracket family

For `0 < θ < 1` put

```
F_θ(x) = (x^θ + βx)/λ,
x₀(θ)  = (θ/(2λ−1))^{1/(1−θ)},      J₀ = max(2, ⌈x₀(θ)⌉ + 1),
```

and define the word `w^{(θ)}` by `d_j = 2` for `j < J₀` and

```
d_j = 1 + (⌈F_θ(j)⌉ − ⌈F_θ(j−1)⌉)        (j ≥ J₀).
```

(`2λ − 1 = log₂(9/8)`. At `θ = 1/4`: `x₀ = 1.673…`, `J₀ = 3`.)

**(i) Well-defined.** `F_θ'(x) = (θx^{θ−1} + β)/λ > 0`, and
`θx^{θ−1} < 2λ−1` for `x > x₀(θ)`, so by the mean value theorem
`0 < F_θ(j) − F_θ(j−1) < 1` for `j ≥ J₀`; hence the ceiling increments lie
in `{0,1}` and `d_j ∈ {1,2}`. No nonintegrality assertion is needed.
Indeed the former all-real strictness claim is false: with
`θ = log_3(7log_2(3)-10) ∈ (0,1)` one has `F_θ(3)=4`
(`1<7log_2(3)-10<3` follows from `2^11<3^7<2^13`). For fixed algebraic
`θ` such as the evidenced `θ=1/4`, comparisons are strict by the elementary
integer case plus Gelfond--Schneider in the algebraic-irrational case; that is
enough for the exact escalating-precision evidence driver. No termination
claim is made for arbitrary real `θ`.

**(ii) Two-count identity.** For `j ≥ J₀` the number of twos is
`a_j = ⌈F_θ(j−1)⌉ + Δ₀`, `Δ₀ = J₀ − ⌈F_θ(J₀−1)⌉` (telescoping; at
`θ = 1/4`, `Δ₀ = 3 − 4 = −1`).

**(iii) Drift strip.** With `δ_j = ⌈F_θ(j−1)⌉ − F_θ(j−1) ∈ [0,1)` and
`D_j = j + a_j`,

```
ρ_j = λa_j − βj = (j−1)^θ + (λΔ₀ − β) + λδ_j,
```

so, with the correct half-open endpoints,

```
ρ_j − (j−1)^θ ∈ [c⁻, c⁺),   c⁻ = λΔ₀ − β,   c⁺ = c⁻ + λ        (j ≥ J₀).
```

At `θ = 1/4` the strictness control applies, so this specializes to
`ρ_j − (j−1)^{1/4} ∈ (−1, −β)`. The strip is an exact
identity of the construction, not a tracked estimate: the word IS the
bracket word of its own target.

**(iv) Membership: the corner conjunction is inhabited at every rate.**
For every `θ ∈ (0,1)`, `w^{(θ)}` is an aperiodic gap-one word satisfying
the FLOOR-compatible corner conjunction `NT ∧ H2 ∧ Σ_j 2^{−ρ_j} < ∞` of
[[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/_index|floor_forced_word_law]]:

- **NT**: `ρ_j = (j−1)^θ + O(1) → ∞`.
- **H2 at V = 1**: directly,
  `S_j − S_{j+1} = 5d_j + 2 − 3d_{j+1} ≥ 1`, an inequality over the
  alphabet alone (minimum 1 at `(d_j,d_{j+1}) = (1,2)`), makes the anchor
  scores strictly decrease. Inside a block the score drops by five per odd
  step, and its depth-one point exceeds the next anchor score by
  `7−3d_{j+1}∈{1,4}`. Thus every formal block contains a depth-one pd point,
  for this and every gap-one `{1,2}` word.
- **Ledger series**: `2^{−ρ_j} ≤ 2^{−(j−1)^θ − c⁻}`, and `Σ_j 2^{−j^θ}`
  converges for every `θ > 0`.
- **Aperiodic**: an eventually periodic word shifts `ρ` by
  `log₂(3^D/2^{D+p}) ≠ 0` (unique factorization) per period, hence
  `|ρ_j|` grows linearly or `ρ` is eventually constant — both contradict
  the sublinear unbounded strip.
- **Carry**: `S_∞ = Σ_k 2^{H_k}/3^{D_{k+1}}` converges:
  `−log₂ term_k = ρ_k + λd_k + 2 ≥ (k−1)^θ + c⁻ + λ + 2`. (Unlike the
  `c`-family, this holds *uniformly better* as `θ` varies — the series is
  stretched-exponentially convergent for every `θ > 0`; at `θ = 1/4` the
  exact partial is `S_{2200} = 14.90…` with certified `S_∞ < 64`.)

This settles the **existence half** of the trichotomy's middle-row
question: the corner grammar admits aperiodic words with
`ρ_j = Θ(j^θ)` at *every* `θ ∈ (0,1)` — the row is not vacuous, at any
rate. It also sharpens the demand-law reading on
[[spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/_index|dual_completion_demand_law]]:
the corner conjunction admits inhabitants that are provably unrealizable
(below), so the word-level conjunction alone cannot detect realization —
with witnesses now *inside* the conjunction, not merely at its boundary.

**(v) Factor bound.** For `j ≥ J₀` the number of distinct depth factors
of length `q` is at most

```
C^{(θ)}_q = (q+2)·(binom(q+1,2)·(κq^θ + 2) + 1) = O(q^{3+θ}),
```

and `κ < 2` (`λ > 1/2` since `9 > 8`), so `C^{(θ)}_q ≤
(q+2)(binom(q+1,2)(2q^θ+2)+1)`. *Proof:* the counting scheme above
transports verbatim with `g(x) = x^θ` in place of `log(x+2)`:
`G_i(x) = F_θ(x+i) − F_θ(x) = θ₀i + κ[(x+i)^θ − x^θ]`; each pair
difference `G_j − G_i` is strictly decreasing in `x` (`θ − 1 < 0`) with
total variation over `[J₀−1, ∞)` at most `κ[(J₀−1+j)^θ − (J₀−1+i)^θ] ≤
κ(j−i)^θ ≤ κq^θ` (subadditivity of `x^θ`), so it meets at most `κq^θ + 2`
integers; at most `K_q = binom(q+1,2)(κq^θ+2)` critical points, `K_q + 1`
regions, `q + 2` cuts per region. ∎ Parity conversion as above:
`p_w(K) ≤ 3·C^{(θ)}_{⌈K/2⌉+1} + 3(J₀+1)` (the constant covers
seam-overlapping windows).

**(vi) The kill below θ\*.** Let `θ* = (√13 − 3)/2 = 0.302775…`, the
positive root of `θ(3+θ) = 1`.

> **Middle-row seed escape.** For every `θ ∈ (0, θ*)`:
> `sup_N r_N = sup_N r̄_N = ∞` for `w^{(θ)}`; its unique 2-adic seed is
> not a positive integer; no positive integer realizes it.

*Proof.* Suppose `(r_N)` bounded; nestedness and monotonicity make it
eventually constant, `M ∈ Z_{>0}`, which then realizes the whole word from
`X₀ = 4M − 1` (`d₀ = 2`). An orbit revisit would make the parity word — and
hence the depth word, since `0`s delimit blocks — eventually periodic,
excluded by (iv): the orbit has pairwise distinct values. Envelope: parity
position `n` lies in block `j(n) ≤ n/2` (blocks have length `≥ 2`), and
in-block values satisfy `x_n + 1 ≤ 3^{d_j}m_j ≤ 9·2^{(j−1)^θ + c⁺ + 1}(M +
S̄)` by the strip, so `Φ(n) = 9·2^{c⁺+1}(M+S̄)·2^{(n/2)^θ}` is a
nondecreasing envelope. The firing condition then demands, for
every `K`,

```
2^K + 2 ≤ Φ(p_w(K)) ≤ 9·2^{c⁺+1}(M+S̄)·2^{(p_w(K)/2)^θ},
```

and `p_w(K) = O(K^{3+θ})` by (v), so the right side's exponent is
`O(K^{θ(3+θ)}) + O(1) = o(K)` exactly when `θ(3+θ) < 1`, i.e. `θ < θ*` —
contradiction at large `K`. So `(r_N)` is unbounded; and `r̄_N` bounded
would make `m_*` a positive odd integer, forcing `(r_N)` eventually equal
to it — already excluded. ∎

At `θ = 1/4`: `θ(3+θ) = 13/16`, and the exponent arithmetic in the
effective form below is exact in integers (denominator 16), no interval
step needed.

**(vii) Effective form at θ = 1/4.** Mirroring the finite-depth
construction above with the quartic window in place of the
quadratic one: equal length-`q` factors at `s < t` give
`|k·log₂(A/B₀) − ((s+kp−1)^{1/4} − (s−1)^{1/4})| < λ < 1` for `k`-fold
period continuation (the strip has width `λ`, and the `ρ`-route needs no
endpoint-depth cancellation), so the integer-safe break index

```
k = min{k ≥ 1 : A^k ≥ B₀^k·2^{⌈(s+kp−1)^{1/4}⌉ − ⌊(s−1)^{1/4}⌋ + 1}}   (A > B₀)
    min{k ≥ 1 : B₀^k ≥ 2A^k}                                          (A < B₀)
```

forces distinct anchor values, and for an input bound `R = 2^b` (`b ≥ 6`)

```
q_R = min{q : 2q ≥ ⌈(C_q + q + 3)^{1/4}⌉ + b + 10}
```

(with `C_q = C^{(1/4)}_q` in its integer-rounded form and `S̄ = 64`)
gives an explicit depth `N(R)` with `r_{N(R)} > R`. Exact evaluations:
`q_{2^64} = 51`, `q_{2^1024} = 614`, `q_{2^16297} = 8995`.

### Middle-row certificates (computational evidence, at exactly these ranges)

Word depth 3000, factor starts 2700, every decision exact
(`middle_row_checks.py`, 40 checks, 0 failures; the `μ`-oracle is a
Stern–Brocot interval refined by integer power comparisons):

| leg | result |
|---|---|
| word | increments in `{0,1}`, 0 bad of 2997; twos 2140 / ones 860 (`θ₀ ≈ 0.7095`) |
| strip | `ρ_j − (j−1)^{1/4} ∈ (−1, −β)` at every `j ∈ [3, 3000)`, 0 bad |
| aperiodicity | no period `p ≤ 400` in range |
| cylinders | `r_N` odd, nested, monotone; hop-exact at `N = 320`; 5970 bits at `N = 2200` |
| carry | `S_{2200} = 14.9007…` exact; certified `S_∞ < 64` |
| corner | H2 alphabet inequality; NT witness; ledger series certified convergent |

Collision certificates (first repeated pair per `q`, starts `≥ 3`):

| `q` | `(s,t)` | `ℓ` | `v₂(X_t−X_s)` | certified floor | actual seed |
|---|---|---|---|---|---|
| 16 | (13, 17) | 44 | 51 | `2^38` | 98 bits |
| 64 | (150, 203) | 174 | 182 | `2^166` | 734 bits |
| 128 | (182, 284) | 348 | 357 | `2^340` | 1128 bits |
| 256 | (728, 794) | 695 | 704 | `2^686` | 2857 bits |

Each certificate: the `T`-walk from `X₀ = 4r_N − 1` realizes the blocks
`1^{d_j}0` to its stated depth, the closed form `Q_j m_j = P_j m_0 + C_j`
matches the walk at `s` and `t`, and `X_s ≡ X_t (mod 2^ℓ)` with
`X_s ≠ X_t`.

Measured factor complexity: 16 / 45 / 120 / 314 / 937 / 2194 at
`q = 8 / 16 / 32 / 64 / 128 / 256` — growth exponent `≈ 1.23` on the last
doubling, far inside the proved `O(q^{3.25})`.

Mutation controls (`mutation_controls.py`, 6 controls, 0 escaped): a
flipped letter breaks the exact strip; `r_N + 2` fails hop realization;
`X_t + 2^{ℓ−1}` breaks the collision congruence; each paired with its
true-data control. The `μ`-oracle's Stern–Brocot denominator is capped at
`2·10^6` (a cost guard only — every decision is still settled by exact
integer power comparisons, with on-demand escalation inside the cap; the
final run used denominator 1,826,035 and no decision hit the cap).

### What the extension changes, and what it leaves

**The trichotomy's middle row is now charted on both ends** (prose
judgment): inhabited at every rate `θ ∈ (0,1)` — by canonical bracket-word
inhabitants sitting inside the corner conjunction — and *dead below
`θ*`*: every `w^{(θ)}` with `θ < θ* = 0.3027…` is unrealizable by the same
firing condition that killed the greedy family, with effective depths. The
mechanism's reach is therefore not confined to the logarithmic row; it
penetrates the middle row up to an explicit boundary exponent.

**The open half `[θ*, 1)`, with its exact lever** (prose judgment). For
`θ ≥ θ*` the construction still inhabits the row, but the proved
complexity bound `O(q^{3+θ})` exceeds the firing threshold `q^{1/θ}`. The
lever is purely a complexity question about a fixed explicit word: **any
proved bound `p_{w^{(θ)}}(q) = O(q^γ)` with `γ < 1/θ` extends the kill to
that `θ`**; a bound of degree `< 1/θ` for all `θ < 1` — e.g. the `O(q²)`
shape the measured census (exponent `≈ 1.23`) suggests and the
bracket-word literature (Adamczewski–Konieczny, arXiv:2203.10814) makes
plausible but is **not** here checked to cover — would kill the entire
middle row. That named question is the next target on this ladder. The
corrected cap law only localizes high-row firing to finitely many `K` under
separate memberwise exponential hypotheses; it does not establish
untouchability. New in the extension (tier 0 throughout): the `θ`-family
construction, the exact-identity strip (no greedy induction needed),
corner-conjunction membership at every rate, the kill below the explicit
boundary `θ*`, and the exact-arithmetic generation method at the fixed
algebraic parameter `θ=1/4` (Gelfond--Schneider termination there). No
Stewart, Senge–Straus, Dubickas, or Konieczny–Müllner theorem is consumed
by the extension.

## Novelty, stated

The collision mechanism is **published** (Dubickas' complexity lower bound for
Collatz words encoding divergent trajectories — the `1.7095` slope
`escape_time_complexity_floor` already records from its source registry) and
**filed** (that page's Theorem A and Corollary A1). Subexponential subword
complexity for words of the form `⌈θn + κ'log(n+2)⌉`-increments is very
likely **published in strictly greater generality**: Konieczny and Müllner,
*Bracket words along Hardy field sequences* (Ergodic Theory Dynam. Systems 44
(2024) 2621–2648; arXiv:2302.09626) prove bracket words along Hardy field
sequences are deterministic, i.e. have subexponential subword complexity, and
(11) is such a bracket word; a conventions-level check against that paper is
**not** done here. The residue of novelty in the factor bound is therefore
**effectivity** — `O(q^4)` with explicit constants where the literature gives
`e^{o(q)}`. What has no located precedent is the composition: this
valuation-forced word class has no positive-integer realizer, with an
effective seed floor. Stewart 1980 and Senge–Straus 1973 are **not** consumed:
they bind digit counts of known integers across two bases, and `m_*` is a
2-adic limit.

## Scope

Nothing here proves L528, G2′, or Collatz; the corrected cap law does not say
that this mechanism cannot reach the residual. No claim id is minted. No
L596, L594, L577 or L568 clause
is consumed: the conclusion is absolute seed escape, strictly weaker than
L568's windowed positive-proportion conclusion. The numerical datum
`39/3 = 13` at offset 202742 is mentioned only to delimit L568's pinned
`[0,200000)` window; no L568 conclusion is imported. The periodic-word case is not touched
and does not need to be: on the corner's positive-drift side the affine period
has a negative fixed point, so no positive integer realizes it. Contracting
periods are not asserted to be cycles without an integrality check.
