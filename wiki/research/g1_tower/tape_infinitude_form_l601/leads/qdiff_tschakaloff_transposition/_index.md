---
name: research/g1_tower/tape_infinitude_form_l601/leads/qdiff_tschakaloff_transposition
desc: |
  The 2-adic Tschakaloff transposition, recorded as a candidate:
  Zudilin's completion-agnostic approximants transpose to Q_2 with the
  same golden window, and the Collatz pair (3,2) sits INSIDE it
  (ω₂ = log₂3 < 144/89 at shift β = 3/5; 30/30 exact valuation
  identities and the controls machine-checked). Candidate only: the
  cut_criterion_wall fence stands (ladder-exactness; no +1 site), and
  the transposition awaits fresh-context verification (the R2
  reopening event).
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T12:10:00Z
updated: 2026-10-19T01:45:17Z
---

# research/g1_tower/tape_infinitude_form_l601/leads/qdiff_tschakaloff_transposition

[[research/g1_tower/tape_infinitude_form_l601/leads/_index|..]]

[[research/g1_tower/tape_infinitude_form_l601/leads/qdiff_tschakaloff_transposition/evidence/_index|evidence/]]: Exact-integer check of the 2-adic Tschakaloff transposition: A_n, B_n
integrality under Zudilin's clearing at (3,2), the predicted 2-adic
valuation identity exact on all 30 rows, margin signs (fence slice
negative, golden corridor positive, out-of-window pair hugely
negative, below-3/2 pair positive), the q1-clearing mutation firing
with denominator exactly 3^36, and the window certificates
3^5 < 2^8, 3^89 < 2^144. main.py exits 0 iff every check is green.

***

**Status: open lead (tier 0, author-recorded). The candidate proof has
had no non-author audit; this page records the candidate exactly as
its transcription of the published algebra and the attached exact
checks warrant it.**

## The candidate (the transposed criterion)

Zudilin's elementary construction for the Tschakaloff series
`T_q(z) = Σ_{n≥0} z^n q^{−n(n−1)/2}` (arXiv math/0506086, read whole;
its approximants are Tschakaloff 1919's and Bundschuh 1974's own) is
completion-agnostic algebra: integer forms `Ĩ_n = B_n·T_q(z) − A_n`
via the clearing at display (9), with only the SIZE estimates picking a
place. Transposed to `Q_2` (`q = M/2^e`, `M` odd; smallness measured
2-adically, where ultrametric strict domination makes nonvanishing
automatic; heights archimedean; collision via `|N| ≥ 2^{v₂(N)}` for
`0 ≠ N ∈ Z`), the irrationality criterion is

    ω₂ < F(β) = (1+β)(3+β)/(β² + 2β + 2),

with `F(0) = 3/2` (the Szász slice) and `max F = φ` at
`β = (√5−1)/2` — the same golden optimum as the archimedean case. The
Collatz pair `(3,2)` has `ω₂ = log₂3`, and

    3/2 < log₂3 < 8/5 ≤ 144/89 < φ,

integer certificates `2^3 < 3^2` (the pair beats only the β = 0
slice), `3^5 < 2^8`, `3^89 < 2^144` (`F(3/5) = 144/89 > log₂3`): the
pair is INSIDE the transposed window at `β = 3/5`. **Candidate status:
the transposition is ~10 lines over the published algebra plus the
attached exact checks — a mint, not a citation** (every published
window T1–T4 below is stated at the archimedean place only, where
`(3,2)` as `q = 3/2` has `γ = 1/log₂3 > γ₀` and is NOT covered).

Machine face (`evidence/main.py`, exit-determining): `A_n, B_n`
integral under the clearing at `(3,2)`; the predicted valuation
`v₂(Ĩ_n) = e(n² + nm) + e(n+m)(n+m+1)/2` EXACT in 30/30 rows; margins
`v₂ − log₂ max(|A_n|,|B_n|)` negative on the β = 0 slice (trending to
`(3/2 − log₂3)n² = −0.0850·n²` bits — the fence's certificate,
empirically), positive at every tested `n` for `β = 3/5` and `55/89`
(trending to `+0.0588·n²`); the out-of-window pair `(7,2)` fails at
`≈ −2·n²`; the below-3/2 pair `(5,4)` passes even at `β = 0`; the
mutation control fires (dropping the `q1^{m(m−1)/2}` clearing factor
leaves denominator exactly `3^36` at `(n,m) = (16,9)` — the clearing
is sharp).

## Why it lands on this ladder

