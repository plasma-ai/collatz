---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/tube_cap_refinement
desc: |
  Lead: the band grammar forces a translated-tube anchor language
  whose entropy is capped by exact count -- A_300^10000 < 2^2358300
  with 3^3419 < 2^5419 gives parity entropy < 7861/27095, extending
  the entropy pinch's floor/cap contradiction from c < 3.1167 to
  every 1 < c <= 27095/7861 = 3.4467..., conditional on the route's
  other candidate links. Files beside band_escape_entropy_pinch.
  Posed: a fresh-context audit of the covering/code-transfer
  argument's three quantifiers. Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T19:29:52Z
updated: 2026-10-07T21:04:48Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/tube_cap_refinement

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/tube_cap_refinement/evidence/_index|evidence/]]: Exact read-back verification of both tube certificates: main.py runs
verify_certificate.py on the L=155 count and
verify_deep_certificate.py on the L=300 count (integer power
comparisons only, including A_155^5 < 2^620, A_300^10000 < 2^2358300
and 3^3419 < 2^5419), then one content mutation per certificate on a
scratch copy, each required to fail. The DP generator
tube_certificate.py rides as the reproduction path. Exit 0 = green.

***

**Lead, tier 0 (author-recorded).** An additive extension beside
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/_index|band_escape_entropy_pinch]]:
that route card carries a completed independent audit of its chain (I),
whose refutation-as-stated report refuted the `c`-uniform ramp count and
left a repaired per-word form; nothing here modifies it.
Rungs, per clause: the covering/code-transfer argument is a **candidate
proof awaiting adversarial audit**; the two certificates are **exact
computation** at exactly their stated lengths; the corner reading is
**prose judgment**, labeled. Conventions: gap-one anchor words
`d_i ∈ {1,2}`, `λ = log₂3`, `γ = (2−λ)/(λ−1)`,
`q_t = (λ−1)(d_1+…+d_t) − t` with `q_0 = 0`.

## The tube cap

For width `W`, let `A_n(W)` count the length-`n` anchor words whose
`q`-path oscillation stays strictly below `W`. Every contiguous subword of
a `W`-legal word is `W`-legal after translating its `q`-path, so
`A_{m+n}(W) ≤ A_m(W)·A_n(W)` and `log₂A_n(W)/n` converges to its infimum.
Exact dynamic-programming counts (aggregation state: current depth-two
count plus both extremum locations, which determine legal extensions and
next extrema; direct enumeration agreed at every length up to 18 for the
first certificate and 16 for the second):

- `A_155(101/50) = 20124560854871099915942051379054768249`
  (293,117 DP states), with the exact inequality `A_155^5 < 2^{620}`:
  anchor entropy at width `2.02` is at most `4/5`.
- `A_300(401/200) = 97874595907040324930341428660317266888766834904823806227422065271385190`
  (1,118,932 DP states), with `A_300^100 < 2^{79·300}` (the
  pre-registered target `79/100`) and the strictly sharper read-back
  `A_300^10000 < 2^{7861·300}`: anchor entropy at width `2.005` is at
  most `7861/10000`.

## From the band to the tube, and through the code

**(Candidate proof, awaiting audit.)** Under the band
`|ρ_j − c·log₂(j+2)| < 1` from some `J` on, an anchor factor of length
`n` starting at `s ≥ J` has relative `q`-path confined to a single
translated interval of width 2 plus a monotone logarithmic term of width
`c·log₂(1 + n/(s+2))`; all starts with `s + 2 > n/(2^{0.005/c} − 1)`
therefore produce oscillation `< 2.005`, and the excluded early starts
(`s < J` or `s + 2 ≤ n/(2^{0.005/c} − 1)`) number at most
`J + n/(2^{0.005/c} − 1)`, contributing at most one factor each. Hence
the anchor factor complexity satisfies `p_d(n) ≤ A_n(2.005) + O_{c,J}(n)`,
per word (onset-dependent, like the route card's repaired ramp count). The
parity word is the non-erasing code `1 → 10`, `2 → 110`; the band forces the
depth-two density of every window to `γ·ℓ + O_c(log ℓ)`, so a parity
factor of length `N` is determined by a constant-size boundary choice and
an anchor factor of length `ℓ = N/(2+γ) + O_c(log N)`, with polynomially
many lengths and boundary choices. Therefore

    h_parity ≤ (7861/10000)/(2+γ) < 7861/27095,

the last step by the exact comparison `3^{3419} < 2^{5419}` (so
`λ < 5419/3419` and `γ > 1419/2000`) — a rational bound with no decimal
arithmetic. Composing with the route card's escape-time floor
`h_parity ≥ 1/c` excludes a divergent realization of the band grammar
throughout

    1 < c <= 27095/7861 = 3.4467624... ,

CONDITIONAL on the route's other candidate links (the card's chain (I),
consumed at candidate rung with its refutation-as-stated flag). The
advertised sharper decimals (a limiting cap near `0.2829` and corner near
`3.535`) are computational evidence only and are NOT certified by anything
on this page.

## Scope and fences

- **The cap is inert alone**: sign-free by itself; its use inherits the
  route's escape-time floor, whose positive-integer distinctness and
  cylinder bijection exclude the L34 ghost. Cycles are not divergent
  (twin answer). The `+1` enters through the anchor telescope supplying
  the band and the polynomial height law.
- **No cap-law wall**: the cap law of
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/height_complexity_collision/_index|height_complexity_collision]]
  (folded into the demand-law flank of
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/_index|band_to_digit_transfer]])
  assumes an exponential height lower bound (`Φ(n) ≥ 2^{γ'n}`), whereas
  the band envelope here is polynomial. Even under its own hypotheses the
  corrected law gives only eventual finite localization, not a categorical
  residual wall. Separately, that card's θ-bracket boundary
  `θ* = (√13−3)/2` is a HEIGHT exponent while this cap is an ENTROPY rate:
  the two are dimensionally incomparable, and no instant composition between
  them exists.
- **Non-uniformity inherited**: the transfer card's `c`-family carry
  constant satisfies `S_∞(c) → ∞` as `c ↓ 1` ("no statement here is
  uniform in `c`"); the pinch above is a fixed-`c` statement on the band
  family and inherits that non-uniformity boundary.
- **Crude version vs idea**: only the certified rational cap survives
  the evidence here; a failure of any sharper decimal would not touch
  the covering idea.

## Posed sub-problem

A fresh-context adversarial audit of the covering/code-transfer argument
as one statement, at its three quantifier seams: (i) the translated
width-2 interval (oscillation language, not an absolute box); (ii) the
`O_{c,J}(n)` early-start count (linear per word, counted individually);
(iii) the anchor-length code law (`ℓ = N/(2+γ) + O_c(log N)`, boundary
fragments bounded). Then either certify the limiting rate or refute it — the
mechanism is not idea-dead if the sharper decimals fail. Landing buys:
the pinch's band widens toward the face corner (`c_*` moves to
`27095/7861`) and every face demand on the successor face of
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/band_coordinate_end_to_end_map/_index|band_coordinate_end_to_end_map]]
tightens.
