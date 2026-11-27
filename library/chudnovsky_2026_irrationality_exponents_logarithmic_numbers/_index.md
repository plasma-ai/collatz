---
name: chudnovsky_2026_irrationality_exponents_logarithmic_numbers
title: "Chudnovsky (2026): irrationality exponents of logarithmic numbers"
desc: |
  Chudnovsky's arXiv preprint (v1, October 2026, unrefereed) claims that a
  two-torus interpolation determinant after OpenAI's pi paper gives
  mu(log a / log b) <= 3 for multiplicatively independent positive
  rationals, so mu(log2(3)) <= 3, and a homogeneous two-logarithm measure
  of exponent 2 + eps. No constant or threshold is given, so the depth law
  L328 and the cycle ladder do not change. Claims checked; the author's
  Lean supplement is not built here.
tags: []
sources: []
license: reserved
created: 2026-11-25T05:14:34Z
updated: 2026-11-25T14:39:13Z
---

# Chudnovsky (2026): irrationality exponents of logarithmic numbers

[[_index|..]]

[[chudnovsky_2026_irrationality_exponents_logarithmic_numbers/corollary_11_5|corollary_11_5]]: For multiplicatively independent positive rationals a, b and every
eps > 0 there is c > 0 with |p log a + q log b| >= c max(1, |p|, |q|)^(-2-eps)
for every nonzero integer pair; no constant term. The constant is given no
value. For (2, 3) it is the form Rhin's measure bounds with exponent 13.3.
Unrefereed arXiv v1; claims checked, proof not verified; the author's
Lean endpoint is not built here.

[[chudnovsky_2026_irrationality_exponents_logarithmic_numbers/theorem_11_1|theorem_11_1]]: For multiplicatively independent positive rationals a, b,
2 <= mu(log a / log b) <= 3; in particular mu(log 2 / log 3) <= 3, so
mu(log2(3)) <= 3. The proof is by contradiction, with no threshold or
constant given. Unrefereed arXiv v1; claims checked, proof not checked; the
author's Lean endpoint is not built here.

***

## Source and access

