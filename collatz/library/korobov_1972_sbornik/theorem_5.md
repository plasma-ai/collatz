---
name: library/korobov_1972_sbornik/theorem_5
title: "Theorem 5: block counts in a part P of the period of a/p^α"
desc: |
  For p prime, (a, p) = (q, p) = 1, α > 16β, γ = 1/(3·10⁶) and P^r = p^α:
  if 2 < r < α/(8β) then for every n ≥ 1 and every n-digit block,
  N_P(δ_1 ⋯ δ_n; a/p^α) = P/q^n + O(r P^{1−γ/r²} ln P) (Mat. Sb. 89(131)
  (1972), page 669; translation page 675).
tags: []
sources: []
created: 2026-09-09T20:39:32Z
updated: 2026-09-09T20:39:32Z
---

# Theorem 5: block counts in a part P of the period of a/p^α

[[library/korobov_1972_sbornik/_index|Source digest]]

## Statement

Setting: as on [[library/korobov_1972_sbornik/theorem_4|Theorem 4]] — p
prime, m = p^α, β the exponent of p in q^{(μ+1)τ_0} − 1 by (7), τ the
period of the base-q expansion of a/p^α — and N_P(δ_1 ⋯ δ_n; a/m) the
number of x ∈ {0, …, P − 1} at which the block δ_1 ⋯ δ_n starts in that
expansion (display (2), Russian 654 / English 659).

Theorem 5. Suppose (a, p) = 1, (q, p) = 1, α > 16β, γ = 1/(3·10⁶) and
that r is defined by P^r = p^α. If 2 < r < α/(8β), then for any n ≥ 1 and
any n-digit number δ_1 ⋯ δ_n we have

    N_P(δ_1 ⋯ δ_n; a/p^α) = P/q^n + O(r P^{1 − γ/r²} ln P).

(Russian 669 / English 675.)

## Proof and use

**Read status: claims checked; proof not verified.** The statement was
read on the page images of Russian page 669 and English page 675 of the
held copies (SHA-256 `f8d08646…` and `ed8b40d6…`, identified on the source
digest); both editions print γ = 1/(3·10⁶). The printed proof (Russian
669–670 / English 675–676), read only in its opening lines, defines t,
h_1 and h_2 as in the proof of Theorem 3 (display (36): 0.δ_1 ⋯ δ_n =
t/q^n, h_1 = [t p^α/q^n], h_2 = [(t + 1) p^α/q^n]), writes
N_P = ((h_2 − h_1)/p^α) P + R (37), and bounds R through Theorem 4 applied
at the moduli p^{α−ν} with r_ν = r(α − ν)/α for ν < α/4 and a trivial
estimate beyond; it is not verified. The introduction (Russian 656 /
English 661) describes the theorem as an asymptotic formula nontrivial
for roughly the same lower bound on P as Theorem 4.

In the corpus,
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/korobov_repetend_reformulation/_index|L528's
korobov_repetend_reformulation route]] names it as "Thm 5 is the
block-count version" of its ceiling, at printed strength but without the
hypotheses α > 16β and 2 < r < α/(8β).