L601's tape-infinitude form prices `ν(w) ∉ Z_{≥0}` questions; for
DESIGNED word families whose exponent streams are exact geometric-node
ladders, `ν(w)` is a value of a fixed q-difference solution — exactly
the object class this criterion covers. Two structural reasons to hold
the candidate here rather than discard it with the walled q-difference
route:

1. **The criterion shape is the unique on-file survivor of the
   cut_criterion_wall's unwalling clause**: its archimedean side prices
   CONSTRUCTION-OWNED heights (`3^{1.809·n²}`), never the orbit's own
   deficit — the only criterion shape on file compatible with "survives
   `H_n` bounded". If a bridge object carrying a +1 site ever exists,
   this is the shape it plugs into.
2. The transposed window fact re-prices any future 2-adic q-series
   import: the published exponent arithmetic does NOT protect the
   fence (the corridor `(3/2, φ)` is the published construction's own,
   predating the fence), so the fence's honest grounds are
   ladder-exactness and the absent +1 site — as its corrected text
   records.

## Fence discipline (nothing entered)

This page does not reopen the q-difference route. The
[[research/spine_potential/g1_tower_kill_l527/leads/cut_criterion_wall/_index|cut_criterion_wall]]
fence stands on its corrected grounds: every theorem in the class is
about values of FIXED q-difference solutions on exact q-power ladders
(an exactly-linear Collatz exponent stream is an eventually periodic
word — no enemy), and none reads a Collatz sign site. Reopening events
as recorded on
[[research/spine_potential/g1_tower_kill_l527/leads/qdifference_window_correction/_index|the
window correction lead]], where the wall lead places them: R1 (a
published p-adic-place window covering `ω₂ = log₂3` — of its named
candidates D2 and D3 below, D2 is retired negative and D3 gives no
Tschakaloff window,
and the Väänänen–Wallisser prints under Published anchors cover the
pair), R2 (fresh-context verification of THIS transposition — the
audit this candidate awaits), R3 (a non-stationary-ladder construction — the
Hecke–Mahler genre at the 2-adic place, a separate research program in
its own right; the 2022 Bugeaud–Laurent Hecke–Mahler transcendence is
archimedean-only, and the genre's linear schedules are e.p. words in
any case). Lens honesty: the machinery's arithmetic sites are the
q-factorial carries `3^i − 2^i` (the cleared `q^i − 1`; 2-adic UNITS
at `(3,2)`), geometric nodes, and triangular exponents — it reads no `v₂(x+1)`, no Mersenne
carry, no pd conditioning; it cannot distinguish genuine T from the
L34 ghost, and no direct horn use is possible or asserted.

## The transcription shelf (pins and debts)

- **T1 (read whole, primary):** Zudilin, arXiv math/0506086 — the sole
  theorem (window `γ < γ₀ = (3−√5)/2`, i.e. `ω < φ`, with the
  quantitative measure), the Szász β = 0 attribution, and the
  provenance sentences tying the approximants to Tschakaloff 1919 and
  Bundschuh 1974 Satz 2.
