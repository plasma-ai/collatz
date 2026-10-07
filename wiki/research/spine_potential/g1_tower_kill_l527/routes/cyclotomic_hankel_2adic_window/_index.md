---
name: research/spine_potential/g1_tower_kill_l527/routes/cyclotomic_hankel_2adic_window
desc: |
  The 2-adic cyclotomic-Hankel window: the instrument is a LOCATED
  PRINT -- Rochev 2011 Theorem 1.1 is already p-adic and m-point --
  and the computed window contains the whole corridor, indeed the
  whole positive quadrant. Candidate rung, conditional on the Rochev
  import (statement primary-verified, proof unaudited) and the frozen
  R1(a) carrier. The wall is the measured period perimeter; Rochev's
  measure is weaker than every polynomial bound, so the R1(b)
  extension is qualitative only.
tags: []
sources: []
status: open
created: 2026-07-31T12:32:37Z
updated: 2026-10-07T20:31:55Z
---

# research/spine_potential/g1_tower_kill_l527/routes/cyclotomic_hankel_2adic_window

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/cyclotomic_hankel_2adic_window/evidence/_index|evidence/]]: Three drivers: the exact-rational window enclosure with mutation
controls (window_constant), the day-one (30,1) sign certificate
(window_falsifier), and the independent primary-source audit that
reproduces Rochev's own printed specializations
(independent_rochev_audit). main.py aggregates with content-sense
gates (exit 0 = green).

***

**Status: open. Tier 0 — candidate throughout; nothing here is a
claim of record. The window is COMPUTED and contains the whole
corridor; two conditionalities ride every irrationality clause: the
imported theorem (Rochev 2011 Theorem 1.1 — UNVERIFIED-IMPORT:
statement verified from the primary page images, proof unaudited on
this tree) and the ramp lead's R1(a) (frozen tier-0 carrier, cited
never promoted). Map-gap service: the theta flank's corridor-close
path (independent of g1/g2). Consumption discipline: the theta family
pages
([[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]])
are cite-only here; this route consumes their displays and the
published theorems, and mints nothing.** Printed base: Rochev, Izv.
Math. 75:1 (2011) 177–221 (the p-adic m-point cyclotomic-Hankel
print — Theorem 1.1); Bézivin 1988 (the v_n construction);
Krattenthaler–Rochev–Väänänen–Zudilin (the Archimedean q-series
Hankel window print, "KRVZ"); the window and threshold arithmetic of
Amou–Matala-aho–Väänänen 2007 and Sorokin–Väänänen 2007.

## The instrument

The mechanism, as printed: (i) Bézivin's `v_n` construction and the
Hankel determinant `D_n` are algebra over `Q(q, α, μ)` — place-free;
(ii) the cyclotomic content of `D_n` (`Φ_j(q)`-factors) is algebra in
q — place-free; (iii) only the size fight picks completions. The
contradiction template is the fundamental inequality `|N|₂·|N|∞ ≥ 1`
for a nonzero integer N. At the corridor instances `q = 3^c/2^{c+h}`
(the value μ assumed rational — rationality makes it bi-completion,
exactly what the method needs): `D_n` cleared to an integer is
2-adically small (the assumed-vanishing linear form and the series
tails converge at `w = 2` since `|q|₂ > 1` — the same shape as the
printed archimedean smallness), archimedean-bounded via heights, and
divisible by the detected cyclotomic factors `C_n`, which homogenize
to integers `Φ_j(3^c, 2^{c+h})` that are **2-adic units**
(`Φ_j(a,b) ≡ a^{φ(j)} ≢ 0 mod 2` for odd a, even b) of full
archimedean size. With `N = D_n/C_n`:
`|D_n|₂ = |N|₂ ≥ 1/|N|∞ ≥ |C_n|/|D_n|∞` — the cyclotomic dividend
enters the 2-adic fight undiminished; it pays archimedean size, which
is precisely the 2-adic fight's cost side.

## The window, computed (candidate; the instrument is a located print)

There is no transposition to perform: **Rochev, *On linear
independence of values of certain q-series*, Izv. Math. 75:1 (2011)
177–221, Theorem 1.1 is already a `p`-adic, `m`-point,
cyclotomic-Hankel theorem.** Its `M` is every valuation of `K`; its
abstract states the results hold "in both the Archimedean and p-adic
cases"; its proof's size bookkeeping carries `|·|_w` and `H_w`
uniformly. A survey line recording "no located print covers the
strip" is therefore **false on the 2-adic side**; the survey's
archimedean-place line (SV 2007, a print stated at every place `v`
with `|q|_v < 1`, terminating on the strip's lower boundary; the open
problem named on page 49 of
[[../library/vaananen_2009_arithmetic_properties_qseries/_index|Väänänen (2009)]],
not in an AMV remark — the held AMV print has no Remark 3) stands.

