---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/near_critical_sparse_selection_fence
desc: |
  Lead: the near-critical corner admits zero-density H2 selection. An
  exact max-plus word has slope runaway at every anchor, divergent
  ledger series, and a pd-anchor set of density zero. So the cofinal
  bounded-clearance inventory forces no density law even on the
  kill(FD) face -- the one face L528 must cross. Escape needs the
  mantissa: all gaps are one, so L579(iv) forces an unbounded bank.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T04:10:00Z
updated: 2026-10-07T22:35:47Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/near_critical_sparse_selection_fence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/near_critical_sparse_selection_fence/evidence/_index|evidence/]]: Exact-integer evidence for Family N: the certified log_2 3 enclosure
and the alpha/beta irrationality certificate, the two-sided band on
the selected boundary (exact power comparisons where 3^D is workable,
certified enclosure throughout), the brute-force ledger check of the
materialized prefix, the density decay, and three input-driven
mutations. Standard library only; no floating point in any decision.

***

**A standing design fence** beside the cofinal-clearance fence; both bind
every pose against the post-FLOOR residual.

**Lead, tier 0 (author-recorded).** THEOREM N and its closed forms are a
**candidate proof awaiting adversarial audit**; the finite replay is
**computational evidence** with its scope stated. No verification tier is
asserted.

## Result

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/cofinal_clearance_inventory_fence/_index|cofinal_clearance_inventory_fence]]
shows the cofinal bounded-clearance inventory forces no density, skipped-mass,
run-length, or one-sided slope law at the L577 ledger level, using families
whose slope excess grows **linearly** — deep on the CARRY face, where the
ledger series `Σ 2^{−R}` converges geometrically.
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/even_bank_ledger_cap/_index|even_bank_ledger_cap]]
shows the **near-critical** corner is ledger-satisfiable jointly with H2, using
a word whose selected set is *every* anchor.

Those are two halves of one fence that do not meet, and the gap between them is
a live repair: restrict the forced-law hunt to the near-critical corner. That
corner is not arbitrary. By
[[theory/g2_divergence/L393_exact_factorization/_index|L393]](a) it is the `kill(FD)`
cell — `R_p → ∞` with divergent reciprocal sum — and by the even-bank word-decided
equivalence, divergent reciprocal sum on the anchor stream is exactly
`Σ_j 2^{−R_j} = ∞`. It is the only face L528 can cross.

**The halves meet.** Family N below has, at once, slope runaway at every anchor,
a divergent ledger series, and a pd-anchor set of anchor-density zero. Hence any
law of the form

> L577 ledger data + H2 + `R_i → ∞` + `Σ_i 2^{−R_i} = ∞`
> ⟹ positive selected density, bounded selected gaps, a skipped-clearance mass
> bound, a skipped-run bound, or a one-sided slope law

is refuted, with countermodel parameters computable from the law's own
constants. No density law is available on the `kill(FD)` face from ledger data
alone.

This is a ledger-level obstruction, not a positive-orbit construction. It does
not refute a law consuming THEOREM U's mantissas, global integrality, or word
arithmetic — and §*Realization has a cost* names exactly what such a law must
spend.

## The exact ledger

Carried verbatim from
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](A)–(C), in the
depth/position projection: anchors have positions `p_i`, depths `d_i ≥ 1`, gaps
`g_i ≥ 1`, with

```
p_{i+1} = p_i + d_i + g_i,      e_i = p_i + d_i,      S_i = 3d_i − 2p_i,
Q_i = max(0, max_{k>i}[3d_k − 2(p_k − e_i)]),
```

`i` is pd exactly when `S_i ≥ S_k` for every `k > i`, equivalently (L577(E))
when `Q_i ≤ 5d_i`. The slope excess is

```
R_i = (log_2 3)·D_i − p_i,     D_i = Σ_{j<i} d_j,
```

so `R` rises by `a·d − g` across an anchor, with `a = log_2 3 − 1`.

## Family N

Fix `Δ_0 ≥ 3`. Macro-block `n` is one **deep** anchor of depth `Δ_n` with gap
`1`, then shallow anchors, all gaps `1`, in the order

```
one depth-one,    then G_n depth-two,    then (L_n − 1) depth-one,
```

with `G_n ≥ 0` and `L_n ≥ 1` free integers. Write
`α = log_2(9/8) = 2a − 1` and `β = log_2(4/3) = 1 − a`. The deep anchor
contributes one jump `J_n = aΔ_n − 1`; each shallow anchor contributes `+α`
(depth two) or `−β` (depth one). The next deep depth is pinned **cone-tight**:

```
len_n = 3G_n + 2L_n + 1        (from the deep exit e_n to the next deep p_{n+1})
Δ_{n+1} = floor((2·len_n + 5)/3),      σ_n = 2·len_n + 5 − 3Δ_{n+1} ∈ {0,1,2}.
```

**Family theorem N (clearances).** For every block `n`,

```
Q_{deep(n)} = 5 − σ_n ∈ {3,4,5},        deep(n) is pd,
Q_{shallow(n,j)} = (5 − σ_n) + 2(e_j − e_n),     no shallow anchor is pd.
```

*Proof.* Relative to `e_n` the first depth-one scores `3 − 2 = 1`; the `t`-th
depth-two scores `6 − 2(3 + 3(t−1)) = −6(t−1) ≤ 0`; the trailing depth-ones
score below that; and the next deep anchor scores `3Δ_{n+1} − 2·len_n = 5 − σ_n`.
So the future maximum from `e_n` is `5 − σ_n ≥ 3`, giving the first display, and
`5Δ_n ≥ 15 > 5 ≥ Q_{deep(n)}` gives pd. From a shallow exit at distance
`δ' = e_j − e_n` past `e_n`, the nearest later shallow anchor scores at most
`6 − 2 = 4` while the next deep anchor scores
`3Δ_{n+1} − 2(len_n − δ') = (5 − σ_n) + 2δ'`, which dominates because `δ' ≥ 2`;
anchors beyond the next deep one are majorized by it, by induction on its own
pd-ness. Finally pd for a depth-`d` anchor is `Q ≤ 5d`: the first depth-one has
`δ' = 2`, so `Q = 9 − σ_n ≥ 7 > 5`; the depth-twos are pushed past it to
`δ' ≥ 5`, so `Q ≥ 15 − σ_n > 10`; the trailing depth-ones have larger `δ'`
still. ∎

So the pd set is exactly the deep anchors — one per block — and for **every**
`V` the H2-selected set `{i : i pd and Q_i ≤ 5V}` is contained in it. Block
`n` holds `1 + G_n + L_n` anchors, so the selected density vanishes exactly
when the Cesàro mean `(1/N) Σ_{n≤N} (G_n + L_n) → ∞` (pointwise
`G_n + L_n → ∞` suffices but is not necessary: blocks with
`L_{2k+1} = 2k + 2` against `G_n = 0, L_{2k} = 1` drive the density to zero
while `G_n + L_n = 1` on a subsequence — the recorded countermodel) — and the
band construction's growth invariant below forces the pointwise form
(`Δ_n ≥ n + 7`, and cone-tightness returns `4L_n ≥ 3Δ_{n+1} − 7` at
`G_n = 0`); a member with bounded `G_n, L_n` keeps positive selected density
instead. H2 itself holds at `V = 1`: the deep anchors are cofinal, pd, and
carry `Q ≤ 5`. The skipped clearances are
unbounded, with mass `Σ_j [(5 − σ_n) + 2(e_j − e_n)] ≍ (len_n)²/2` — quadratic,
the same order the CARRY-face families attain.

**Cone-tightness is what produces the sparsity, and the block order is forced.**
Give the cone slack instead and the early shallow anchors walk back into the pd
set; put the depth-twos at the block's end instead and `R`'s in-block minimum
falls `G_n·α` below the block's exit value, so the pointwise runaway below
fails. The order above is the only one meeting both demands.

## The band on the selected boundary

Let `ρ_n` be `R` at block `n`'s deep anchor, and `τ_n = log_2(n+2)`. Per block

```
ΔR_n = a·Δ_n − 1 + G_n·α − L_n·β.
```

**One shallow letter suffices, and the band closes for every `n`.** Two
observations collapse the steering problem to an elementary induction.

First, `ΔR_n ≥ 0` is not needed. The in-block floor below is
`R_i ≥ min(ρ_n, ρ_{n+1})`, and the band's *lower* side already gives
`min(ρ_n, ρ_{n+1}) > min(τ_n, τ_{n+1}) − 1 = τ_n − 1 → ∞`. The greedy is
therefore free to step **down**, which is exactly what lets it track a target
whose increments tend to zero.

Second, with the down-step free, single-letter moves already give the precision
a band of half-width one needs: taking `G_n = 0`, the reachable set

```
{ a·Δ_n − 1 − L·β  :  L ≥ 1 }
```

is an arithmetic progression of step `β` descending from its top
`aΔ_n − 1 − β`, so it meets a half-open window `[W, W + β)` exactly when
`W ≤ aΔ_n − 1 − β` — and its step `β = log₂(4/3) < 1/2`, with the exact
certificate `(4/3)² < 2`, i.e. `16 < 18`, is precisely the precision a band of
half-width one needs. The depth-two letter is not needed for the band; it
remains available, so the band statement below is proved on the sub-family
`G_n ≡ 0` and the two-letter family is a strict generalization of it.

