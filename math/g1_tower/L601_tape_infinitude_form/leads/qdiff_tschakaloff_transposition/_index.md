---
name: g1_tower/L601_tape_infinitude_form/leads/qdiff_tschakaloff_transposition
desc: |
  The 2-adic Tschakaloff transposition, filed durably as a candidate:
  Zudilin's completion-agnostic approximants transpose to Q_2 with the
  same golden window, and the Collatz pair (3,2) sits INSIDE it
  (ω₂ = log₂3 < 144/89 at shift β = 3/5; certificates 3^5 < 2^8,
  3^89 < 2^144; 30/30 exact valuation identities, margin signs and the
  q1-clearing mutation all machine-checked). Candidate only: the
  cut_criterion_wall fence stands (ladder-exactness; no +1 site); the
  fresh-context verification of the transposition is the R2 event, its
  audit commissioning the front's.
tags: []
sources: []
status: open
created: 2026-07-30T12:10:00Z
updated: 2026-07-31T23:12:00Z
---

# g1_tower/L601_tape_infinitude_form/leads/qdiff_tschakaloff_transposition

[[g1_tower/L601_tape_infinitude_form/leads/_index|..]]

[[g1_tower/L601_tape_infinitude_form/leads/qdiff_tschakaloff_transposition/evidence/_index|evidence/]]: Exact-integer check of the 2-adic Tschakaloff transposition: A_n, B_n
integrality under Zudilin's clearing at (3,2), the predicted 2-adic
valuation identity exact on all 30 rows, margin signs (fence slice
negative, golden corridor positive, out-of-window pair hugely
negative, below-3/2 pair positive), the q1-clearing mutation firing
with denominator exactly 3^36, and the window certificates
3^5 < 2^8, 3^89 < 2^144. main.py exits 0 iff every check is green.

***

**Status: open lead (tier 0, author-recorded; scout filing by routing
confirmation — the front grades at intake, and the non-author audit of
the candidate proof is the front's to commission after this filing
merges). The routing docket's designation for this item ("p8") is
carried for reconciliation; this page records the candidate exactly as
the scout's transcription scratch warrants it, and the router's fuller
statement, if any, supersedes at grading.**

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
the candidate here rather than discard it with the lane:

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

This filing does not reopen the q-difference lane. The
[[spine_potential/L527_g1_tower_kill/leads/cut_criterion_wall/_index|cut_criterion_wall]]
fence stands on its corrected grounds: every theorem in the class is
about values of FIXED q-difference solutions on exact q-power ladders
(an exactly-linear Collatz exponent stream is an eventually periodic
word — no enemy), and none reads a Collatz sign site. Reopening events
as recorded there: R1 (a published p-adic-place window covering
`ω₂ = log₂3` — the named candidates are the two unread sources below),
R2 (fresh-context verification of THIS transposition — the audit this
filing stages), R3 (a non-stationary-ladder construction — the
Hecke–Mahler genre at the 2-adic place, priced separately as a research
program; the 2022 Bugeaud–Laurent Hecke–Mahler transcendence is
archimedean-only, and the genre's linear schedules are e.p. words in
any case). Lens honesty: the machinery's arithmetic sites are the
q-factorial carries `q^i − 1` (2-adic UNITS at `(3,2)`), geometric
nodes, and triangular exponents — it reads no `v₂(x+1)`, no Mersenne
carry, no pd conditioning; it cannot distinguish genuine T from the
L34 ghost, and no direct horn use is possible or asserted.

## The transcription shelf (pins and debts)

- **T1 (read whole, primary):** Zudilin, arXiv math/0506086 — the sole
  theorem (window `γ < γ₀ = (3−√5)/2`, i.e. `ω < φ`, with the
  quantitative measure), the Szász β = 0 attribution, and the
  provenance sentences tying the approximants to Tschakaloff 1919 and
  Bundschuh 1974 Satz 2.