At `P(y) = y`, `Q(x) = 1`, `w = 2`, `m = 2`, `s_1 = s_2 = 1` the
theorem's constants are exactly

    d = 1,  s = 2,  α = (2s + 1/d)/(6s²) = 5/24,
    β = (2s + 3/δ₀)/(6(s + 1/δ₀)²) = 7/54   (δ₀ = ord_{y=0} y = 1),
    Γ = β + Z(4,3) + Z(4,4) = 175/864 − G/(2π²) = 0.15614293720744977…,

`G` Catalan's constant, `Z(a,b) = π^{-2} Σ_{n≥0} ⌊an+b⌋^{-2}`, so
`2d/3 + α = 7/8` and condition (1.13) reads

> **Λ < (7/8)/(2/3 − Γ) = 1.71392620853659896…**,  Λ = log H(q)/log|q|₂.

For `q = 3^c/2^{c+h}` with `c, h ≥ 1` one has `|q|₂ = 2^{c+h} > 1`,
`H(q) = max(3^c, 2^{c+h})`, and on the corridor `0 < h/c < log₂3 − 1`
(exactly `3^c > 2^{c+h}`, exactly DIV\*) `Λ = c·log₂3/(c+h) < log₂3`.
Hence the window is a **lower** threshold in the strip coordinate
`τ = 1/Λ = (1+h/c)/log₂3`:

> **τ > τ₀ := (8/7)(2/3 − Γ) = 0.583455690810533589…**

and the corridor is `1/log₂3 = 0.630929753571… < τ < 1`. **The window
contains the whole corridor**, with an all-integer certificate that
uses no decimals:

    τ₀ < (8/7)(2/3 − 7/54) = 116/189 < 5/8 < 1/log₂3,

the last step being `3^5 < 2^8`. Equivalently the decisive exponent of
the printed proof, `E = 7/8 − (2/3 − Γ)Λ`, is bounded below by
`7/8 − (29/54)(8/5) = 17/1080 > 0` throughout.

**Orientation warning — load-bearing.** The strip pages' sub-strip
formula `h/c < log₂3/reach − 1` presumes an **upper** window
`τ < reach`. This window is a lower threshold; the corresponding
condition is `h/c > τ₀·log₂3 − 1`, whose right side is negative, so
every corridor pair satisfies it. Reading the window as an upper one
turns a whole-corridor statement into a false no-coverage verdict.

Theorem 1.1's remaining hypotheses hold for all positive
`c, h, d₀, g₀`: `P(n,q^n)Q(n) = q^n ≠ 0`; `d = deg_y P = 1 ≥ 1`; the
points `α₁ = ρ = 2^{d₀+g₀}/3^{d₀}` and `α₂ = ρ/2^h` are nonzero
rationals with `α₁/α₂ = 2^h ∉ q^ℤ` (a power `q^n` has `v₃ = cn`, so
`v₃ = 0` forces `n = 0` and `q⁰ = 1 ≠ 2^h`); and condition (ii)
`α_j ∉ P(0)q^{ℤ_{>0}}` is just `α_j ≠ 0` because `P(0) = 0`. With
`d = 1` and `s_j = 1` the conclusion's index set is exactly
`{1, f_q(α₁), f_q(α₂)}`.

Consequently, with the ramp lead's **R1(a)** identity
`ν(v) = −1 − ρ[f_q(ρ) − 2^{−g₀}f_q(ρ2^{−h})]` (cite-only; frozen), a
rational value of `ν(v)` would give the relation
`(r+1)·1 + ρ·f_q(α₁) − ρ2^{−g₀}·f_q(α₂) = 0` whose `f_q(α₁)`
coefficient is `ρ ≠ 0` — nontrivial, contradicting the independence.
So `ν(v) ∉ ℚ` on **every** corridor fiber of the R1 family.

**Robustness note.** The corridor is not the binding hypothesis: off
the corridor (`2^{c+h} > 3^c`) one has `H(q) = 2^{c+h}` and
`Λ = 1 < 1.7139`, so (1.13) holds for every positive `(c,h)`. The
corridor is what makes R1(a) the relevant identity, not what the
theorem needs.

