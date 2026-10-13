---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/ledger_census_power_saving
desc: |
  Lead: the per-window census upgrades the FORCED convergent ledger
  from exponent 1 to a power saving, sum (2^{N_j}/3^{D_j})^s < infinity
  for every s > 138/139 (sharp Chernoff exponent) on every divergent
  positive T-orbit, carried by MASTER (L10, tier 1, and L115, tier 0) and FLOOR
  (tier 0) only, no L647 bank consumed; no band-lock at any
  c < 139/138. Consequence: sum_j j R_j 2^{-j} <= 3.43e8 absolutely,
  L565's CONCLUSION with no L565 hypothesis. Tier 0; c = 2 survives,
  no kill language.
tags: []
sources: []
research_state: blocked
review_status: needs_update
created: 2026-07-31T22:19:49Z
updated: 2026-10-08T01:54:19Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/ledger_census_power_saving

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/ledger_census_power_saving/evidence/_index|evidence/]]: Exact-integer drivers for the ledger-census power saving:
ledger_census.py (the proved-rows-only replacement chain),
exponent_sharpening.py (the optimal Chernoff tilt and the sharp
s > 138/139 reach), ks_ledger_discharge.py (the L565 CONCLUSION
discharge chain), reach_separation.py (the calibrated dyadic-block
probe), and two shared-nothing author-side checks, tier 0
(converge_independent.py, resolve_independent.py), re-deriving the
rules. Stdlib only; every verdict printed.

***

**Lead, tier 0 throughout (author-recorded). No claim id is minted here:
WINDOW-FLOOR's own row belongs to L683's dossier, and this lead consumes
the dossier instantiation without minting it. Not a kill: the
`c = 2` flagship survives and no kill sentence appears anywhere below.**

## The statement

Conventions are L647's anchor-block coordinates: blocks `(d_j, g_j)`,
`D_j = Σ_{i<=j} d_i`, `N_j = Σ_{i<=j}(d_i+g_i)`, `2^{ρ_j} = 3^{D_j}/2^{N_j}`
exact, odd anchors `x_{r_j}`.

**LEDGER-CENSUS.** On every divergent positive shortcut-`T` orbit, for every
`s > δ2`,

```text
    sum_j 2^{-s ρ_j}  =  sum_j (2^{N_j} / 3^{D_j})^s  <  infinity,
```

with `δ2 = 138/139` (see the exponent section). FLOOR gives this at `s = 1`
only — that is the FORCED PACKAGE's convergent ledger. The per-window form of
the census gives exactly the exponent `1 → δ2`, and that is the whole content
of "the per-window form supplies the margin."

**Band-coordinate form.** No divergent positive `T`-orbit is band-locked at
any `c < 1/δ2 = 139/138`, in ANY grammar. (Band-locked at `c` means
`ρ_j ≈ c·log₂(j+2)`, the coordinate of
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/band_coordinate_end_to_end_map/_index|band_coordinate_end_to_end_map]].)

**Escape-clock form, orbit-uniform.** A divergent positive `T`-orbit spends at
most `C(1+log₂X)X^{δ2}` steps at values below `X`, with `C` absolute —
equivalently `M_n ≥ c(n/log n)^{1/δ2}` for the running maximum. FLOOR alone
gives only `M_n/n → ∞`, with no power saving.

## Why the carrier matters (the tier repair)

The chain consumes only proved ledger rows plus the dossier instantiation:

- **MASTER**, `2^{N_j} x_{r_j} = 3^{D_j} n + c_j` — L647's CONVENTIONS, Terras
  vocabulary via
  [[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]](a′) and
  [[theory/models_computation/L115_bounded_excess_fragments/_index|L115]](i),
  tier 1 and tier 0 respectively;
- the **deposit recursion** `c_{j+1} = 3^{d_{j+1}}c_j + 2^{N_j}(3^{d_{j+1}}−2^{d_{j+1}})`
  — L647's CONVENTIONS, definitional;
- **FLOOR** — [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]], tier 0;
- the **per-window census** inside L683's dossier legs (b1's own
  instantiation), as re-verified on
  [[research/spine_potential/g2_prime_top_density_kill_l528/routes/window_floor_strip_kill/_index|window_floor_strip_kill]].

It does **not** consume the anchor factorization `x_{r_j}+1 = (n+1)2^{ρ_j}P_j`
or the finite even-step bank. Those are the items L647 files inside its
HYPOTHESES BANK as *tier-0 compositions*, and the earlier strip composition
rested on them. Replacing them with MASTER moves the joint from those bank
compositions, which have no ledger row of their own, onto proved ledger rows
(L10(a′), L115(i)). Both read tier 1 until 2026-09-17, when they were lowered;
L10 reads tier 1 again by the acceptance record under its card's
`evidence/verify/refutation_review/` (behind L9, promoted first), and L115,
which read tier 1 again from 2026-09-18 until 2026-10-07, reads tier 0.