- **T2 (carried via T1's attribution):** Tschakaloff, Math. Ann. 80
  (1919) 62–74; Bundschuh, Portugal. Math. 33 (1974) 1–17 — primary
  texts not fetched (debt D1, low priority: T1 re-proves them with the
  same construction).
- **T3:** Leinonen, arXiv 1312.3819 — Baker-type measures for
  generalized Heine series; windows `Γ(1,1) ≈ 0.0486` (`ω < ≈1.05`),
  far below the corridor; archimedean only.
- **T4:** Zudilin, arXiv 1601.02688 (generalized q-logarithm — the
  linear-exponent class): integer base only (`γ = 0`); no
  rational-base window in print for that class.
- **T5 (debt D2, unread — paywalled):** Amou–Matala-aho–Väänänen,
  Acta Arith. 127 (2007) 309–335 — secondary snippets attribute
  archimedean AND p-adic linear-independence measures; UNVERIFIED.
- **T6 (debt D3, unread):** Matala-aho, Proc. Roy. Soc. Edinburgh A
  132 (2002) 639–659 — the found candidate for v-adic
  place-generality.

D2/D3 are the only located candidates for a genuinely p-adic published
window; their retrieval is the R1 event's whole content.

## What would sharpen this

The R2 fresh-context adversarial verification of the transposition
(the staged audit — the criterion display, the clearing integrality,
and the ultrametric nonvanishing argument, against T1's algebra as
printed); D2/D3 retrieval; and any bridge object carrying a +1 site
into the construction-owned-heights criterion shape — the one use this
candidate is held for.

## Owner's grade (the front that owns this ladder)

**ADOPTED — rank 4 of the 3.9 intake, instrument-shelf.** The engine
under the intake's rank-1 entry: the ramp family's derivation
specializes exactly this transposed criterion, and the ramp lead's
placement note shows the family supplies the two gaps the
cut_criterion_wall fence names (ladder-exactness by the collapse
identity; the +1 site as the Mersenne weight and the inhomogeneity
constant). Graded as an instrument candidate, never a route: the fence
stands for general words, and the entry's own scoping (held for the
construction-owned-heights criterion shape) is adopted unchanged.
Consumption condition: the R2 fresh-context verification of the
transposition rides the same fleet-pool audit as the ramp derivation —
one commissioning, two documents, since refuting either refutes the
shared mechanism; D2/D3 retrieval stays on the scout docket. No G1
chain consumes the criterion before that pass survives.

## Published-anchor re-pricing (retrieval update)

**Report of facts (tier 0).** The transposed window fact is no longer
the only p-adic instance of its genre at `(3,2)`: (i)
Väänänen–Wallisser, Manuscripta Math. 65 (1989), 199–212 — imported
and consumed on
[[spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/_index|the
ramp lead]] — and Väänänen–Wallisser, J. Number Theory 39 (1991),
225–236 (primary-read there; measure strength `θ ≈ 48.93` at
`(2/3, 2, D = 1)`) are PUBLISHED p-adic golden-window prints on the
exact theta ladder containing the pair; (ii) Bundschuh–Väänänen,
Compositio Math. 91 (1994), Theorem 2 (`α = −1`) is a published
in-window 2-adic exponent at exactly `(3,2)` with window
`(1/2 + π⁻²)⁻¹ = 1.6630` WIDER than this mint's `φ` (neighboring
q-product ladder; no `+1` site — precedent, not a consumption path).
Consequences, stated for the owner: the R2 fresh-context audit is
re-priced ORDINARY (the mechanism class is published at this pair, at
both qualitative and measure strength); and any consumer wanting only
per-value exclusion on exact rays can now cite the published pair
directly, bypassing this mint — the mint's remaining marginal value is
its corpus-shaped explicit form (Zudilin's finite algebra at shift
`β = 3/5`, machine-checked valuation identities) and its role as the
engine specialization inside the ramp family's derivation.