**Measure honesty — the trade this closure makes.** Theorem 1.1's
quantitative part is `|L|₂ ≥ |η|₂ exp(−(C₀+ε)(log H)^{3/2})`; at
`d = 1` its constant simplifies to
`C₀ = (7/8)√Λ/(E^{3/2}√(c·log 3))`, e.g. `C₀ = 6.7709661515` at
`(c,h) = (30,1)`. That is **weaker than every polynomial bound**,
whereas the θ\*-half already carried VW's polynomial
`|L|₂ > Λ·H^{−1−θ−ε}`. The whole-corridor extension is therefore
**qualitative only**: on `0 < h/c ≤ θ*` there is irrationality and
no usable linear-independence measure. Any rate-currency consumer
(the rank-1 `break_ledger_rate` door) reads this as a live demand,
not as coverage.

The family's H1 boundary is `3c > 2h`, and TIF\*_min holds restricted
to the whole R1 family (P6/P7 on
[[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|the perimeter lead]],
candidate proofs: P6 unconditional, P7 conditional on the Rochev import
and R1(a)).

## Frame correction — the corridor is DIV\*, and the target does not consume DIV\*

[[theory/spine_potential/L687_tape_form_g1_horn_minimal/_index|L687]]
(kernel-backed `Collatz.L601.l527_iff_tifStarMinimal`) makes L527
equivalent to TIF\*_min and records that **no DIV\* hypothesis occurs
in the tape form**. The escape corridor is exactly DIV\*
(`0 < h/c < log₂3 − 1 ⟺ 3^c > 2^{c+h}`), so the corridor is not the
index set this closure should be stated against. Since (1.13) holds
on the whole positive `(c,h)` quadrant (see the robustness note
above: off the corridor `Λ = 1`), the correct statement of the
closure is:

> **`ν(v) ∉ ℚ`, hence `ν(v) ∉ ℤ_{≥0}`, for EVERY positive
> `(d₀, g₀, c, h)`.**

The residual question is not corridor membership but `H1` membership:
TIF\*_min is conditioned on `H1(w)`, so the widening is progress
exactly where `H1` holds. **For which positive `(d₀,g₀,c,h)` does
`H1` hold for the R1 word — in particular off the corridor?** —
positional, decidable per `(c,h)` from L577(C)'s closed anchor form;
R1(c)'s territory on the frozen ramp lead. This replaces the
sub-strip language, which belongs to the corridor frame. The answer
is P6 on
[[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|the perimeter lead]]:
`WordH1` holds exactly on `3c > 2h`.

## Context walls (why this is the live shape on the flank)

- The three-print second-kind-Padé wall (VW 1989 Satz at ℓ = 2;
  VW 1991 D-point; the SV 2007/Rochev M-formula) terminates exactly
  ON the strip's lower boundary: the SV 2007 specialization has
  `M̃ = 17`, `M/(M−1) = (√17+1)/4 ∈ (1.280776250, 1.280776500)` — the
  strip's |λ| infimum precisely (exact-rational certification, no
  floats in the decisive comparisons). On the **Archimedean** side no
  print covers any sub-region of the strip; the strip instantiates
  the field's own named open problem (removing "q nearly an integer":
  Väänänen (2009), page 49, in the letter Q, not an AMV remark; the
  held AMV print has no Remark 3). On the **2-adic** side the m-point
  instrument
  is a LOCATED PRINT — Rochev 2011 Theorem 1.1 — so novelty language
  about a "transposition" is forbidden on this flank; the corpus-new
  content is the application to R1's identity plus the perimeter
  measurement
  ([[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|the perimeter lead]]).
  The VW 1991 D-point print is carded at
  [[../library/vaananen_wallisser_1991_jnt/_index|Väänänen–Wallisser (1991)]],
  claims checked there for Theorem 1 (page 226; proof unread); its
  [[../library/vaananen_wallisser_1991_jnt/theorem_1|Theorem 1]] page
  carries the ramp lead's transcription and the zbMATH review's
  statement, each checked clause by clause against the print.
