---
name: research/spine_potential/g1_tower_kill_l527/leads/qdifference_window_correction
desc: |
  Primary-source transcription behind the q-difference fence: the
  recorded ceiling B/A < 3/2 is only the Szász 1915 (beta = 0) slice
  of Zudilin — the construction's optimized window is golden, and its
  2-adic transposition puts (3,2) inside it (log2 3 < 144/89 < φ).
  The AMV primary is retired NEGATIVE (window tops at 1.0725 <
  log2 3); the published p-adic windows covering log2 3 are the
  Väänänen–Wallisser pair (1989 imported on the ramp lead; 1991
  measure strength) — the fence's force is entirely off-ray.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T17:20:00Z
updated: 2026-10-19T01:45:17Z
---

# research/spine_potential/g1_tower_kill_l527/leads/qdifference_window_correction

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

***

**Report of facts (tier-0; transcriptions from fetched primaries, never
recall). Independence: fence maintenance on
[[research/spine_potential/g1_tower_kill_l527/leads/cut_criterion_wall/_index|the
cut-criterion wall]]'s scope clause — serves neither map gap directly;
the wall lead itself is untouched (the correction is offered to that
lead, not applied there).**

## The dictionary

For `q = q1/q2`, `|q| > 1`, the school's parameter is
`γ = log|q2|/log|q1|`; the height/contraction ratio is
`ω = 1/(1 − γ)`. At a 2-adic place, `q = M/2^e` gives `ω_2 = log2(M)/e`;
the Collatz pair `q = 3/2` has `ω_2 = log₂3 = 1.58496`. The fence's
certificate `2^3 < 3^2` says exactly: (3,2) fails an `ω < 3/2` window.

## The transcriptions

- **Zudilin, math/0506086 (read whole).** Sole theorem: `T_q(z)`
  irrational with an explicit measure for `γ < γ_0 = (3 − √5)/2` — i.e.
  `ω` up to `φ = 1.618...` — with the construction credited verbatim to
  Tschakaloff 1919 and Bundschuh 1974 (Satz 2). Section 3, verbatim: the
  Szász 1915 method "requires the condition γ < 1/3 (which is worse,
  since 1/3 < γ_0) corresponding to the simpler choice β = 0"; the shift
  `β = (√5 − 1)/2` is optimal. Archimedean place only; `z ∈ Q \ {0}`.
- **Baker-type q-measures (Leinonen, arXiv 1312.3819, with the
  Väänänen–Zudilin attribution at γ = 0):** windows FAR below 1/3
  (`Γ(1,1) ≈ 0.0486`, i.e. `ω < ≈1.051`).
- **Linear-exponent class (Zudilin, arXiv 1601.02688):** integer base
  only (γ = 0); no rational-base window in that line.
- **Amou–Matala-aho–Väänänen, Acta Arith. 127 (2007) 309–335:** held
  (publisher PDF, CC-BY) on
  [[../library/amou_matala_aho_vaananen_2007_siegel_shidlovskii_qdifference/_index|the
  Amou–Matala-aho–Väänänen (2007) card]], claims checked there for
  Theorem 5.1 and Corollaries 5.1–5.2, proofs unread; untranscribed
  when this shelf was written, opened for the retrieval
  update below (D2 retired negative there); no fetched source contains
  the "directly relevant 2-adic q-difference theorem" the fence's
  phrasing suggests. Named debts: D2 (AMV) and D3 (Matala-aho, Proc.
  Roy. Soc. Edinburgh A 132 (2002), carded on
  [[../library/matala_aho_2002_diophantine_approximations_q_functional_equations/_index|the
  Matala-aho (2002) card]], claims checked there — place-general at the
  statement level: its Theorems 3.1, 3.3 and 4.1 hold at any place `v`).

## The arithmetic that decides