- **T2 (carried via T1's attribution):** Tschakaloff, Math. Ann. 80
  (1919) 62–74 — read as the Göttingen scan on
  [[../library/tschakaloff_1919_arithmetic_properties_theta_series/_index|the
  Tschakaloff (1919) card]] (page images, no text layer; Satz I–II and
  the window displays claims checked there, not consumed by this lead,
  which uses T1's re-proof); Bundschuh, Portugal. Math. 33
  (1974) 1–17 — primary text not fetched (debt D1, Bundschuh alone;
  low priority: T1 re-proves both with the same construction).
- **T3:** Leinonen, arXiv 1312.3819 — Baker-type measures for
  generalized Heine series; windows `Γ(1,1) ≈ 0.0486` (`ω < ≈1.05`),
  far below the corridor; archimedean only.
- **T4:** Zudilin, arXiv 1601.02688 (generalized q-logarithm — the
  linear-exponent class): integer base only (`γ = 0`); no
  rational-base window in print for that class.
- **T5 (debt D2, held, claims checked on its card, unread here;
  attribution checked on the print):** Amou–Matala-aho–Väänänen, Acta Arith. 127
  (2007) 309–335 — publisher PDF (CC-BY) held on
  [[../library/amou_matala_aho_vaananen_2007_siegel_shidlovskii_qdifference/_index|the
  Amou–Matala-aho–Väänänen (2007) card]]. Theorem 5.1 (pages 319–320)
  states its linear-independence measure for values in `K_v` at any
  place `v` of the algebraic number field `K` with `‖q‖_v < 1`, finite
  or infinite (Section 5, page 318; the worked cases on page 320
  include the infinite place and `K = Q, v = p`), so the secondary
  snippets' archimedean AND p-adic attribution is confirmed at the
  statement level. The card records the hypotheses and window (5.4)
  and re-evaluates the printed formulas at the Tschakaloff
  parameters: the grid maximum of `B(ϱ₀)/A(ϱ₀)` is `≈ 1.0725` at
  `(s, m) = (1, 1)` and smaller at `m = 2, 3, 4`, every value below
  `log₂3`, so D2 is retired negative, as
  [[research/spine_potential/g1_tower_kill_l527/leads/qdifference_window_correction/_index|L527's
  qdifference_window_correction lead]] records.
- **T6 (debt D3, carded, claims checked on its card, unread here):**
  Matala-aho, Proc. Roy. Soc. Edinburgh A 132 (2002) 639–659 — carded on
  [[../library/matala_aho_2002_diophantine_approximations_q_functional_equations/_index|the
  Matala-aho (2002) card]]. Theorems 3.1, 3.3 and 4.1 (pages 642–648)
  are stated at an arbitrary place `v` of the number field, and Example
  4.3 (page 649) names the real and p-adic cases, so the v-adic
  place-generality holds at the statement level. The card re-evaluates
  the printed window at the Tschakaloff series: its second-order
  equation `q²tφ(q²t) = (1 + qt)φ(qt) − φ(t)` has `A = 1 > B = 1/2`,
  so the hypothesis `B > A` of Theorem 4.1 (page 648) fails and the
  theorem gives no window at any place. The order-two windows that do
  contain `log₂3` (Corollary 4.5 and Example 4.6, page 650) are for
  q-exponential-type series, not the theta ladder.

D2 is retired negative and D3 gives no Tschakaloff window; the
published p-adic windows that do cover the pair are the
Väänänen–Wallisser prints recorded under Published anchors below.

## What would sharpen this

The R2 fresh-context adversarial verification of the transposition
(the awaited audit — the criterion display, the clearing integrality,
and the ultrametric nonvanishing argument, against T1's algebra as
printed); and any bridge object carrying a +1 site
into the construction-owned-heights criterion shape — the one use this
candidate is held for.

## Role as an instrument (the ramp family's engine)

**An instrument candidate, never a route.** The derivation of the ramp
family on
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|the
ramp lead]] specializes exactly this transposed criterion, and the ramp
lead's placement note shows the family supplies the two gaps the
cut_criterion_wall fence names (ladder-exactness by the collapse
identity; the +1 site as the Mersenne weight and the inhomogeneity
constant). The fence stands for general words, and this entry's own
scoping (held for the construction-owned-heights criterion shape) is
unchanged. The transposition and the ramp derivation share one
mechanism, so refuting either refutes the shared mechanism; their
fresh-context verification belongs in a single pass, and no G1 chain
consumes the criterion before that pass survives. The ramp lead
records two independent fresh-context refutation cycles survived by
its derivation, whose specialized 2-adic lemma is this criterion at
`β = 3/5`; the general transposition on this page has had none.

## Published anchors at the pair (3,2)

**Report of facts (tier 0).** The transposed window fact is no longer
the only p-adic instance of its genre at `(3,2)`: (i)
Väänänen–Wallisser, Manuscripta Math. 65 (1989), 199–212 — imported
and consumed on
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|the
ramp lead]] — and Väänänen–Wallisser, J. Number Theory 39 (1991),
225–236 (primary-read there; measure strength `θ ≈ 48.93` at
`(2/3, 2, D = 1)`; carded at
[[../library/vaananen_wallisser_1991_jnt/theorem_1|Väänänen–Wallisser (1991), Theorem 1]],
claims checked there, which carries the ramp lead's `D = 1`
transcription and the zbMATH review's statement checked clause by
clause against page 226 of the print, so the numbering, page and
constants cited here are the card's as well as the ramp lead's) are
PUBLISHED p-adic
golden-window prints on the exact theta ladder containing the pair;
(ii) Bundschuh–Väänänen,
Compositio Math. 91 (1994), Theorem 2 (`α = −1`) is a published
in-window 2-adic exponent at exactly `(3,2)` with window
`(1/2 + π⁻²)⁻¹ = 1.6630` WIDER than this mint's `φ` (neighboring
q-product ladder; no `+1` site — precedent, not a consumption path).
Consequences: the R2 fresh-context audit is no longer pivotal (the
mechanism class is published at this pair, at both qualitative and
measure strength); and any consumer wanting only
per-value exclusion on exact rays can now cite the published pair
directly, bypassing this mint — the mint's remaining marginal value is
its corpus-shaped explicit form (Zudilin's finite algebra at shift
`β = 3/5`, machine-checked valuation identities) and its role as the
engine specialization inside the ramp family's derivation.