## The derivation

Write `Γ_j = c_j/3^{D_j} ≥ 0`.

1. Dividing MASTER by `2^{N_j}`: `x_{r_j} = 2^{ρ_j}(n + Γ_j)`.
2. The deposit recursion gives, by algebra alone,
   `Γ_{j+1} − Γ_j = 2^{-ρ_j}(1 − (2/3)^{d_{j+1}}) ∈ (0, 2^{-ρ_j}]`.
3. With `B_j = Γ_j + n` and `a_j = 1/x_{r_j}`, steps 1–2 give
   `B_{j+1} ≤ B_j(1+a_j)`. FLOOR makes `Σ_j a_j < ∞` (anchors are odd orbit
   points), so `Γ_∞ ≤ (n+Γ_0)Π_j(1+a_j) < ∞` — the bank bound, obtained here
   from proved rows by discrete Gronwall rather than assumed.
4. Hence `ρ_j ≤ R` forces `x_{r_j} ≤ (n+Γ_∞)2^R =: X_R`. Anchors are distinct
   orbit values (a repeat makes the tail periodic, contradicting divergence),
   so `#{j : ρ_j ≤ R} ≤ A(X_R) ≤ C(1+log₂X_R)X_R^{δ2}` by the census.
5. Splitting `j` by `⌊ρ_j⌋` and summing:
   `Σ_j 2^{-sρ_j} ≤ C' Σ_R (R+b)2^{-(s-δ2)R} < ∞` for `s > δ2`. (Each shell
   `{j : ρ_j ≤ R}` is finite by step 4, so `ρ_j → ∞` — NT is a byproduct of
   the census here, not an input.)

## The exponent: `δ2 = 138/139`, not `199/200`

The strip's supremum is `1/max(1−δ1, δ2)` and `1−δ1 = 19/20 < δ2`, so `δ2`
alone binds. The recorded `199/200` is a **bookkeeping rounding of the
corpus's own derivation, not the source's exponent**: b2 certifies the tilted
Chernoff ratio at parity threshold `q ≥ 11N/20` in *nats*,
`r ≤ e^{-1/200}` with `r^20 = A = 10^20/(9^9·11^11)`, and the corpus then
writes `e^{-N/200} ≤ 2^{-N/200}`, discarding the factor `1/ln 2 = 1.4427`.

Exactly checked (`evidence/exponent_sharpening.py`):

- the tilt is already optimal: `A = ((1+y)/2)^20 / y^{11}` with
  `y = θ/(1−θ) = 11/9`, so no gain is available from re-tilting;
- the sharp integer `q` with `r ≤ 2^{-1/q}` is **`q = 139`**
  (`10^{20·139}·2^{20} ≤ (9^9 11^11)^{139}`, i.e. `A^{139}·2^{20} ≤ 1`,
  holds; `q = 138` fails), giving `g(k) ≤ 3k^{138/139}` for
  `k ≥ 2^29`;
- a **conservative variant needing only b2's own printed certificates**
  (`r ≤ e^{-1/200}` and `ln 2 < 7/10`, since `200·(7/10) = 140`) gives
  `δ2 ≤ 139/140`;
- every downstream consumer closes: `19/20 ≤ 138/139` (the coefficient-8
  collapse), `4/5 ≤ 138/139` (the small-`n` exception term),
  `138/139 < 1` (dyadic summability), and b1's geometric certificate
  transfers as `2·277^139 ≥ 278^139`;
- side effect: the block at which the per-window bound `8(J+1)2^{δ2·J}` first
  beats the trivial `N_J ≤ 2^J` moves from `J = 2901` to `J = 1935` (exact real
  exponent; flooring `δ2·J` gives `2801` and `1808`).

**Owed source check, stated as owed.** The improvement is a strict tightening
of one inequality inside the corpus's instantiation, valid for any derivation
in which the exception exponent enters monotonically through that conversion —
the shape b2 prints. The Garcia–Tal print, held on
[[../library/garcia_tal_1999_dossier/_index|its library card]], pins no
numerical exponent: its `δ1, δ2` are the unspecified constants of Heppner's
Proposition 1 (p. 248), and `(1/20, 199/200)` come from the in-tree
classical-case re-derivation that replaces that input. Whether `138/139`
transfers is therefore a question about that derivation's certified
statement, ruled at the consumer below. The `139/140` variant is immune to
this residual. **No edit to L683's dossier is proposed here**; the dossier's constants
are L683's to change, and this lead records the finding beside it.

## Reach, stated sharply in both directions

The instrument sees exactly the **non-summable** ledger words at some
`s > δ2` — neither regular variation nor an envelope is the boundary:

- **Strictly beyond the envelope reading.** The word `ρ_j = log₂ j` on even
  `j`, `ρ_j = j` on odd `j` has NO envelope `O(j^c)` (odd indices carry
  exponential height), so an envelope criterion is silent; its ledger series
  diverges at `s = 1391/1400 > 138/139` (dyadic block sums hold at
  `0.338 → 0.381` across `m = 4..21` instead of decaying), so LEDGER-CENSUS
  excludes it. Evidence: `evidence/reach_separation.py`.
- **Sharp the other way.** The profile `ρ_j = log₂ j` at powers of two and
  `2log₂ j` elsewhere is summable (block sums decay to `8.1e-07`) and
  survives: a liminf-exponent reading is NOT reachable by this method. The
  obstruction is a profile-space witness only, not an orbit or word
  realization.
- **Band words** reduce analytically to `Σ_j j^{-sc}`, divergent iff
  `sc ≤ 1`, so a band word is excluded **iff `c < 139/138`** — the strip, and
  nothing more.

## Honest limits

- `c = 2` survives (`1/2 < 138/139`): the flagship enemy is untouched and no
  kill language is warranted at either exponent.
- Nothing here addresses H2, the CARRY face, the weighted HIGH/DECAY
  interface, or `L528`. It is a forced-law instrument, not a face kill.
- Plus lane only: FLOOR's calibration is plus-lane, and no twin counterpart is
  filed. The twin gap is recorded, not closed.
- The wall separators enter by citation only
  ([[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]] tier 0,
  L261 tier 0, L321 tier 0): this lead consumes none of their exclusion
  content because it excludes no divergent orbit outright — it constrains
  every divergent orbit's ledger.
- The ghost calibration is unchanged: a constant-stride ghost satisfies FLOOR
  and the census. What this lead adds is a *forced law on realized integer
  orbits* through MASTER, which is exactly the datum the ghost lacks.

## What would sharpen it

1. **The threshold re-optimization** (the only route to the rest of the
   reach). The hard ceiling is `1/(1−δ1) = 20/19`: no Chernoff-side work can
   pass it while `δ1 = 1/20` stands. The remaining `1.0072 → 1.0526` requires
   minimizing `max(1−δ1(θ), H(θ))` over the parity threshold `θ`, `H` the
   binary entropy — which needs the source's `δ1(θ)` dependence, absent
   in-tree. A conjectured mechanism (the contraction `3^{θN}/2^N`, giving
   `1−δ1(θ) = θ log₂3`, `θ* ≈ 0.609`, `δ2* ≈ 0.965`, strip `≈ (1, 1.036)`) is
   recorded as CONJECTURE only: it predicts `δ1 = 0.128` where the dossier
   records `1/20`, so in-tree data does not determine it. The source read is
   the required task.
2. **Window-splitting is a dead end, recorded so it is not re-attempted:**
   covering `[2^J,2^{J+1})` by windows of length `2^{αJ}` gives exponent
   `1 − α(1−δ2)`, monotone in `α` and minimized at `α = 1`. The full-block
   choice `a = k = 2^J` is already optimal within GT(6).
3. **The bridge that would make this supply L565's clauses:** a scale-aligned
   bounded-multiplicity injection from level-`j` windows to distinct block
   values. With it, the census becomes a count supplier for L565's clauses
   (2)(i)/(ii); without it, it supplies none of them.

## Evidence

`evidence/exponent_sharpening.py` (exact exponent audit),
`evidence/ledger_census.py` (MASTER, deposit recursion, factorization,
increment identity and the Gronwall step verified in exact arithmetic on
eight real orbits through 78 anchor blocks),
`evidence/reach_separation.py` (the reach separation probes),
`evidence/converge_independent.py` (census majorant, collapse, big-integer
crossing rows, witness occupancy),
`evidence/ks_ledger_discharge.py` (the KS-LEDGER bound, below), and
`evidence/resolve_independent.py` with
`evidence/resolve_verification_appendix.md` (a second, shared-nothing
author-side check, which its appendix records as tier 0 and not
independent non-author verification: the exponent certificates,
an independent closed-form bound `685045781/2 ≈ 3.4252e8`, two fresh
crossing-table points at true-integer depth, and the crossover correction
below). Standard library only.

## KS-LEDGER: the census discharges L565's conclusion unconditionally

