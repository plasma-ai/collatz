---
name: library/wang_xu_2006_padic_transcendence_measures_mahler
desc: |
  Wang-Xu (2006): p-adic transcendence measures for f(alpha), algebraic alpha
  with 0 < |alpha|_p < 1, when f satisfies P(z, f(z), f(z^d)) = 0 under two
  degree conditions -- the source Bugeaud-Yao cite for their transcendence
  step (first-order equations meet the conditions outright).
tags: []
sources: []
created: 2026-07-23T19:53:05Z
updated: 2026-09-05T00:54:50Z
---

# library/wang_xu_2006_padic_transcendence_measures_mahler

[[library/_index|..]]

[[library/wang_xu_2006_padic_transcendence_measures_mahler/wang_xu_2006_padic_transcendence_measures_mahler.pdf|wang_xu_2006_padic_transcendence_measures_mahler.pdf]]: ...

***

## Source

[[library/wang_xu_2006_padic_transcendence_measures_mahler/wang_xu_2006_padic_transcendence_measures_mahler.pdf|wang_xu_2006_padic_transcendence_measures_mahler.pdf]] is the canonical source.

## Digest and reading status

Wang Tian-qin and Xu Guang-shan, *p-adic Transcendence Measures for the
Values of Functions Satisfying Algebraic Functional Equation of Mahler
Type*, Adv. Math. (China) 35 (2006), no. 4, 463-475 (publisher PDF, 13
pages; Zbl 1482.11142, MR2289669, ISSN 1000-0917, article ID
1000-0917(2006)04-0463-13; no DOI). The source Bugeaud-Yao cite as [WX06,
p. 464]: the p-adic analogue of Topfer's transcendence measures for
Mahler-type functional equations. Setting (p. 463): `p` a fixed prime,
`C_p` the completion of the algebraic closure of `Q_p`, `K ⊆ C_p` a number
field, `f : U → C_p` holomorphic on a neighbourhood `U ⊆ {|z|_p < 1}` of
`0`, transcendental over `C_p(z)`, with expansion coefficients in `K`. The
Theorem (p. 464): if `f` satisfies `P(z, f(z), f(z^d)) = 0` with
`P ∈ K[z, y, u]`, `deg_u P = m ≥ 1`, `d ≥ 2`, and the conditions (2)
`d^2 > m^2 · max{d, deg_y P}` and `d > m · deg_y P`, then for every
`α ∈ K ∩ U \ {0}` with `P(α^{d^k}, f(α^{d^k}), u) ≢ 0` for all `k ≥ 0`,
and for all polynomials `Q ∈ Z[y] \ {0}` with `deg Q ≤ D`, `H(Q) ≤ H`,
`|Q(f(α))|_p ≥ exp(−c D^2 (D^{μ_1} + (log H / D)^{μ_2}))` with `c`
depending on `f, α, ε, K` and explicit exponents `μ_1, μ_2` in `d, m,
deg_y P` — a transcendence measure, hence `f(α)` transcendental (a `Q`
vanishing at `f(α)` would violate the bound). Remark 1 recovers
Molchanov's measure; Remark 2 states that the held Wang 2006 paper's
Theorem 2 is a corollary up to a factor `D^ε`, so the two papers stand in
the relation general theorem / special case, two papers, two debts, never
conflated. Consumed by the
[[library/bugeaud_yao_2017_padic_irrationality_exponents/_index|Bugeaud–Yao
import]] for the transcendence
clause at `f(z) = A/B + (C/D)·f(z^d)`, `b = p^w` (or `r p^w / s`): here
`P(z, y, u) = B·D·y − A·D − B·C·u`, so `m = deg_y P = 1` and (2) reads
`d^2 > d`, `d > 1`; `α = b` lies in `K ∩ U \ {0}` since `|b|_p < 1`; and
`P(α^{d^k}, f(α^{d^k}), u) ≢ 0` in `u` whenever `B(α^{d^k}) C(α^{d^k}) ≠ 0`,
which Bugeaud-Yao's `B·C·D ≠ 0` along the orbit supplies.
Read directly against the consumed step by [[research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilisation_principle/_index|carry_nonstabilisation_principle §7.3, whose paperfolding close rides this Theorem's transcendence clause]].

Read status: claims checked — the p. 464 Theorem read clause by clause
against the consumed step (the reduction above), author-recorded and owed
a fresh-context check; proofs not verified.
