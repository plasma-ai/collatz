---
name: research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend
desc: |
  The printed theta theorems are quantitative and the corpus
  imported only the qualitative corollary: instantiating
  Vaananen-Wallisser's printed exponent gives effective 2-adic
  irrationality measures on both theta families, and the ramp
  lead's own exchange display converts a per-fiber measure into
  the deficit ceiling delta_2 <= (1-1/mu)K + O(1) -- the
  deficit-weighted census consumable, with no new mathematics
  between the print and the ceiling.
tags: []
sources: []
status: open
created: 2026-07-31T08:35:00Z
updated: 2026-10-07T20:30:09Z
---

# research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend/evidence/_index|evidence/]]: Exact-rational enclosure of the printed Vaananen-Wallisser exponent
at the two theta-family instantiations and the deficit-ceiling
conversion arithmetic; no floating point in the verdict path.

***

**Status: open route (tier 0; author-recorded). Map-gap service:
independent of g1/g2 — it feeds the deficit-weighted census route (its
high-deficit sector) with per-fiber currency. Consumption discipline:
the theta family pages
([[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]],
[[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]])
await outstanding literature retrievals before anything is minted from
them; this route consumes their displays and the published theorems,
and mints nothing.** Correction (2026-10-07): the surcharge question
below was carried as settled only at derivation-audit level; the
printed exponents of VW 1991 and SV 2007, as their cards read them,
both carry the finite-place `1 +`, so the YES branch (μ = 1 + θ, the
0.825K ceiling) is the prints' reading too.

## The dividend

Väänänen–Wallisser, Manuscripta Math. 65 (1989) 199–212, is a MEASURE
theorem: its Satz concludes `|L|_p > Λ·H^{−δ(p)−θ−ε}` with the
explicit printed exponent

> `θ(l,σ,γ) = (2l(σ+1) − 1 + √(1+4l²(σ+1)²)) /
>            (2 − γ(2l(σ+1) + 1 + √(1+4l²(σ+1)²)))`

and effective Λ; Väänänen–Wallisser, J. Number Theory 39 (1991)
225–236 prints a D-point p-adic linear-independence measure at
rational q under the identical threshold family (Γ(D,0)), via Stihl
Padé approximants. The 1991 paper is carded at
[[../library/vaananen_wallisser_1991_jnt/_index|Väänänen–Wallisser (1991)]],
claims checked there for Theorem 1 (page 226; proof unread); its
[[../library/vaananen_wallisser_1991_jnt/theorem_1|Theorem 1]] page
carries the ramp lead's `D = 1` transcription and the zbMATH review's
statement, each checked clause by clause against the print. The
constant-gap closure and
the growing-gap corridor on the ramp lead import only the qualitative
corollaries.
Instantiating the printed exponent at the ramp lead's own
hypothesis-checked parameters:

- constant-gap family (l = 1, σ = 0, γ = 1 − log2/log3):
  θ ∈ (47.9253, 47.9254), so the seed has effective 2-adic
  irrationality measure μ = 1 + θ + ε ≈ 49;
- corridor flagship (c,h) = (2,1) (l = 2, σ = 0,
  γ = 1 − (3/2)·log2/log3): θ ∈ (4.7143, 4.7144), so μ ≈ 5.71.

Both enclosures are certified in exact rational arithmetic
([evidence/util/vw_theta_enclosure.py](evidence/util/vw_theta_enclosure.py):
continued-fraction convergent bounds on log2/log3 and the square
roots; denominator positivity is exactly the already-certified
γ < Γ check). Transport to the seed is one line: for the R1(a)/collapse
linear form, `|ν − a/b|₂ = |L|₂/|b|₂ ≥ Λ'·max(|a|,|b|)^{−1−θ−ε}`
(division by `|b·3^{d₀}|₂ ≤ 1` only helps).

## The consumption (what it gives the kill)

The ramp lead's exchange display prices exactly this currency: a
finite 2-adic irrationality measure μ on a fiber family forces the
sub-par deficit ceiling `δ₂(w,K) ≤ (1 − 1/μ)K + O_c(1)` — with
μ ≈ 5.71 on the corridor flagship that is `δ₂ ≤ 0.825K + O(1)`
(conversion arithmetic in the same evidence leg). This is per-fiber
currency for the deficit-weighted operator's high-deficit sector —
a TAIL/rate statement on named words, quantified per-fiber; the
corridor's DIV\*∧H1 membership is the TENDING-form H1 reading via
L577(E) (tier 1). It is not a cell-wide law and overlaps no horn.