`1/3 < log_3(3/2) < (3 − √5)/2`, equivalently
`3/2 < log₂3 < 8/5 <= 144/89 < φ`, integer certificates `2^3 < 3^2`
(the fence's — certifying only the β = 0 slice), `3^5 < 2^8`, and
`3^89 < 2^144` (the window comparison at the golden convergent
`β = 3/5`, where the 2-adic criterion reads
`ω_2 < F(β) = (1+β)(3+β)/(β² + 2β + 2)`, `F(0) = 3/2`,
`max F = φ`, `F(3/5) = 144/89 > log₂3`). The verbatim 2-adic transposition
of Zudilin's integer forms was checked in exact integers: the predicted
valuation `v_2(Ĩ_n) = e(n² + nm) + e(n+m)(n+m+1)/2` exact in 30/30
cases; margins negative at β = 0 (trending to `(3/2 − log₂3)·n²` bits — the
fence's certificate, empirically) and positive at β = 3/5 and 55/89
(trending to `(72/25 − (89/50)·log₂3)·n²`); the out-of-window pair (7,2)
fails hugely; the below-3/2 pair (5,4) passes at β = 0; dropping the
`q1^{m(m−1)/2}` clearing factor leaves denominator exactly `3^36` at
`(n, m) = (16, 9)` — the clearing is sharp. (The transposition is a
~10-line derivation over the fetched algebra, not a citation, until a
fresh verification lands: neither D2 nor D3 supplies its window, as the
retrieval update below records.)

## What still holds the lane shut (the faithful fence)

Not the exponent arithmetic. Two reasons, both lens-grade: (i)
**ladder-exactness** — every transcribed theorem concerns values of FIXED
q-difference solutions on exact q-power ladders (the Padé multiplier earns
its `n²` gain by vanishing at geometric nodes), and an exactly-linear
Collatz exponent stream is an eventually periodic word, i.e. no divergent
orbit; (ii) **no +1 site** — the machinery's arithmetic sites are the
q-factorial carries `3^i − 2^i` (2-adic UNITS), never `v_2(x+1)`,
`2^g − 1`, or a `(3x_j + 1)` window factor; nothing in it distinguishes
genuine T from the L34 ghost. Reopening events, restated for the wall
lead: R1 (citation — D2/D3 contain a p-adic window covering
`ω_2 = log₂3`); R2 (fresh independent verification of the 2-adic transposition);
R3 (use — a NON-STATIONARY construction, Hecke–Mahler shape
`Σ x^j·2^{⌊j·log₂3⌋}` attacked by Loxton–van der Poorten-style chains at
the 2-adic place with window above log₂3: the only event that makes the
lane an instrument).

## Debt and reopening-event status (retrieval update; offered to the wall lead, not applied there)

**D2 is RETIRED, negative.** The AMV primary (Amou–Matala-aho–Väänänen,
Acta Arith. 127 (2007), 309–335, DOI 10.4064/aa127-4-2) is opened
(CC-BY; the publisher's PDF is the held file of the card named on
the shelf above) and Theorem 5.1's window computed over its own free
parameter:
`sup_δ B(ρ₀)/A(ρ₀) ≈ 1.0725` at the Tschakaloff parameters
`(m, s) = (1, 1)` (a maximum over a grid in δ, which the card
reproduces from the printed formulas), shrinking in `m` along
`m = 1, 2, 3, 4` at `s = 1` — no computed window comes near
`ω₂ = log₂3 = 1.58496`; the decrease past `m = 4` is extrapolated, not
proved. Settled twice independently in the same sweep. R1's letter
("D2/D3 contain a p-adic window covering `ω₂ = log₂3`") is therefore DEAD
on the D2 half.

**D3 gives no Tschakaloff window.** Matala-aho, PRSE A 132
(2002), is read on the card named on the shelf above. The card
re-evaluates the printed window of Theorem 4.1 (page 648) at the
Tschakaloff series: its second-order equation
`q²tφ(q²t) = (1 + qt)φ(qt) − φ(t)` has `A = 1 > B = 1/2`, so the
hypothesis `B > A` (4.2) fails and the theorem gives no window at any
place — a larger loss than D2's. R1 does not fire on the D3 half
either: the order-two windows that do contain `ω₂ = log₂3`, Corollary
4.5 and Example 4.6 (page 650), with `μ = 2/(2 − log₂3) ≈ 4.819`,
belong to the q-exponential class, series with the q-factorial in the
denominator, not to values on the theta ladder. AMV cites D3's
(3.22)–(3.28) as the engine and states its own H-dependence is worse
than the explicit-Padé line; those displays close the proof of D3's
Theorem 3.3 on page 647, a measure at any place from approximation forms
that meet its hypotheses, and the paper constructs no such forms for the
Tschakaloff series.

**R1's spirit fires through a different print pair.** The published
p-adic windows covering `ω₂ = log₂3` on the exact theta ladder are the
Väänänen–Wallisser pair: Manuscripta Math. 65 (1989) — already
imported and consumed on
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|the
ramp lead]] (page-image fidelity, exact-integer window certificates) —
and J. Number Theory 39 (1991), 225–236, read in full there by the
lead's author (its card checks Theorem 1 alone): measure strength
`θ ≈ 48.93` at `(2/3, 2, D = 1)`, window
`γ = 1 − log2/log3 < (3−√5)/2` certified by `3^89 < 2^144` and
`199² < 5·89²`. Both consume the `+1` in the integer coordinate `H₀`
(the `n = 0` rung); ladder-exactness is met exactly on the ray. The
1991 paper is carded at
[[../library/vaananen_wallisser_1991_jnt/_index|Väänänen–Wallisser (1991)]],
claims checked there: Theorem 1 was read clause by clause on its page 226 against the ramp
lead's `D = 1` transcription and the zbMATH review's general statement
on its [[../library/vaananen_wallisser_1991_jnt/theorem_1|Theorem 1]]
page, which agree with the print, so the `θ ≈ 48.93` instance rests on
the checked transcription (the card states the exponent formula
`θ(γ, 1) = 1 + (1 + √5)/(2 − γ(3 + √5))`; the decimal `≈ 48.93` is
the ramp lead's arithmetic, not redone on the card); the proof is
unread. The
lane's fence terms are hereby ANSWERED for the exactly-linear ray
family — the fence's remaining force is entirely off-ray (general
words), where R3 stands unchanged. Also of record: a published
precedent that this genre's two-form construction clears `log₂3` at a
2-adic place with window WIDER than golden exists on the neighboring
ladder — Bundschuh–Väänänen, Compositio Math. 91 (1994), Theorem 2 at
`α = −1`, window `(1/2 + π⁻²)⁻¹ = 1.6630`, exponent `≈ 21.31` at
exactly `(3,2)` (q-product class, no `+1` site — precedent only, never
a consumption path). R2 (a fresh independent verification of the 2-adic
transposition) now carries ordinary weight given these anchors: the
transposed window fact is no longer the only p-adic instance of the
genre at this pair.