- The S-unit wall: any instrument whose q-hypothesis implies
  `|q|∞ ≤ 1` (one-big-place: Bézivin, André, Rochev's S-unit line,
  every integer-q print) is unusable on ANY theta ray inside DIV* —
  that hypothesis is the exact negation of DIV*
  ([[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s display). The
  cyclotomic-Hankel frame at rational two-place-big q is the one
  surveyed mechanism that is not S-unit-shaped.
- Gated companion: the folded one-value Bézivin variant (run the
  Hankel machinery on the folded Mersenne series, m = 1) breaks
  Bézivin 1988's algebraic-integer hypothesis at `θ₂ = 2^{−h}`; its
  named test — is integrality load-bearing in the determinant half or
  only the size half? — waits on this route's frame.
- Source provenance: Rochev, Izv. Math. 75:1 (2011) 177–221 — the
  retrieval is made; the statement is verified from the primary page
  images (the proof is unaudited on this tree — UNVERIFIED-IMPORT).
  The inspected copies are held on
  [[../library/rochev_2011_q_series_linear_independence/_index|the source card]].

## The corridor-close map

1. **[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] (proved,
   tier 0)** — the tape form: ν(w)-integrality is the single
   non-positional input; the corridor's theta rays are the named
   fiber family.
2. **[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]
   (proved, tier 1)** — the anchor form ties the corridor's schedule
   words to the H1 demand in TENDING form.
3. **The ramp lead's R1(a)/(b) reductions (cite-only; frozen)** — the
   θ*-half of the corridor rides R1(b) on the printed VW theorems as
   already recorded there.
4. **CLOSED for the named R1 fibers (candidate, conditional; owner:
   the theta flank)** — Rochev 2011 Theorem 1.1 at the 2-adic place,
   `m = 2`, `s_1 = s_2 = 1`, makes `1, f_q(α₁), f_q(α₂)` linearly
   independent over `ℚ` throughout `0 < h/c < log₂3 − 1`, so R1(a)
   gives `ν(v) ∉ ℚ` on the whole corridor. The increment over the
   corpus is the low sub-corridor
   `0 < h/c ≤ θ* = ((√17−1)/4)·log₂3 − 1`; the θ\*-half was already
   R1(b)'s, on a strictly **stronger** (polynomial) measure.
   Conditionalities: the imported theorem's proof is unaudited on
   this tree; R1(a) is frozen tier-0. Fiber currency on named rays —
   never a law on the residual cell.
5. **Honest residual: the general-word transfer** — no print states
   irrationality/non-integrality/measure for exponent words
   constrained only by growth/density of the DIV*∧H1 type with linear
   coefficient heights (six nearest misses, each failing exactly one
   hypothesis); closing the corridor closes named rays, never the
   whole cell — the residual stands as genuinely new mathematics.
   The residual is MEASURED: the instrument family reaches period-1
   (two-point) quasi-affine schedules only, and the H1-relevant
   uncovered low band swallows the corridor as the schedule period
   grows
   ([[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|the perimeter lead]]).

## Sign-site, ghost, fences

Sign-site: the q-inhomogeneity `f(qz) = zf(z) + 1` seeding the `v_n`
construction, the Mersenne numerators of the corridor seeds, and the
cyclotomic units' oddness. Ghost verdict: ghost-immune by
construction — the instrument consumes integrality of ν(w), and the
L34 ghost carries no integer 2-adic address. Fences:

- H1 enters only in the TENDING form.
- The frozen theta pages are cited, never edited.
- Nothing here states a law on the whole residual cell (fiber
  currency on named rays).
- The type-(19) cut-criterion lane stays walled.
- Constants imported from this print are read from rendered pages,
  never from extracted text: PDF text extraction flattens
  (1.9)/(1.10)'s stacked fractions (the flattened misreading
  `α = 2s + 1/d = 5` inflates the threshold from 1.7139 to about
  13.3 — a fictitious margin). Standing cheap check: the (1.8)–(1.13)
  machinery must reproduce Rochev's own printed Corollary 1.1
  (`Λ < 12/5`) and Remark 1.2 (`Λ < 45/28`) — both reproduced in
  `evidence/`.

## Evidence contract (implemented in `evidence/`)

`evidence/main.py` exits non-zero when any of the following is
perturbed (all exact-rational; no floating point in a decision):

- `α = 5/24`, `β = 7/54`, `2d/3 + α = 7/8`,
  `Γ = 175/864 − G/(2π²)`;
- the chain `τ₀ < 116/189 < 5/8 < 1/log₂3` and its integer witnesses
  `3^5 < 2^8`, `945 > 928`;
- `Γ = 7/54 + Z(4,3) + Z(4,4)` re-derived from definition (1.7)
  rather than asserted as a closed form (`Σ(4n+4)^{-2} = π²/96`,
  `Σ(4n+3)^{-2} = π²/16 − G/2`);
- the dividend-drop control `Γ = 0 ⟹ τ₀ = 16/21`, with
  `2^{21} < 3^{16}` showing a nonempty corridor segment is lost, and
  `τ(30,1) < 31/45 < 16/21` from `3² > 2³`;
- the `Λ`-side sweep: `3^{116c} < 2^{189(c+h)}` for every corridor
  pair with `c ≤ 120`, plus the off-corridor `λ = 1 < T` leg so the
  quadrant statement is gated, not merely asserted.

Boolean result fields are **computed**, never hardcoded literals, and
the run asserts on computed values (the recorded evidence-gating
banned move).

## Re-run

```sh
python3 evidence/main.py
```

Exits 0 only if all three drivers pass their content-sense gates.