## The posed sub-problem (the route's rung)

Extend the ramp lead's closure from the qualitative corollary to the
printed measure form — a lead-level extension under the same import
discipline (VW theorems imported, not re-proved; hypothesis fidelity
for 1989 already checked at page-image level on the ramp lead) —
then hand the per-fiber ceiling to the deficit-weighted census route,
where its consumption is assessed. The remaining audit obligation is the
transport constant on the R1(a) form (coefficient height of the collapse
identity's linear form in terms of a, b), an algebra check, not new
mathematics.

**The VW 1991 obligation compresses to one bit — the surcharge
question.** Triangulating the 1989 Satz, Rochev's primary
(arXiv:1006.5413, in hand, self-contained), and the zbMATH review of
Sankilampi–Väänänen 2007 through the lane identity `θ = (M−1)/(1−Mγ)` with
`M = 1/Γ(D,0)`: the whole remaining D-point debt is whether the
finite-place exponent carries the structural `δ(p) = 1` surcharge.
If YES, μ ≈ 5.714 at the corridor flagship (θ enclosure (4.7143,
4.7144), the certified row above) and the 0.825K ceiling stands —
the review-level reading closes confirmatory. If NO, μ = θ ≈ 4.7143
and the ceiling SHARPENS to `δ₂ ≤ 0.7879K + O(1)` — 3.7 points. The
bit was posed as settleable without the 1991 text (since held; see the
caution closing this paragraph): a day-sized
refutation-charged derivation audit of Rochev 2010 at w = 2, or a
page read of the Result. Math. 50 (2007) 141–153 print, held on
[[../library/sankilampi_vaananen_2007_heine_series_algebraic_points/_index|its card]]
and claims checked there for Theorem 1 with (5)–(8) and θ, proof unread
(a read target superseding the J. Number Theory 39 (1991) 225–236
scan).
Import-target repoint, same school, superseding: SV 2007 states
general K AND general place with the measure included, so the
obligation points there rather than at VW 1991 (both prints are
held on their cards; see the caution closing this paragraph); the
bridge is a hypothesis-fidelity check against the held print, zero
new mathematics.
Fetch status — MET at holding level, the card's reading at
claims-checked grade: SV 2007 is pinned exactly (O. Sankilampi, K.
Väänänen, "On the values of Heine series at algebraic points", Result.
Math. 50 (2007), 141–153, DOI 10.1007/s00025-006-0240-2; the
publisher's PDF is held on its card, claims checked there for Theorem 1
with its window (5), M from (6)–(7), the measure (8) and θ on page 142,
proof unread), and
the zbMATH review's transcribed M-formula anchors the triangulation:
`M = 1/Γ(D,0)` exactly (minimal case `M = φ² = 2.618…`, window
`φ = 1.618…` covering `ω₂ = L3` — the golden window; two-point/
derivative/`d = 2`/`n = 1` cases all drop below `L3`, with `M̃ = 17`
and `M/(M−1) = (√17+1)/4` reproducing the strip-infimum row to the
digit, and `θ = (M−1)/(1−Mγ)` reproducing the corridor-flagship and
constant-gap enclosures). The publisher abstract confirms archimedean
AND p-adic cases with a measure given. The printed measure EXPONENT,
read on the card (claims checked: (8) and θ on page 142): over K = Q at
a finite place the factor max{1, |V|_v} is 1 and (8) has exponent
`1 + (M−1)/(1−Mg)` in `max_i |V_i|`, g the window variable — the YES
branch, at the card's claims-checked grade (a reading of the print,
proof unread). Caution from the card: this paragraph
treats the paper as walled, though the ramp lead transcribed Theorem 1
at `D = 1` (as
[[../library/vaananen_wallisser_1991_jnt/theorem_1|the card records it]]),
and that transcription's exponent `θ = 1 + (1+√5)/(2 − γ(3+√5))`
already contains the "+1" the surcharge question asks about — a
comparison of records, not a reading of the print. The 1991 paper's
open-archive PDF is held on
[[../library/vaananen_wallisser_1991_jnt/_index|its card]], claims
checked there for Theorem 1 (page 226; proof unread), with the printed
exponent `θ(γ, D) = 1 + θ_1989(D, 0, γ)` recorded in the card's digest
— the same total exponent `δ(p) + θ` as the 1989 SATZ at a prime, so
VW 1991's own print also reads YES at claims-checked grade.