Gregory V. Chudnovsky, *Irrationality exponents of logarithmic numbers:
Values, quotients, and graded approximation*,
[arXiv:2610.28079v1](https://arxiv.org/abs/2610.28079v1), submitted
20 October 2026, 110 pages, MSC 11J82, available as a
[PDF](https://arxiv.org/pdf/2610.28079v1). The arXiv record, read
2026-11-25, lists v1 as the only version. The paper dates its mathematical
edition October 16, 2026 and states that its attribution and literature
comparisons were revised on October 20 (page 1). The copy read is the v1 PDF;
its PDF and printed page numbers agree, and every locator below refers to it.
The paper is an unrefereed preprint.

The arXiv record links the
[non-exclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/),
read 2026-11-25. Its term is `reserved`. No file of this source is held: no
license on record permits its redistribution, and the card cites the edition
it names above. The Lean supplement in the record's ancillary files is not
held either; of it, only `REPRODUCTION.txt` and `lean/lean-toolchain` were
read.

The paper names as its starting point the separated-weight
interpolation-determinant method of
[[openai_2026_irrationality_exponent_of_pi_is_2/_index|OpenAI's preprint on
the irrationality exponent of pi]], and states that the investigation, proof
development, formalization and exposition were carried out with OpenAI
ChatGPT (page 1). It credits the exponent-two theorem for `log r`, `r` a
positive rational other than 1, to Liu, Jiang and Zhang's earlier preprint
arXiv:2610.10192, compared in Section 2.1 (page 7) and not carded here.

## Digest and reading status

**Results extracted.**

- [[chudnovsky_2026_irrationality_exponents_logarithmic_numbers/theorem_11_1|Theorem 11.1]]
  (page 36): for multiplicatively independent positive rationals `a, b`,
  `2 <= mu(log a / log b) <= 3`; in particular `mu(log 2 / log 3) <= 3`.
- [[chudnovsky_2026_irrationality_exponents_logarithmic_numbers/corollary_11_5|Corollary 11.5]]
  (page 46): for such `a, b` and every `eps > 0` there is `c > 0` with
  `|p log a + q log b| >= c max(1, |p|, |q|)^(-2-eps)` for every nonzero
  integer pair `(p, q)`.

**Other results, not extracted.** Theorem 4.1 (page 13):
`2 <= mu(log a) <= 2d` for a positive algebraic `a` other than 1 of degree
`d`, with exponent 2 when a positive power of `a` is rational. Theorems 10.1,
12.1 and 12.5 treat normalized logarithms and quotients with matching
conjugate embeddings, and the graded Padé Theorems 16.1 and 17.1 treat powers
and polynomial values of logarithms at small rational arguments. Theorem 18.1
(page 86) is a joint measure for `log(1 + 1/N)` and `log(1 + 2/N)` for every
integer `N` from an explicit cutoff `N_0(G, rho)` on, in a setting that takes
`N >= 8`; its constant `c(N, G, rho)` is not given. Its `N = 1` values would
be `log 2` and `log 3`, which lie outside that range.

**Read status: claims checked** for Theorem 11.1 and Corollary 11.5, read
clause by clause on the page images of pages 36 and 46, with the definition
(3.1) of the exponent and Lemmas 3.1 and 3.2 (page 11) and the passage from
ratio approximation to a homogeneous linear form (Section 2.3, page 8) read in
the text layer. Of the proof of Theorem 11.1 (Section 11, pages 36-46) only
its opening (page 36) and its parameter balance (Section 11.4, pages 44-45)
were read, for structure; the proof is not checked. Appendix A (pages 90-108)
was read for the formalization status of the two results. The results listed
as not extracted are described from the paper's summary tables (pages 4-6);
only Theorems 4.1 and 18.1 among them were read as stated, Theorem 18.1 also
on its page image, and none is consumed.

**Effectivity.** The paper gives no value, formula or computable bound for
any threshold or constant in Theorem 11.1 or Corollary 11.5, and its argument
supplies none. The proof of Theorem 11.1 is by contradiction: for a fixed
`nu > 3` the proof assumes infinitely many approximations with
`|xi - p_i/q_i| <= q_i^(-nu)`, fixes the dimension, the weights and finitely
many of those approximations, and only then lets the polynomial degree tend
to infinity (pages 36 and 44-45). That argument concludes that such
approximations are finitely many without bounding their denominators.
Corollary 11.5 takes its constant from that finiteness: the proof's `c_0` is
the least value of `s^(3+eps) |xi - r/s|` over finitely many fractions, with
no bound on them (page 46). The paper does not itself call these constants
ineffective;
[[chudnovsky_2026_linear_forms_logarithms_rationals/_index|the same author's
November 2026 paper]], which credits its two-logarithm case to Corollary 11.5,
states that its own constant is not effective. The bound 3 is not claimed to
be sharp: the paper says that its upper bound for `log 2 / log 3` is not an
equality assertion (page 5).

**Formalization, as the author reports it.** Appendix A maps all 62 numbered
results to Lean declarations: 53 direct checked endpoints or compositions,
and nine applications that take named classical theorems as hypotheses,
entries 9, 16, 52, 55, 56 and 58-61 (page 90). Theorem 11.1 is entry 19,
`QuadraticPi.rationalLogRatio_irrationalityExponent_bounds`, and Corollary
11.5 is entry 23, `QuadraticPi.rationalTwoLog_linearForm_lowerBound`, both
direct (pages 97-98); for Theorem 11.1 the paper states that the two-torus
interpolation and determinant estimates are proved, with no interpolation
premise remaining (page 36). It reports a build with Lean 4.34.1 and Mathlib
for its October 16 edition, a bounded reproduction from pinned caches on
October 19 that was not a rebuild of every dependency, and axiom reports
listing only `propext`, `Classical.choice` and `Quot.sound` (pages 107–108). The
supplement's `lean/lean-toolchain` pins `leanprover/lean4:v4.34.1`. The Lean
kernel advisory of 2 August 2026
(<https://openwall.com/lists/oss-security/2026/08/02/1>)
states the affected range as all Lean 4 versions up to and including v4.31.0,
and nightlies through 2026-07-27, fixed in nightly-2026-07-29; v4.34.1 lies
outside that range. The paper does not print the Lean statements of the two
declarations, and they were not read here. The corpus has not built, replayed
or audited the supplement, and no corpus Lean module uses it, so it is not
formalized evidence here.

## Bears on

**Bears on.** The depth law
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/_index|L328, which
turns Rhin's 1987 Proposition into |log2(3) - p/q| > 1/(360 q^14.3) for all p
and q >= 1 and prices the u = 1 kill at X_f >= 2^295 from those constants]]
does not change. With `(a, b) = (3, 2)`, Theorem 11.1 gives
`mu(log2(3)) <= 3`, and the step printed in the proof of Corollary 11.5 gives,
for each `eps > 0`, some `c > 0` with `|log2(3) - p/q| >= c q^(-3-eps)` for
all integers `p` and `q >= 1`: L328's shape with exponent `3 + eps` in place
of 14.3, but with `c` not given. L328's statement, its derivation from Rhin,
its Lean declaration, its tier and the kill threshold, which needs every
constant in print, are unchanged.
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|The
L328 source ledger, which files the question whether the pi paper's
construction yields any exponent for log2(3), even an ineffective one]], finds
it met, if the paper is right, by a two-torus version of that construction,
with centers `(3^j, 2^j, 0)` (page 36) in place of the pi paper's own: the
exponent bound 3, with no computed constant. The ledger already says that
such an answer serves neither L328 nor the leads that ride its explicit
constants, and its sharpening bench reopens only with a computed threshold,
which this paper does not supply.

For [[../wiki/problems/collatz/no_nontrivial_cycles/_index|the cycle
problem]], the exclusion ladder's ceilings on the number K of odd members of
a cycle come from Rhin's measure, which
[[../wiki/problems/collatz/no_nontrivial_cycles/claims/2005_01_01_simons_de_weger|Simons
and de Weger's Lemma 12 applies to the form (K + L) log 2 - K log 3]], and
[[../wiki/problems/collatz/no_nontrivial_cycles/claims/2022_01_02_hercher|Hercher's
m <= 91 consumes their ceiling]]. Corollary 11.5 bounds that form below with
exponent `2 + eps`, where Rhin's measure has 13.3, but with no constant, so it
yields no numerical ceiling and moves no rung. Whether the smaller exponent
would change how the ceilings grow with m, once a constant were known, is not
derived here.
[[../wiki/research/g1_tower/rhin87_effective_measure_l328/leads/holonomy_icm_installment/_index|The
holonomy watch lead, which gauges new methods by the effective bounds they
print]], finds here, as in the pi paper, an exponent without a constant, not a
figure of the kind it counts. No corpus page consumes this paper.