**Band lemma (all `n`).** Assume `Δ_0 ≥ 7`. Put `e_n = ρ_n − τ_n`,
`Δτ_n = τ_{n+1} − τ_n`, and fix `δ = 1/20`. Choose `L_n` so that

```
e_n <  0 :   ΔR_n ∈ [Δτ_n + δ,       Δτ_n + δ + β)
e_n ≥  0 :   ΔR_n ∈ [Δτ_n − β − δ,   Δτ_n − δ)
```

— possible, uniquely, at every block, by the reachability-and-growth lemma
below. Then

```
e_n <  0  ⟹  e_{n+1} ∈ [e_n + δ,      e_n + δ + β)
e_n ≥  0  ⟹  e_{n+1} ∈ [e_n − β − δ,  e_n − δ)
```

*Proof.* `e_{n+1} = e_n + (ΔR_n − Δτ_n)`; substitute the two windows. ∎

**Reachability-and-growth lemma.** Both windows lie below `Δτ_n + δ + β` and
have lower edge at most `Δτ_n + δ`, and `Δτ_n ≤ Δτ_0 = log₂(3/2)` for every
`n`. Two exact certificates then run the induction `Δ_{n+1} ≥ Δ_n + 1` from
any `Δ_0 ≥ 7`:

- *Reachability.* The window is reachable as soon as its lower edge sits at or
  below the progression's top: `aΔ_n − 1 − β ≥ Δτ_0 + δ`. The `log₂3` terms
  cancel exactly — this is `aΔ_n ≥ 41/20` — and it holds for every `Δ_n ≥ 4`
  by `3^80 > 2^121`. Uniqueness is window width = progression step.
- *Growth.* In both cases `ΔR_n < Δτ_n + δ + β`, so
  `L_n > (aΔ_n − 1 − Δτ_n − δ)/β − 1`, and
  `Δ_{n+1} = ⌊(4L_n + 7)/3⌋ ≥ (4L_n + 5)/3` gives `Δ_{n+1} > Δ_n` — hence
  `Δ_{n+1} ≥ Δ_n + 1` on integers — as soon as
  `Δ_n(4a − 3β) ≥ 4(1 + Δτ_n + δ) − β`. With `Δτ_n ≤ log₂(3/2)` the right
  side is at most `5log₂3 − 9/5`, and `4a − 3β = 7log₂3 − 10` is positive
  (`3^7 > 2^10`), so `Δ_n ≥ 7` suffices by `3^220 > 2^341` (i.e.
  `220·log₂3 > 341`).

So `Δ_n ≥ n + 7` for every `n`, every window is reachable, and `L_n → ∞`.
The hypothesis is not decoration: at `Δ_0 = 3` the block-0 climb window
already sits above the progression's top (`3^60 < 2^101`), and at `Δ_0 = 4`
the unique block-0 choice is `L_0 = 1`, which cone-tightness sends to
`Δ_1 = 3`, where the block-1 window is again unreachable (`3^100 < 2^161`).
The family definition's `Δ_0 ≥ 3` is enough for the clearance theorem and the
in-block floor; the band construction needs `Δ_0 ≥ 7`.

Two clauses follow. **Steady state:** if `|e_n| < 1/2` then `|e_{n+1}| < β + δ`
— in the first case `e_{n+1} < 0 + δ + β`, in the second
`e_{n+1} ≥ 0 − β − δ` — and `β + δ < 1/2` by the exact certificate
`4^20 < 2^9·3^20`. So `|e_n| < β + δ < 1/2` is preserved forever once attained.
**Climb:** while `e_n < 0` the error strictly increases by at least `δ`, so from
`e_0 = ρ_0 − τ_0 = −1` it reaches `(−1/2, 1/2)` after at most `⌈1/(2δ)⌉` blocks,
and stays in `[−1, 0)` along the way. Hence

```
|ρ_n − τ_n| < 1   for every n ≥ 1,     with e_0 = −1 exactly.
```

The two sides give the two conclusions separately:

- **upper**, `ρ_n < τ_n + 1`, gives `2^{−ρ_n} > 1/(2(n+2))`, hence
  `Σ_i 2^{−R_i} ≥ Σ_n 2^{−ρ_n} > (1/2)·Σ_n (n+2)^{−1} = ∞`;