The fiber-currency path this route carries, end to end: the tape
form fixes ν(w)-integrality as the single non-positional input
([[theory/g1_tower/L601_tape_infinitude_form/_index|L601]], proved, tier 0);
this route converts printed theta measures into per-fiber deficit
ceilings; the surcharge bit fixes the exponent; the census route
assesses consumption; the honest residual is the general-word transfer
— no print covers exponent words constrained only by growth/density
of the DIV\*∧H1 type with linear coefficient heights (six nearest
misses, each failing exactly one hypothesis: sub-lacunarity with
heights, integer-q with place and band, S-unit streams, ladder-only
windows, geometric exponents, unit weights at the archimedean
place) — recorded as genuinely new mathematics, never assumed.

**The bit, answered at derivation-audit level: YES — δ(p) = 1 is
structural at finite places** for the whole integer-form endgame
family. Grounds, each checkable in the cached primaries: (a) at a
finite place the floor comes from the product formula, which charges
the target row's archimedean height `max(|A₀|, H)` exactly once — the
archimedean fight's `|nonzero integer| ≥ 1` floor is the only free
one; (b) Rochev's own printed finite-place endgame (arXiv:1102.2014,
proof of [[../library/rochev_2011_finite_place_measures/theorem_1|Thm 1]],
carded with claims checked) carries the `(H_w(L)·H(A))^{−1}` factor
verbatim — the page-10 display is printed as quoted and holds at every
place `w`, Archimedean included; the `δ(p) = 1` inference is this
route's, not the print's;
(c) the p-adic Dirichlet floor is `H^{−(m+1)}` against `H^{−m}`
archimedean. Consequently μ = 1 + θ at finite places; at the corridor
flagship μ ∈ (5.7143, 5.7144) — the mirror of the certified θ
enclosure above — the 0.825K ceiling stands, and the surcharge
question closes in the confirmatory direction; the sharpening branch
(δ₂ ≤ 0.7879K + O(1)) would need an endgame that never pays the A-row's
archimedean height, against the product formula. Scope: a
derivation-audit verdict on the method family (VW 1991's Stihl–Padé
proof is one member), not a
page-image of the Satz; the printed statements of VW 1991 (Theorem 1,
page 226) and SV 2007 (Theorem 1 with (5)–(8) and θ, page 142), each
read on its card at claims-checked grade with proofs unread, carry the
same `1 +` at a finite place. Companion mechanism
law, machine-checked at the flagship modulus (exact 2-adic Hankel
valuations `3n²(n+1)/2`; ultrametric
dividend cashing `|Φ_l(q)|₂ = |q|₂^{φ(l)}`): for two-place-big
rational q the transposed 2-adic window and exponent are the exact
γ → 1−γ mirror of the printed archimedean ones — verified
term-by-term on the 1006.5413 M-window, the VW Γ(ℓ,0) lane identity,
and the KRVZ A/B/C ledger; a mechanism-family statement, never a
general principle.

## Conditionality and fences

Conditional on the published VW proofs exactly as the ramp lead's
closure is; no novelty claim (the theorems are print; the
instantiation and the ceiling conversion are the corpus's); fiber
currency only — nothing here states a law on the whole residual
cell; sign-site as on the ramp lead (the q-inhomogeneity constant 1
and the Mersenne prefactor), ghost-opaque (integrality-consuming).

## Assessment

Fiber currency for the deficit-weighted census's high-deficit sector.
The dividend is exactly what the deficit route can consume: per-fiber
effective measures with the ceiling conversion already worked out, and
no new mathematics between the print and the ceiling. Relation to the
reach boundary, pinned: the measures μ ≈ 49 and μ ≈ 5.71 bound NAMED
fibers, while
[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/_index|theta_reach_boundary]]
measures the whole mechanism's perimeter — the two compose, and neither
substitutes for the other.
