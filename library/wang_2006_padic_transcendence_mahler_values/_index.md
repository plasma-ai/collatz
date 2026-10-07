---
name: wang_2006_padic_transcendence_mahler_values
title: "Wang (2006): p-adic Transcendence and p-adic Transcendence Measures for the Values of Mahler Type Functions"
desc: |
  Wang (2006): p-adic transcendence of f(alpha) for algebraic alpha with 0 <
  |alpha|_p < min(1, R) when f satisfies a polynomial Mahler-type functional
  equation in f(z^rho) under a degree condition and an orbit nonvanishing
  condition -- proposed as a second cover of Bugeaud-Yao's transcendence step,
  which they rest on Wang-Xu (their first-order equation is its n_0 = 1 case)
  -- with transcendence measures for a first-order rational case.
tags: []
sources: []
license: reserved
created: 2026-07-23T19:53:05Z
updated: 2026-10-07T19:44:20Z
---

# Wang (2006): p-adic Transcendence and p-adic Transcendence Measures for the Values of Mahler Type Functions

[[_index|..]]

[[wang_2006_padic_transcendence_mahler_values/evidence/_index|evidence/]]: Retained source-statement records and their exact subjects.

[[wang_2006_padic_transcendence_mahler_values/wang_2006_padic_transcendence_mahler_values.pdf|wang_2006_padic_transcendence_mahler_values.pdf]]: ...

***

## Source

[[wang_2006_padic_transcendence_mahler_values/wang_2006_padic_transcendence_mahler_values.pdf|wang_2006_padic_transcendence_mahler_values.pdf]] is the canonical source.

The copy's URL and retrieval date were not recorded. Held as
[wang_2006_padic_transcendence_mahler_values.pdf](wang_2006_padic_transcendence_mahler_values.pdf):
189,744 bytes. No notice is printed; the publisher's article page records the
copyright "2005 Springer-Verlag Berlin Heidelberg" in its metadata, marks the
article as not open access and names no license
(https://link.springer.com/article/10.1007/s10114-005-0534-4, read
2026-10-02).

## Digest and reading status

Tian Qin Wang, *p-adic Transcendence and p-adic Transcendence Measures for
the Values of Mahler Type Functions*, Acta Math. Sin. (Engl. Ser.) 22
(2006), no. 1, 187-194 (publisher PDF; Zbl 1110.11022, MR2200775, DOI
10.1007/s10114-005-0534-4). Sole author; a DISTINCT paper from the Wang-Xu
paper that the Bugeaud-Yao card linked below cites as [WX06] — two papers,
two debts, never conflated. Setting (pp. 187-188): `p` a fixed prime,
`C_p` the completion of the algebraic closure of `Q_p`, `K ⊆ C_p` an
algebraic number field, `f` holomorphic near 0 and transcendental over
`C_p(z)` with coefficients in `K` and radius of convergence `R`.
Theorem 1 (p. 188): if `f` satisfies `Q_0(z, f(z))·f(z^ρ)^{n_0} +
Q_1(z, f(z))·f(z^ρ)^{n_0 - 1} + … + Q_{n_0}(z, f(z)) = 0` with
`Q_i ∈ K[z, u]` relatively prime, `Q_0 ≢ 0`, `n_0 ≥ 1`, integer `ρ ≥ 2`,
`m_0 = max deg_u Q_i`, `M_0 = max{ρ, m_0}`, and `M_0 · n_0^2 < ρ^2`, then
for every algebraic `α` with `0 < |α|_p < min{1, R}` and `g(α^{ρ^k}) ≠ 0`
for all `k ≥ 0` (where `g ∈ K[z]`, `g ≢ 0`, lies in the ideal the `Q_i`
generate), `f(α)` is transcendental. Theorem 2 (p. 188) gives transcendence
measures for the first-order rational case
`f(z^ρ) = Q_1(z, f(z)) / Q_2(z, f(z))`. Consumed by [[bugeaud_yao_2017_padic_irrationality_exponents/_index|the Bugeaud–Yao card]] as a proposed independent cover of its Remark's transcendence clause, which Bugeaud-Yao rest on Wang-Xu [WX06, p. 464]: the step
`f(z) = A/B + (C/D)·f(z^d)` at `b = p^w` (or `r p^w / s`) is the `n_0 = 1`,
`ρ = d` case of Theorem 1 — `Q_0 = B·C`, `Q_1 = A·D − B·D·u`, `m_0 = 1`,
`M_0 = d < d^2`; integer coefficients give `R ≥ 1`; `g = B·C`, so the
nonvanishing condition is `B(b^{d^k})·C(b^{d^k}) ≠ 0` for all `k`, weaker
than the `B·C·D ≠ 0` Bugeaud-Yao assume along the orbit — with two
hypotheses to carry: `Q_0` and `Q_1` relatively prime, which holds when
`A/B` and `C/D` are in lowest terms and `B` and `D` are coprime (a common
factor of `B` and `D` divides both `Q_i` and is cancelled first, dividing
`g` by it), and `f` transcendental over `C_p(z)`.
Author-recorded source use: [[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/_index|carry_nonstabilization_principle §7.3 proposes Theorem 1's n_0 = 1 case as a second cover of its transcendence leg]]. This application and its claimed independence remain unverified. The [[wang_2006_padic_transcendence_mahler_values/evidence/verify/theorem_1/_index|original scoped FAIL]] concerns the selected source transcription, not an application verdict.

Author-recorded read status: **claims checked**, limited to the setting and
Theorem 1 as transcribed above, on the strength of the clause-by-clause
comparison in the
[[wang_2006_padic_transcendence_mahler_values/evidence/verify/theorem_1/_index|original scoped FAIL report]];
the rest of the paper is unread. The explicit integer qualification for `ρ`
is the author-recorded repair that report prompted, adopted in this
transcription. That finding remains FAIL for its frozen subject. This repair
has no fresh source-fidelity verdict; the `n_0 = 1` reduction and
second-cover application remain unverified, and source proofs are not
verified. Disclosure: on 2026-10-07 the desc and digest were corrected to
present Theorem 1 as a proposed second cover of the Bugeaud-Yao step,
which Bugeaud-Yao rest on Wang-Xu, not as the theorem under it, and the
reduction's hypotheses to carry were extended from the coprimality of
`A/B` and `C/D` alone to the relative primality of `Q_0` and `Q_1` (which
also needs `B` and `D` coprime) and the transcendence of `f` over
`C_p(z)`.