- **lower**, `ρ_n > τ_n − 1 → ∞`, together with `R_i ≥ ρ_n` throughout block
  `n`, gives `R_i → ∞` at **every** anchor, not merely along the selected
  subsequence.

The in-block floor `R_i ≥ min(ρ_n, ρ_{n+1})` holds because, in the forced order,
`R` rises by `J_n > β` at the deep anchor (certificate: `a·3 > 1 + β`, and
`Δ_n ≥ 3`), drops once by `β`, rises over the depth-twos, then descends
monotonically to the block exit `ρ_{n+1}`. So the in-block minimum is
`min(ρ_n, ρ_{n+1} + β) ≥ min(ρ_n, ρ_{n+1})`.

This is the band technique of the adaptive word on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/even_bank_ledger_cap/_index|even_bank_ledger_cap]],
transplanted from the anchor index to the **selected boundary** — which is why
the two halves of the fence meet here and not elsewhere. The transplant is what
the construction is for: the sparse macro-structure comes from the CARRY-face
families, the band comes from the near-critical word, and the deep anchor is the
one letter that carries both at once.

## FLOOR status: the grammar survives as a fence, not as an orbit candidate

The band lemma above proves `sum_i 2^{-R_i} = infinity` for the band
construction: `G_n ≡ 0`, `Δ_0 ≥ 7`, and each `L_n` the lemma's choice (other
`L_n` choices are not covered; constant `L_n = 1` gives a convergent series).
The imported reciprocal-sum theorem, composed
with the exact anchor factorization and L379's factor bracket on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]],
forces `sum_i 2^{-R_i} < infinity` on every divergent positive orbit.
Therefore, conditional on that construction's tier-0 candidate proof, no
divergent positive orbit realizes an infinite word of the band construction.
The rest of `G_n ≡ 0` and the two-letter family carry no all-`n` series
statement, so they are not excluded here.

This does not weaken the result above. Family N was constructed as a max-plus
countermodel to **ledger-only derivations**, and the new exclusion uses the
Garcia–Tal global census, exactly the non-ledger escape class this page leaves
open. The fence has done its job: it identifies what the external injection
must spend. The live FLOOR-compatible ledger corner is the `NT AND H2` word
with convergent ledger series constructed on `floor_forced_word_law`; it again
assigns no mantissa and asserts no orbit.

## Realization has a cost, and the cost names the escape lane

Every gap in Family N equals one. So by
[[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]](iv)–(v), any divergent
positive orbit realizing an infinite Family-N tail must have **unbounded
mantissas**: with `g_n ≡ 1`, `limsup max(g_n, m_n) = ∞` forces
`limsup m_n = ∞`. The bank must churn, and L579's bank-churn law gives the
effective threshold. This is not a defect in the fence — it is the sharpest
available statement of what an escape must consume, and it agrees with L579's
own scope, which excludes *consecutive*-anchor stretches of bounded hop data and
leaves sparse recurrences separated by unbounded excursions open. Family N is
exactly such a sparse recurrence.

## Sign site and reopening conditions

Family N assigns no `A`, no mantissa, and no bank, so it is sign-blind; the `+1`
enters the pinch only through THEOREM U's positive carry `2^g − 1` and the
even-bank factors `1 + (2^g − 1)/A`, which reverse on the `3x−1` twin. The
construction survives verbatim on the twin — the honest reading of a fence that
covers exactly sign-blind depth/gap arguments, the same shape as the
constant-stride ghost ([[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]]).

The near-critical lane reopens only on an argument that names where it leaves
this family. The three lanes of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/cofinal_clearance_inventory_fence/_index|cofinal_clearance_inventory_fence]]
stand unchanged — cofactor, S-unit/Diophantine, word-arithmetic rigidity — and
this page sharpens the third: the rigidity law must handle sparse
unbounded-depth separators **with all gaps equal to one and an unbounded bank**,
which is the corner L579 leaves open and the even-bank cap's restrictive side
delimits. A proposed density or skipped-mass law that consumes none of these is a
rephrasing of the consecutive-tail error.

## Scope

No member is asserted to satisfy THEOREM U, to be an infinite positive orbit, or
to disprove L528, L527, or the conjecture. Finite depth/gap prefixes have the
ordinary parity-cylinder realizations already recorded on the face-freeze route;
finite realizability supplies no infinite orbit. The band lemma is proved for
every `n` on the sub-family `G_n ≡ 0` with `Δ_0 ≥ 7` and each `L_n` the
lemma's choice, which carries all four conclusions; on the two-letter family the band is verified finitely only, and
no statement over all `n` is asserted there. Both are replayed by the drivers. This page fences
the near-critical corner at the L577 max-plus ledger level and no higher.
