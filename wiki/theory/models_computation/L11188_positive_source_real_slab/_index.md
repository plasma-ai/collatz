---
name: theory/models_computation/L11188_positive_source_real_slab
title: "A real slab containing positive-source zero forms"
desc: "The same positive real deposits make a zero form at any positive ordinary original lie in an explicit, source-independent thin slab."
tags: []
sources: []
id: L11188
statement: |
  Use the complete quadratic source and Gamma,U,V,W of L11178.
  Put c=2^11/3^7, S_inf=sum f_k in R,
  T_inf(m)=sum_(k>=m)f_k in R, and let B_m be as in L11187.
  For every positive integer M and every lambda in Gamma with
  (27M+35)U+cV=0,
  |U| <= (d+1)T_inf(J+n)||W lambda||_infinity
         /(S_inf+(27M+35)/c)
       <= (d+1)c B_(J+n)||W lambda||_infinity/62.
  In particular, a vector strictly outside the last slab gives a
  nonzero original affine value for every M>=1 simultaneously.
  This implication itself does not assume that the dyadic original
  xi=-(35+cS_2)/27 equals M.
status: proved
tier: 0
depends_on: [L11178, L11187]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T11:16:57Z
---

# A real slab containing positive-source zero forms

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11188_positive_source_real_slab/_proof|_proof]]: A rational zero relation and the real tail identity bound U without identifying real and dyadic values.

***

**Standing.** Author-recorded, tier 0. The bound uses the actual
complete deposits and one positive source for the zero relation.

**The remaining sufficient estimate.** Set
epsilon_n=(d+1)c B_(J+n)/62. Its logarithm is
-(8log_2(3)-10)binom(J+n,2)+O(J+n+log(d+1)). It is independent
of M. At d=ceil(5n/3), J=floor(12n/5), an affordable vector with
|U|>epsilon_n||W lambda|| would supply the missing useful value
in the [[research/models_computation/source_arithmetic_tools/mahler/construction|full-price construction]].
The existence of such vectors for all large n is open. Nonzero U
alone, as supplied by L11187 for shortest vectors, does not suffice.

The odd-coset bound, a cheap rank-two coefficient image, and this
slab-escape estimate are separate sufficient conditions. No equivalence
among them is asserted. Rank two excludes a single rational source
line; slab escape uses the positive-source range specifically.

**Controls and integrality.** Positivity is used in the lower bound
S_inf+(27M+35)/c>=62/c. Negative originals obtained from the signed
map do not have this guard. When the slab bound is used for an orbit,
the hypothesis xi=M for one unchanged ordinary integer is still needed
to transfer the dyadic conductor to aM+b and apply the integer size
inequality. The lemma supplies no native acquisition or price refund.

**How to verify.** Run

```sh
uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part real_separation
```

The exact finite checks include a true-source form vanishing at 1895,
whose actual dyadic original is not identified with 1895, and useful
positive forms outside the slab.

## Roadmap

The slab implication is proved. A uniform affordable escape for the
actual unit-twist source remains the useful-direction gap.