**The strongest consequence on this page.** Let `B_j = [2^j, 2^{j+1})` and let
`R_j` be the level-`j` run count (L343(c)'s "entry count into `B_j`"). Then on
every divergent positive `T`-orbit

```text
    sum_j  j · R_j · 2^{-j}  <=  3.43e8      (absolute, orbit-uniform),
```

and `sum_j j^m R_j 2^{-j} < ∞` for every fixed `m`. This is **exactly
[[theory/g2_divergence/L565_ks_mass_closing_composite/_index|L565]]'s conclusion** —
the level-resolved KS ledger that L565 obtains *conditionally* from its five
hypothesis clauses. It is here obtained with **no L565 hypothesis at all**.

**Proof.**

1. A `j`-run is a maximal set of consecutive odd points lying in `B_j`
   ([[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]], tier 1 read
   live). Distinct runs are therefore **disjoint and nonempty**, so
   `R_j <= V_j := #{p : x_p ∈ B_j}` — and on a divergent orbit the values are
   pairwise distinct (L325(a), tier 1), so `V_j` counts distinct integers.
   *Nothing more is needed: disjointness is free from maximality, so no
   exhaustive allocation, no scale alignment and no multiplicity bound is
   required.*
2. `V_j <= N_j = #(orbit value set ∩ B_j)` (odd points are orbit values).
3. `N_j <= 8(j+1)2^{δ2·j}` for `j >= 29` — the per-window census.
4. With `r = 2^{-(1-δ2)} < 1`, and the head `j = 2..28` paid by block capacity
   (`R_j <= 2^{j-1}`, contributing `405/2`),
   `sum_j j R_j 2^{-j} <= 405/2 + 8 sum_{j>=29} j(j+1) r^j < ∞`, in closed
   form from `sum_{j>=0} j(j+1)r^j = 2r/(1-r)^3`. Only `δ2 < 1` is used, so
   every polynomial moment converges. ∎

**Why FLOOR alone cannot do this, and what the per-window form gives.** FLOOR is
equivalent to `Σ_j V_j 2^{-j} < ∞` (L325(c)(5)). The profile `V_j = 2^j/j^2`
satisfies it (`Σ 1/j^2 = 0.6449…`) while `Σ_j j V_j 2^{-j} = Σ 1/j` **diverges**.
The factor `j` is exactly what L565's five clauses were assembled to obtain, and
exactly what the per-window power saving gives for free; the census cap beats
that control profile from `J = 5611` (exact real exponent:
`(8(J+1)J²)^{139} < 2^J` first holds at `J = 5611`, with `J = 5610` failing;
the evidence driver's floored-exponent variant crosses at 5561).

**Consequences.**

- L565's five-clause financing schema would be **retired as a route to its
  own conclusion** on divergent-orbit ground. (Its clause apparatus remains a
  statement about window classes; what changes is that its target no longer
  needs financing.) The retirement rides
  [[theory/g2_divergence/div/L651_ks_ledger_power_saving/_index|L651]]'s chain:
  it is not of record until L651's conservative restatement survives a fresh
  adversarial audit, as the grading note on L565's page states.
- FLOOR follows as a corollary through L343(c) + L330(a) — an independent route
  to L683's boxed statement from the same source bound.
- Any carry-flatness / DECAY pose must now name a payoff **other than** the
  level-resolved KS ledger.
- Still untouched: H2, the CARRY face, the `c = 2` flagship, L528. The corner
  `NT ∧ H2 ∧ convergent ledger` stands. **No kill language.**

**Evidence:** `evidence/ks_ledger_discharge.py` (the closed-form tail in exact
`Fraction` arithmetic, reported as floats; closed-form self-check against
`2r/(1-r)^3` and a 400-term brute force; the absolute bounds at `199/200` and
at the tail ratio `277/278`; the polynomial moments, summed in floats; the
FLOOR-admissible negative control). The driver prints its verdicts and exits 0
without asserting them, and `evidence/ledger_census.py` likewise prints its
verdict booleans and exits 0 whatever they read; fail-loud repairs of both
gates are owed, as L651's outstanding-verification section states.

**Filing.** The KS-LEDGER bound is filed as
[[theory/g2_divergence/div/L651_ks_ledger_power_saving/_index|L651]] (tier 0),
which consumes this lead's census at the conservative exponent below.

**Ruling of record from independent verification — read before consuming
the sharp exponent.** The sharp-vs-conservative question is
ruled CONSERVATIVE at the consumer: the `138/139` route above is an
internally correct integer certificate that no frozen, auditable source
statement transfers to the source theorem, so
[[theory/g2_divergence/div/L651_ks_ledger_power_saving/_index|L651]] consumes
this census only at the source-custody-safe exponent `139/140` (its
displayed constant recomputed at that exponent; the tail majorant
`277/278` re-certifies at `q = 140`). The sharp presentation above
stands as candidate material at its stated rung. The tail ratio `277/278`
serves both exponents (`2^{-1/140} ≤ 2^{-1/139} ≤ 277/278`), so the absolute
bound `3.43e8` stands at `139/140`; L651 records it as `343000000`. The
evidence-gate repairs are named in L651's outstanding-verification section.
