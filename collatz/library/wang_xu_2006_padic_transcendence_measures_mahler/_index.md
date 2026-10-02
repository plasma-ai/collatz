---
name: library/wang_xu_2006_padic_transcendence_measures_mahler
desc: |
  Wang-Xu (2006): p-adic transcendence measures for f(alpha), algebraic alpha
  with 0 < |alpha|_p < 1, when f satisfies P(z, f(z), f(z^d)) = 0 under two
  degree conditions -- the source Bugeaud-Yao cite for their transcendence
  step (first-order equations meet the conditions outright).
tags: []
sources: []
license: unstated
created: 2026-07-23T19:53:05Z
updated: 2026-09-11T05:58:23Z
---

# library/wang_xu_2006_padic_transcendence_measures_mahler

[[library/_index|..]]

[[library/wang_xu_2006_padic_transcendence_measures_mahler/evidence/_index|evidence/]]: Retained source-statement records and their exact subjects.

[[library/wang_xu_2006_padic_transcendence_measures_mahler/wang_xu_2006_padic_transcendence_measures_mahler.pdf|wang_xu_2006_padic_transcendence_measures_mahler.pdf]]: ...

***

## Source

[[library/wang_xu_2006_padic_transcendence_measures_mahler/wang_xu_2006_padic_transcendence_measures_mahler.pdf|wang_xu_2006_padic_transcendence_measures_mahler.pdf]] is the canonical source.

The copy's URL and retrieval date were not recorded. Held as
[wang_xu_2006_padic_transcendence_measures_mahler.pdf](wang_xu_2006_padic_transcendence_measures_mahler.pdf):
431,083 bytes, SHA-256
`6ff1af7d9fa54c7052dc08be04b804df222e9b9130ca698c81f1caefd9201e5a`. The
publisher's edition prints no notice, no Crossref record exists for it
(title search 2026-10-02), and the journal's site could not be read on
2026-10-02 (advmath.pku.edu.cn refused the connection); the term is
unstated.

## Digest and reading status

Wang Tian-qin and Xu Guang-shan, *p-adic Transcendence Measures for the
Values of Functions Satisfying Algebraic Functional Equation of Mahler
Type*, Adv. Math. (China) 35 (2006), no. 4, 463-475 (publisher PDF, 13
pages; Zbl 1482.11142, MR2289669, ISSN 1000-0917, article ID
1000-0917(2006)04-0463-13; no DOI). The source Bugeaud-Yao cite as [WX06,
p. 464]: the p-adic analog of Topfer's transcendence measures for
Mahler-type functional equations. Field and height setting (held PDF page 1): `p` a fixed prime,
`C_p` the completion of the algebraic closure of `Q_p`, `K ⊆ C_p` a number
field. The house of an algebraic number is the maximum absolute value of
its conjugates; polynomial height is the maximum of the houses of its
coefficients. Analytic setting (printed p. 464): `f : U → C_p` holomorphic on a neighborhood `U ⊆ {|z|_p < 1}` of
`0`, transcendental over `C_p(z)`, with expansion coefficients in `K`. The
Theorem (p. 464): if `f` satisfies `P(z, f(z), f(z^d)) = 0` with
`P ∈ K[z, y, u]`, `deg_u P = m ≥ 1`, fixed positive integer `d ≥ 2`, and the conditions (2)
`d^2 > m^2 · max{d, deg_y P}` and `d > m · deg_y P`, then for every
`α ∈ K ∩ U \ {0}` with `P(α^{d^k}, f(α^{d^k}), u) ≢ 0` for all `k ≥ 0`,
and, for positive numbers `D, H` and every sufficiently small positive `ε`,
for all polynomials `Q ∈ Z[y] \ {0}` with `deg Q ≤ D`, `H(Q) ≤ H`,
`|Q(f(α))|_p ≥ exp(−c D^2 (D^{μ_1} + log H / D)^{μ_2})` with positive real `c`
depending on `f, α, ε, K`. The printed exponent definitions recorded in the original report are:

$$
\sigma=\frac{2\log(md)}{\log d},
$$

$$
\mu_1=
\bigl(\sigma\log d-\log(m^2d\deg_yP)\bigr)
\left(\frac{2}{(3-\sigma)\log d}+\epsilon\right),
\qquad
\mu_2=
\frac{(\sigma-1)\log d+\log m}
{\sigma\log d-\log(m^2d\deg_yP)}.
$$

The formula for `μ_1` explicitly includes `ε`; the degree parameters in
these formulas are `d, m, deg_y P` — a transcendence measure, the author-proposed consequence is `f(α)` transcendental (inference
unverified; not a separately printed theorem conclusion) (a `Q`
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
Author-recorded source use: [[research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/_index|carry_nonstabilization_principle §7.3 proposes this Theorem's measure as a transcendence leg for its paperfolding close]]. That consequence and application remain unverified. The [[library/wang_xu_2006_padic_transcendence_measures_mahler/evidence/verify/page_464_theorem/_index|original scoped FAIL]] concerns the selected source transcription.

Author-recorded read status: **claims checked**, limited to the setting and
the Theorem (p. 464) as transcribed above, on the strength of the
clause-by-clause comparison in the
[[library/wang_xu_2006_padic_transcendence_measures_mahler/evidence/verify/page_464_theorem/_index|original scoped FAIL report]],
whose explicit corrections this transcription adopts; the rest of the paper
is unread. The original finding remains FAIL for its frozen subject; this
repaired transcription has no fresh source-fidelity verdict. The consequence
and application remain unverified, and source proofs are not verified.
