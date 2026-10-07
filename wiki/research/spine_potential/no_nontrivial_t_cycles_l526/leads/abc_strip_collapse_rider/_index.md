---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/abc_strip_collapse_rider
desc: |
  Lead: the conditional lemma "abc collapses the cycle-cell strip
  [F, T] cell-uniformly" — for fixed 0 < eta < 1, abc gives Delta >=
  c_eta (2^A)^(1-eta), hence T <= c_eta^{-1} 3^(eta K) at every
  plus-oriented cell. Shrinkage-only and ineffective: abc supplies
  no explicit c_eta, and the held Rhin measure dominates every
  fixed-eta abc bound asymptotically. Machine-checked radical
  identity and twin fixture; primary-source scope audit of the one
  refereed abc-to-Collatz conditional.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T03:28:07Z
updated: 2026-10-07T21:16:24Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/abc_strip_collapse_rider

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/abc_strip_collapse_rider/evidence/_index|evidence/]]: Exact radical identity rad(2^A 3^K |Delta|) = 6 rad(|Delta|) on all
360 signed triples in the A <= 24, K <= 15 box; tenth-power-exact
strip comparisons for the eta-reparameterized bound; the twin
fixture (minus-orientation cell (2,3) with |Delta| = 1, T = 9,
minimum 5 — inhabited, not violated); illustrative-constant floor
compositions showing the excluded range collapses without an
explicit constant; and the 542-line primary-source scope audit of
the one refereed abc-to-Collatz conditional.

***

**Status: open.** Where it points: the cycle equation's cell arithmetic —
[[theory/g0_cycles/L371_t_equals_f/_index|L371]]'s threshold
T = 3^K/Δ and strip [F, T] — under the abc conjecture as a conditional
input. The lemma: at the abc equation 3^K + Δ = 2^A of a plus-oriented cell,
rad(2^A · 3^K · |Δ|) = 6 · rad(|Δ|) exactly (machine-checked on every signed
triple with A ≤ 24, K ≤ 15), so abc at quality δ = η/(1−η) supplies c_η > 0
with Δ ≥ c_η (2^A)^{1−η} ≥ c_η 3^{K(1−η)}, and the threshold collapses
cell-uniformly: T ≤ c_η^{-1} 3^{ηK}. Composed with a verified-floor premise
excluding cycle minima ≤ 2^71, this excludes exactly the K with
c_η^{-1} 3^{ηK} ≤ 2^71.

What bounds it, stated with the lemma because consumption without these
fences overstates it:

- **Ineffective.** Ordinary abc supplies no explicit c_η, so the excluded
  K-range is symbolic. At illustrative constants (η = 1/10, c_η = 1/100) the
  2^71 floor excludes K ≤ 406; at c_η = 10^{-100} the excluded range is
  empty. Only an EFFECTIVE abc surrogate (an explicit constant at one fixed
  η) yields a numerical range.
- **Dominated asymptotically by held arithmetic.** The consumed Rhin
  measure ([[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
  tier 1 read live) already gives the unconditional polynomial-loss bound
  T < 540 · K^{13.3}; every fixed-η abc bound is exponential in K and loses
  to it from some K on (K = 829 at the illustrative constants). The rider
  never strengthens the held carrier asymptotically; its only potential
  gain is a finite-range accelerator under an explicit constant.
- **Shrinkage-only; the sign is consumed elsewhere.** The twin M_{3,−1}
  inhabits the abc-permitted configuration: its realized cycle sits at the
  cell (K, A) = (2, 3) with |Δ| = 1, T = 9, minimum 5 — small minima at tiny
  wedge are REALIZED on the minus orientation, so an abc-grade input can
  only ever shrink windows; per-cell exclusion must consume
  [[theory/wall/sign_datum/L147_sign_consumption_witnesses/_index|L147]](c)'s
  orientation sign(2^E − 3^r) = c. The lemma consumes only L371, L147, and
  the cycle equation (L371 and L147 are tier 0, author-recorded).
- **The published anchor is a genre anchor, not a warrant.** The one
  refereed abc-to-Collatz conditional (Rozier, Experimental Mathematics
  2025; arXiv:2306.15284) proves a non-effective bound for the
  all-but-one-odd finite-sequence stratum only; a scope audit of its
  primary TeX source, arXiv v2 (evidence/literature_note.md), confirms
  it does not state the all-cell (A, K, Δ, T) inequality. The all-cell
  form above is filed on its own derivation; its novelty is checked
  against that one paper only.

What would sharpen it: an explicit abc constant at one fixed η compared
against the Rhin bound on a nonempty unexcluded range — until then the rider
is an ineffective conditional plus a calibration null (abc-hit statistics
along the conductor ladder D = |2^A − 3^K|) for
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s windowed-minimum
gate and the corner census.
