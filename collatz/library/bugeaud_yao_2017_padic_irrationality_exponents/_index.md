---
name: library/bugeaud_yao_2017_padic_irrationality_exponents
desc: |
  Bugeaud-Yao (2017): Hankel determinants and Pade approximations give
  transcendence and exact irrationality exponent 2 for large classes of
  automatic and Mahler p-adic numbers, Thue-Morse-Mahler p-adic numbers
  included.
tags: []
sources: []
license: unstated
created: 2026-07-23T19:53:05Z
updated: 2026-09-05T00:54:50Z
---

# library/bugeaud_yao_2017_padic_irrationality_exponents

[[library/_index|..]]

[[library/bugeaud_yao_2017_padic_irrationality_exponents/bugeaud_yao_2017_padic_irrationality_exponents.pdf|bugeaud_yao_2017_padic_irrationality_exponents.pdf]]: ...

***

## Source

[[library/bugeaud_yao_2017_padic_irrationality_exponents/bugeaud_yao_2017_padic_irrationality_exponents.pdf|bugeaud_yao_2017_padic_irrationality_exponents.pdf]] is the canonical source.

The copy's URL and retrieval date were not recorded. Held as
[bugeaud_yao_2017_padic_irrationality_exponents.pdf](bugeaud_yao_2017_padic_irrationality_exponents.pdf):
363,465 bytes, SHA-256
`e8f906e6fc16fa33e497792e3e6a42e44aff865cbb18bf7be2ffa51ba7c85143`. The file is
a preprint typescript that prints no copyright or license statement, and no
publisher edition is held; the term is unstated.

## Digest and reading status

Yann Bugeaud and Jia-Yan Yao, *Hankel determinants, Pade approximations, and
irrationality exponents for p-adic numbers*, Ann. Mat. Pura Appl. 196 (2017)
929-946 (author manuscript; the published version is a distinct file with a
different digest and is NOT this holding). Theorem 3.1 gives transcendence
(and irrationality exponent 2) for values f(b) of Mahler-type functional
equations f(z) = A/B + (C/D) f(z^d) at p-adic arguments b = p^w with
nonvanishing denominators along the orbit and a nonzero Hankel-determinant
subsequence; the Remark after its proof extends to rational arguments
b = r p^w / s (r, s coprime, p dividing neither). The proof of Theorem 1.1
displays the exact Thue-Morse functional equation
z - (1-z^2)F(z) + (1-z^2)(1-z)F(z^2) = 0, and Theorem 4.1's proof supplies
the nonzero Hankel subsequence from non-eventual-periodicity. Consumed by
[[research/g2_divergence/div/anchor_coordinate_boundedness_equivalence_l647/leads/w_tm_witness_kill/_index|w_tm_witness_kill]]
at (p, w, r, s) = (2, 7, 1, 243): F(128/243) transcendental in Q_2, hence
the W_TM corner word's 2-adic seed is transcendental — one countable
explicit word, no family conclusion. Also consumed by
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/_index|carry_nonstabilization_principle]]
at the same (2, 7, 1, 243) for G_{0,2} (their (4.6) at (alpha, beta) =
(0, 2)) through that page's proved affine transfer T_pf = 2G - 1/(1-z):
the Remark's hypotheses were read against this instance clause by clause
and admit it (coprimality and 2 not dividing rs; the (3.1) shape at d = 2
with B*C*D nonvanishing along the orbit (128/243)^{2^m} in (0,1); the
mod-2 Hankel rho = 1 route of Theorem 4.4/4.1(i); size condition
243 < 2^14) — closing that page's NSP open instance at the prior-art
rung. Scope caution: the paper attaches max(r p^w, s) < p^{2w} to the
irrationality-exponent bound, not to transcendence; the consuming cards'
hypothesis sets list it anyway (a harmless superset — it holds at
243 < 2^14). Dependency caution: both the Remark's transcendence clause
and Theorem 3.1's own proof lean on Wang-Xu [WX06, p. 464] for the final
Mahler-method transcendence step. The primary source has been read at
the author-recorded grade detailed below (name caution: WX06 is Wang
Tian-qin AND Xu Guang-shan,
Adv. Math. (China); a DISTINCT Wang solo paper, Acta Math. Sin. Engl.
Ser. 22 (2006) 187-194, Zbl 1110.11022, DOI 10.1007/s10114-005-0534-4,
is held, its Theorem 1 is also stated in full in Bundschuh's signed zbMATH
review, and its first-order case supplies an independent statement-level
discharge of the same transcendence leg — two distinct papers, with
separate reading records and neither proof verified here).
The WX06 primary text — Wang Tian-qin and Xu
Guang-shan, *p-adic transcendence measures for the values of functions
satisfying algebraic functional equation of Mahler type*, Adv. Math.
(China) 35 (2006), no. 4, 463-475 (issue-internal pages 81-93; written in
English); Zbl 1482.11142, MR2289669, ISSN 1000-0917, no DOI — is held
in the [[library/wang_xu_2006_padic_transcendence_measures_mahler/_index|Wang–Xu
source folder]]. Its p. 464 Theorem covers the consumed step directly,
and the held Wang 2006 paper's Theorem 1 covers it independently (its
`n_0 = 1` case); both reads are author-recorded. The citation chain is
bibliographically verified: WX06 is a zbMATH-indexed entry of the
published Bugeaud-Yao reference list, Bugeaud-Yao is its sole indexed
citing work, and both in-text leans at [WX06, p. 464] are exactly the
consumed step.

Read status: claims checked — Theorem 3.1 and the Remark after it read
clause by clause against the consumed instance `(p, w, r, s) = (2, 7, 1,
243)` (the hypothesis sets listed above); proofs not verified; the
Remark's transcendence clause rides [WX06, p. 464], read against the held
text ([[library/wang_xu_2006_padic_transcendence_measures_mahler/_index|Wang–Xu]])
and independently against the held Wang 2006
paper's Theorem 1.
